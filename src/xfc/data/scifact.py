"""Loading and querying the SciFact dataset (Wadden et al., EMNLP 2020).

The raw release contains:

* ``corpus.jsonl``: one abstract per line (``doc_id``, ``title``, ``abstract`` as a
  list of sentences, ``structured``).
* ``claims_{train,dev,test}.jsonl``: one claim per line (``id``, ``claim``,
  ``evidence``, ``cited_doc_ids``). ``evidence`` maps a doc id to a list of
  rationales, each with sentence indices and a label (SUPPORT / CONTRADICT).
  Claims with an empty ``evidence`` are NOT ENOUGH INFO (NEI).

The official test split is unlabeled, so in this project the dev split is used
as the held-out test set and the train split for tuning.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator, Literal

Label = Literal["SUPPORT", "CONTRADICT", "NEI"]
RelevanceProtocol = Literal["evidence", "beir"]


@dataclass(frozen=True)
class Document:
    """A scientific abstract from the SciFact corpus."""

    doc_id: str
    title: str
    sentences: tuple[str, ...]

    @property
    def abstract(self) -> str:
        """The abstract as one string (sentences joined by spaces)."""
        return " ".join(self.sentences)

    def text(self, include_title: bool = True) -> str:
        """Text used for indexing: title (optional) followed by the abstract."""
        return f"{self.title} {self.abstract}" if include_title else self.abstract


@dataclass(frozen=True)
class EvidenceSet:
    """One rationale: a minimal set of sentences in one document, with its label."""

    doc_id: str
    sentence_ids: tuple[int, ...]
    label: Label


@dataclass
class Claim:
    """A scientific claim with its gold evidence."""

    claim_id: str
    text: str
    evidence: list[EvidenceSet] = field(default_factory=list)
    cited_doc_ids: tuple[str, ...] = ()

    @property
    def label(self) -> Label:
        """Claim-level label. SciFact claims never mix SUPPORT and CONTRADICT."""
        if not self.evidence:
            return "NEI"
        labels = {e.label for e in self.evidence}
        if len(labels) > 1:  # not expected in SciFact; fail loudly if it happens
            raise ValueError(f"Claim {self.claim_id} has mixed labels {labels}")
        return labels.pop()

    @property
    def evidence_doc_ids(self) -> set[str]:
        """Ids of the abstracts that contain a gold rationale for this claim."""
        return {e.doc_id for e in self.evidence}

    def relevant_doc_ids(self, protocol: RelevanceProtocol = "evidence") -> set[str]:
        """Gold relevant documents for retrieval evaluation.

        * ``"evidence"`` (main protocol): documents containing a rationale.
          NEI claims have no relevant document and are excluded from retrieval
          evaluation.
        * ``"beir"``: documents cited by the claim's source sentence, as in the
          BEIR benchmark (Thakur et al., 2021). Includes NEI claims. Used only to
          compare our numbers with published BM25 results.
        """
        if protocol == "evidence":
            return self.evidence_doc_ids
        if protocol == "beir":
            return set(self.cited_doc_ids) | self.evidence_doc_ids
        raise ValueError(f"Unknown protocol: {protocol}")


class SciFactDataset:
    """In-memory SciFact corpus and claims."""

    SPLITS = ("train", "dev", "test")

    def __init__(self, corpus: dict[str, Document], claims: dict[str, list[Claim]]):
        self.corpus = corpus
        self.claims = claims

    # ------------------------------------------------------------------ loading
    @classmethod
    def from_dir(cls, data_dir: str | Path) -> "SciFactDataset":
        """Load the corpus and the train/dev/test claims from the official SciFact files."""
        data_dir = Path(data_dir)
        corpus = {}
        for row in _read_jsonl(data_dir / "corpus.jsonl"):
            doc = Document(
                doc_id=str(row["doc_id"]),
                title=row["title"].strip(),
                sentences=tuple(s.strip() for s in row["abstract"]),
            )
            corpus[doc.doc_id] = doc

        claims: dict[str, list[Claim]] = {}
        for split in cls.SPLITS:
            path = data_dir / f"claims_{split}.jsonl"
            if path.exists():
                claims[split] = [_parse_claim(row) for row in _read_jsonl(path)]
        return cls(corpus, claims)

    # ------------------------------------------------------------------ access
    def get_claims(
        self, split: str, *, with_evidence_only: bool = False
    ) -> list[Claim]:
        """Claims of a split, optionally only those with gold evidence."""
        claims = self.claims[split]
        if with_evidence_only:
            claims = [c for c in claims if c.evidence]
        return claims

    def iter_documents(self) -> Iterator[Document]:
        """Iterate over the abstracts of the corpus."""
        return iter(self.corpus.values())

    def qrels(
        self, split: str, protocol: RelevanceProtocol = "evidence"
    ) -> dict[str, set[str]]:
        """Map claim id -> set of relevant doc ids (claims without any are dropped)."""
        out = {}
        for c in self.claims[split]:
            rel = c.relevant_doc_ids(protocol)
            if rel:
                out[c.claim_id] = rel
        return out

    def stats(self) -> dict:
        """Descriptive statistics for the dataset section of the paper."""
        doc_lens = [len(d.text().split()) for d in self.iter_documents()]
        out: dict = {
            "corpus": {
                "n_documents": len(self.corpus),
                "mean_tokens": sum(doc_lens) / len(doc_lens),
                "mean_sentences": sum(len(d.sentences) for d in self.iter_documents())
                / len(self.corpus),
            }
        }
        for split, claims in self.claims.items():
            labeled = split != "test"
            entry = {
                "n_claims": len(claims),
                "mean_claim_tokens": sum(len(c.text.split()) for c in claims) / len(claims),
            }
            if labeled:
                entry["labels"] = dict(Counter(c.label for c in claims))
                with_ev = [c for c in claims if c.evidence]
                entry["n_claims_with_evidence"] = len(with_ev)
                entry["n_evidence_docs"] = sum(len(c.evidence_doc_ids) for c in with_ev)
                entry["claims_with_multiple_evidence_docs"] = sum(
                    len(c.evidence_doc_ids) > 1 for c in with_ev
                )
            out[split] = entry
        return out


def _read_jsonl(path: Path) -> Iterator[dict]:
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def _parse_claim(row: dict) -> Claim:
    evidence = [
        EvidenceSet(
            doc_id=str(doc_id),
            sentence_ids=tuple(r["sentences"]),
            label=r["label"],
        )
        for doc_id, rationales in row.get("evidence", {}).items()
        for r in rationales
    ]
    return Claim(
        claim_id=str(row["id"]),
        text=row["claim"].strip(),
        evidence=evidence,
        cited_doc_ids=tuple(str(d) for d in row.get("cited_doc_ids", [])),
    )
