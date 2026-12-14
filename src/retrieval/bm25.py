"""Lexical retrieval with Okapi BM25.

Scoring (Lucene variant, as in Pyserini/Anserini and the BEIR baseline):

    score(q, d) = sum_{t in q} idf(t) * tf(t,d) / (tf(t,d) + k1 * (1 - b + b * |d| / avgdl))
    idf(t)      = log(1 + (N - df(t) + 0.5) / (df(t) + 0.5))

* ``k1`` controls term-frequency saturation (k1 = 0: binary presence;
  large k1: nearly linear in tf).
* ``b`` controls document-length normalisation (b = 0: none; b = 1: full).

Dropping the constant (k1 + 1) factor of the original Robertson formula does not
change the ranking. The index is built with the ``bm25s`` library; tokenisation
is done here so that every preprocessing choice is explicit and configurable.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Mapping, Sequence

import bm25s
import numpy as np
import Stemmer

from xfc.data.scifact import Document
from xfc.retrieval.base import Retriever, Run


@dataclass
class TokenizerConfig:
    """Preprocessing options of the BM25 tokenizer."""
    language: str = "english"
    lowercase: bool = True
    remove_stopwords: bool = True
    stem: bool = True
    # Lemmatisation with spaCy, as in the course notebooks (L0.1-L0.2). Normally used
    # INSTEAD of stemming: a stem is a truncated string ("studi"), a lemma is the
    # dictionary form ("study"), chosen using the part of speech.
    lemmatize: bool = False
    spacy_model: str = "en_core_web_lg"
    # Keeps tokens of >= 1 alphanumeric chars, so numbers ("5", "1/2000" -> "1", "2000")
    # and single letters in gene names are not discarded.
    token_pattern: str = r"(?u)\b\w+\b"


_SPACY_CACHE: dict = {}


def _load_spacy(model: str):
    """Load a spaCy pipeline once per process (only tagger + lemmatizer are needed)."""
    if model not in _SPACY_CACHE:
        import spacy

        _SPACY_CACHE[model] = spacy.load(model, disable=["parser", "ner"])
    return _SPACY_CACHE[model]


class Tokenizer:
    """Regex tokeniser with optional lemmatisation, stop-word removal and Snowball stemming.

    Order of the steps: (1) lemmatisation on the ORIGINAL text, because the POS
    tagger needs case and punctuation; (2) lower-casing; (3) regex split;
    (4) stop words; (5) stemming. Steps 2-5 are identical for every variant, so
    lemma vs stem variants differ only in the morphological normalisation.
    """

    def __init__(self, config: TokenizerConfig | None = None):
        self.config = config or TokenizerConfig()
        self._pattern = re.compile(self.config.token_pattern)
        self._stopwords = (
            set(_stopwords_for(self.config.language)) if self.config.remove_stopwords else set()
        )
        self._stemmer = Stemmer.Stemmer(self.config.language) if self.config.stem else None
        self._nlp = _load_spacy(self.config.spacy_model) if self.config.lemmatize else None
        self._lemma_cache: dict[str, str] = {}  # queries are re-tokenised many times during tuning

    def __call__(self, text: str) -> list[str]:
        return self.tokenize_many([text])[0]

    def tokenize_many(self, texts: Sequence[str]) -> list[list[str]]:
        """Tokenise a batch (spaCy is much faster on batches than text by text)."""
        if self._nlp is not None:
            todo = [t for t in dict.fromkeys(texts) if t not in self._lemma_cache]
            for text, doc in zip(todo, self._nlp.pipe(todo, batch_size=64)):
                self._lemma_cache[text] = " ".join(tok.lemma_ for tok in doc if not tok.is_space)
            texts = [self._lemma_cache[t] for t in texts]
        return [self._normalize(t) for t in texts]

    def _normalize(self, text: str) -> list[str]:
        if self.config.lowercase:
            text = text.lower()
        tokens = [t for t in self._pattern.findall(text) if t not in self._stopwords]
        if self._stemmer is not None:
            tokens = self._stemmer.stemWords(tokens)
        return tokens


def _stopwords_for(language: str) -> list[str]:
    # STOPWORDS_EN is the 33-word Lucene list, the same used by Anserini/Pyserini.
    from bm25s.stopwords import STOPWORDS_EN, STOPWORDS_ITALIAN

    table = {"english": STOPWORDS_EN, "italian": STOPWORDS_ITALIAN}
    if language not in table:
        raise ValueError(f"No stop-word list for {language}")
    return list(table[language])


@dataclass
class BM25Config:
    """BM25 parameters (k1, b), title indexing and tokenizer options."""
    k1: float = 0.9
    b: float = 0.4
    include_title: bool = True
    tokenizer: TokenizerConfig = field(default_factory=TokenizerConfig)


class BM25Retriever(Retriever):
    """Okapi BM25 over title + abstract."""

    def __init__(self, config: BM25Config | None = None):
        self.config = config or BM25Config()
        self.tokenizer = Tokenizer(self.config.tokenizer)
        self.name = f"bm25(k1={self.config.k1},b={self.config.b})"
        self._doc_ids: list[str] = []
        self._doc_tokens: list[list[str]] | None = None
        self._model: bm25s.BM25 | None = None

    # ---------------------------------------------------------------- indexing
    def index(self, documents: Sequence[Document]) -> None:
        """Tokenize and index the documents."""
        self._doc_ids = [d.doc_id for d in documents]
        self._doc_id_array = np.array(self._doc_ids)
        self._doc_tokens = self.tokenizer.tokenize_many(
            [d.text(include_title=self.config.include_title) for d in documents]
        )
        self._build()

    def set_params(self, k1: float, b: float) -> None:
        """Change k1/b and rebuild without re-tokenising (used for tuning)."""
        self.config.k1, self.config.b = k1, b
        self.name = f"bm25(k1={k1},b={b})"
        if self._doc_tokens is not None:
            self._build()

    def _build(self) -> None:
        self._model = bm25s.BM25(k1=self.config.k1, b=self.config.b, method="lucene")
        self._model.index(self._doc_tokens, show_progress=False)
        self._vocab = self._model.vocab_dict

    # ---------------------------------------------------------------- search
    def search(self, queries: Mapping[str, str], k: int = 100) -> Run:
        """Return the top-k documents for each query, ties broken by doc_id."""
        if self._model is None:
            raise RuntimeError("Call index() before search().")
        k = min(k, len(self._doc_ids))
        qids = list(queries)
        # Out-of-vocabulary query terms cannot match any document: drop them
        # (bm25s would otherwise fail on unknown tokens).
        q_tokens = [
            [t for t in toks if t in self._vocab]
            for toks in self.tokenizer.tokenize_many([queries[q] for q in qids])
        ]
        run: Run = {}
        for qid, toks in zip(qids, q_tokens):
            if not toks:  # nothing to match: return an empty ranking
                run[qid] = []
                continue
            # Score every document and sort explicitly: ties (frequent with short claims)
            # are broken by doc id, so the same input always gives the same run.
            # bm25s.retrieve does not guarantee a stable order among equal scores.
            scores = self._model.get_scores(toks)
            order = np.lexsort((self._doc_id_array, -scores))[:k]
            run[qid] = [
                (self._doc_ids[i], float(scores[i]))
                for i in order
                if scores[i] > 0  # documents sharing no term with the query are not retrieved
            ]
        return run

    def score_all(self, query: str) -> np.ndarray:
        """BM25 score of every document for one query (useful for analysis and fusion)."""
        toks = [t for t in self.tokenizer(query) if t in self._vocab]
        if not toks:
            return np.zeros(len(self._doc_ids), dtype=np.float32)
        return self._model.get_scores(toks)

    @property
    def doc_ids(self) -> list[str]:
        """Ids of the indexed documents, in index order."""
        return self._doc_ids
