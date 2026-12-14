"""From evidence documents to one verdict per claim.

**Evidence sources** (which abstracts the verifier reads for a claim):

* ``gold``: the oracle. For SUPPORT/CONTRADICT claims, the abstracts with a gold
  rationale; for NEI claims, the abstracts cited by the source sentence, which
  are on topic but do not settle the claim (the SciFact "oracle abstract"
  setting). Measures the verifier alone, as if retrieval were perfect.
* ``retrieved``: the top-k abstracts of a retrieval run (the real pipeline).
* ``none``: an empty premise. The verifier sees only the claim, so this shows
  how much it can answer without any evidence (a hypothesis-only baseline).

**Aggregation** (k abstracts -> one verdict), with no tuned parameter:

1. each abstract gets its NLI label (argmax of its three probabilities);
2. if no abstract is SUPPORT or CONTRADICT, the verdict is NEI;
3. otherwise the verdict is the label of the abstract with the most confident
   non-neutral prediction (highest P(SUPPORT) or P(CONTRADICT)).

The rule follows the logic of SciFact: one abstract that settles the claim is
enough, and an abstract that says nothing about it should not outvote it.
"""

from __future__ import annotations

from typing import Mapping, Sequence

import numpy as np
import pandas as pd

from xfc.data.scifact import Claim, Document
from xfc.retrieval.base import Run
from xfc.verification.nli import VERDICTS

_NEI = VERDICTS.index("NEI")


def gold_evidence(claims: Sequence[Claim]) -> dict[str, list[str]]:
    """Oracle documents: rationale abstracts, or cited abstracts for NEI claims."""
    return {
        c.claim_id: sorted(c.evidence_doc_ids) if c.evidence else list(c.cited_doc_ids)
        for c in claims
    }


def retrieved_evidence(run: Run, k: int, claim_ids: Sequence[str]) -> dict[str, list[str]]:
    """Evidence of each claim = its top-k retrieved abstracts."""
    return {cid: [d for d, _ in run.get(cid, [])[:k]] for cid in claim_ids}


def no_evidence(claim_ids: Sequence[str]) -> dict[str, list[str]]:
    """Empty evidence for every claim (lower bound)."""
    return {cid: [] for cid in claim_ids}


def aggregate(probs: np.ndarray) -> tuple[str, int | None]:
    """Verdict for one claim from the (n_docs, 3) probabilities; also returns the deciding doc index."""
    if len(probs) == 0:
        return "NEI", None
    labels = probs.argmax(axis=1)
    decisive = np.where(labels != _NEI)[0]
    if len(decisive) == 0:
        return "NEI", None
    confidence = probs[decisive, labels[decisive]]
    best = int(decisive[np.argmax(confidence)])
    return VERDICTS[int(labels[best])], best


class Verifier:
    """Runs a (cached) NLI scorer on claim-evidence pairs and aggregates the verdicts."""

    def __init__(self, scorer, corpus: Mapping[str, Document], include_title: bool = True):
        self.scorer = scorer
        self.corpus = corpus
        self.include_title = include_title

    def premise(self, doc_id: str | None) -> str:
        """Text given to the verifier as premise for one abstract."""
        return "" if doc_id is None else self.corpus[doc_id].text(include_title=self.include_title)

    def verify(self, claims: Mapping[str, str], evidence: Mapping[str, list[str]],
               show_progress: bool = False) -> pd.DataFrame:
        """One row per claim: verdict, probabilities of the deciding document, docs read.

        A claim with no evidence document is scored once against an empty premise,
        so ``none`` and an empty retrieval give the hypothesis-only prediction.
        """
        pairs, owner = [], []
        for cid, text in claims.items():
            docs = evidence.get(cid, []) or [None]
            for d in docs:
                pairs.append((self.premise(d), text))
                owner.append((cid, d))
        probs = self.scorer.score([p for p, _ in pairs], [h for _, h in pairs], show_progress=show_progress)

        rows, i = [], 0
        for cid in claims:
            docs = evidence.get(cid, []) or [None]
            p = probs[i : i + len(docs)]
            i += len(docs)
            # With an empty premise this is simply the argmax of the single prediction.
            verdict, best = aggregate(p)
            row = {"claim_id": cid, "pred": verdict, "n_docs": len([d for d in docs if d is not None]),
                   "deciding_doc": docs[best] if best is not None else None}
            # Probabilities reported: those of the deciding document, or of the least neutral one.
            ref = p[best] if best is not None else p[int(p[:, _NEI].argmin())]
            row.update({f"p_{v.lower()}": float(x) for v, x in zip(VERDICTS, ref)})
            rows.append(row)
        return pd.DataFrame(rows).set_index("claim_id")
