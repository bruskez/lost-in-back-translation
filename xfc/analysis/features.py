"""Properties of each claim that may explain why retrieval or verification fails.

Lexical features are computed with the SAME tokenizer as BM25 (stemming + Lucene
stop words), so they measure exactly what BM25 sees.

Surface properties (from the original English claim):
* ``has_number``   the claim contains a digit ("5%", "1/2000").
* ``has_acronym``  a token with >= 2 capital letters ("HIV", "IL-6", "CRP").
* ``negation``     not / no / never / without / ... Note that "not" and "no" are
                   Lucene stop words: BM25 does not see them at all.
* ``n_terms``      number of content terms (stems) in the claim.
* ``idf_max``      IDF of the rarest claim term: claims with a very specific term
                   (a gene, a drug) are easy for BM25 if that term survives.

Claim-evidence relation (needs the gold abstracts):
* ``overlap_gold`` share of claim terms that appear in the gold abstract (max over
                   gold abstracts). SciFact claims were written from citing
                   sentences, so this is high and favours lexical retrieval.

Translation (Italian -> English):
* ``mt_retention`` share of the original claim's terms that are still in the
                   back-translation: how much of the vocabulary OPUS-MT preserved.
* ``lost_gold_terms`` terms that the original claim SHARES WITH THE GOLD ABSTRACT
                   but that the back-translation lost. This is the mechanism of a
                   translate-then-BM25 failure: the matching term is gone.

Tokenization of the Italian claim for the multilingual encoder (course, L0.1):
* ``fertility_it`` / ``fertility_en`` subword pieces per word in the mE5
                   (XLM-R SentencePiece) tokenizer. High fertility = words split
                   into many statistically chosen pieces (rare technical terms).
"""

from __future__ import annotations

import math
import re
from collections import Counter
from typing import Iterable, Mapping, Sequence

import pandas as pd

from xfc.data.scifact import Claim, Document
from xfc.retrieval.bm25 import Tokenizer

NUMBER = re.compile(r"\d")
ACRONYM = re.compile(r"\b[A-Za-z0-9-]*[A-Z][A-Za-z0-9-]*[A-Z][A-Za-z0-9-]*\b")
NEGATION_EN = re.compile(r"\b(not|no|never|without|none|neither|nor|cannot|lack|lacks|absence|fail|fails)\b|n't\b",
                         re.IGNORECASE)


class FeatureExtractor:
    """Compute claim properties (numbers, acronyms, negation, rarity, overlap, MT term loss, fertility).

    Terms come from the BM25 tokenizer, so the properties measure what BM25 sees."""
    def __init__(self, tokenizer: Tokenizer, corpus: Mapping[str, Document], subword_tokenizer=None):
        self.tok = tokenizer
        self.corpus = corpus
        self.subword = subword_tokenizer
        docs = list(corpus.values())
        self._doc_terms = dict(zip((d.doc_id for d in docs), map(set, tokenizer.tokenize_many([d.text() for d in docs]))))
        df = Counter(t for terms in self._doc_terms.values() for t in terms)
        n = len(docs)
        # Same IDF as the Lucene BM25 used in the project.
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self._max_idf = math.log(1 + (n - 1 + 0.5) / 1.5)  # a term in a single document

    def fertility(self, text: str) -> float:
        """Subword pieces per whitespace word in the given tokenizer (NaN if no tokenizer is set)."""
        words = text.split()
        if self.subword is None or not words:
            return float("nan")
        pieces = self.subword(text, add_special_tokens=False)["input_ids"]
        return len(pieces) / len(words)

    def extract(self, claims: Iterable[Claim], it: Mapping[str, str], it2en: Mapping[str, str]) -> pd.DataFrame:
        """Return one row of properties per claim, given its Italian text and its back-translation."""
        rows = []
        for c in claims:
            en_terms = list(dict.fromkeys(self.tok(c.text)))
            mt_terms = set(self.tok(it2en[c.claim_id]))
            gold_terms = [self._doc_terms[d] for d in sorted(c.evidence_doc_ids)]
            shared = {t for t in en_terms if any(t in g for g in gold_terms)}
            lost = sorted(shared - mt_terms)
            rows.append({
                "claim_id": c.claim_id,
                "label": c.label,
                "has_number": bool(NUMBER.search(c.text)),
                "has_acronym": bool(ACRONYM.search(c.text)),
                "negation": bool(NEGATION_EN.search(c.text)),
                "n_terms": len(en_terms),
                "idf_max": max((self.idf.get(t, self._max_idf) for t in en_terms), default=0.0),
                "overlap_gold": (max(len(set(en_terms) & g) for g in gold_terms) / len(en_terms))
                if gold_terms and en_terms else float("nan"),
                "mt_retention": len(set(en_terms) & mt_terms) / len(en_terms) if en_terms else float("nan"),
                "n_lost_gold_terms": len(lost) if gold_terms else float("nan"),
                "lost_gold_terms": " ".join(lost),
                "fertility_it": self.fertility(it[c.claim_id]),
                "fertility_en": self.fertility(c.text),
            })
        return pd.DataFrame(rows).set_index("claim_id")


def acronym_translated(notes: Mapping[str, str]) -> set[str]:
    """Claims whose Italian version uses an Italian acronym (CRP -> PCR, ...), from the translator notes."""
    return {cid for cid, note in notes.items() if "acronim" in note.lower() and "tradott" in note.lower()}


def binarize(features: pd.DataFrame, columns: Sequence[str]) -> pd.DataFrame:
    """Median split of continuous features, for stratified tables (``<col>_high``)."""
    out = features.copy()
    for col in columns:
        out[f"{col}_high"] = out[col] > out[col].median()
    return out
