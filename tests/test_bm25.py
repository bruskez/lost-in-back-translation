import math

import numpy as np
import pytest

from xfc.data.scifact import Document
from xfc.retrieval.bm25 import BM25Config, BM25Retriever, Tokenizer, TokenizerConfig

DOCS = [
    Document("1", "Aspirin and heart attack", ("Aspirin reduces the risk of heart attack.",)),
    Document("2", "Vitamin D", ("Vitamin D deficiency is common in winter.", "Supplements help.")),
    Document("3", "Statins", ("Statins lower cholesterol and the risk of heart disease in adults.",)),
]


def naive_bm25(query_tokens, docs_tokens, k1, b):
    """Reference implementation of the Lucene BM25 formula, written from scratch."""
    n = len(docs_tokens)
    avgdl = sum(len(d) for d in docs_tokens) / n
    scores = []
    for d in docs_tokens:
        s = 0.0
        for t in query_tokens:
            df = sum(t in dd for dd in docs_tokens)
            if df == 0:
                continue
            idf = math.log(1 + (n - df + 0.5) / (df + 0.5))
            tf = d.count(t)
            s += idf * tf / (tf + k1 * (1 - b + b * len(d) / avgdl))
        scores.append(s)
    return np.array(scores)


@pytest.mark.parametrize("k1,b", [(0.9, 0.4), (1.5, 0.75), (1.2, 0.0)])
def test_scores_match_reference_formula(k1, b):
    retriever = BM25Retriever(BM25Config(k1=k1, b=b))
    retriever.index(DOCS)
    query = "risk of heart attack"
    expected = naive_bm25(
        retriever.tokenizer(query),
        [retriever.tokenizer(d.text()) for d in DOCS],
        k1, b,
    )
    np.testing.assert_allclose(retriever.score_all(query), expected, rtol=1e-5)


def test_search_ranking_and_oov():
    retriever = BM25Retriever()
    retriever.index(DOCS)
    run = retriever.search({"q": "heart attack aspirin", "oov": "zzzz qqqq"}, k=3)
    assert run["q"][0][0] == "1"
    assert run["oov"] == []


def test_tokenizer_keeps_numbers_and_stems():
    tok = Tokenizer(TokenizerConfig())
    assert tok("1/2000 in UK have abnormal PrP positivity") == ["1", "2000", "uk", "have", "abnorm", "prp", "posit"]
    tok_nostem = Tokenizer(TokenizerConfig(stem=False, remove_stopwords=False))
    assert "in" in tok_nostem("1/2000 in UK")


def test_ties_are_broken_by_doc_id():
    docs = [Document(i, "", ("aspirin",)) for i in ["30", "10", "20"]]
    r = BM25Retriever(BM25Config())
    r.index(docs)
    ranking = r.search({"q": "aspirin"}, k=3)["q"]
    assert len({s for _, s in ranking}) == 1  # all tied
    assert [d for d, _ in ranking] == ["10", "20", "30"]


def test_course_formula_differs_only_by_constant_factor():
    """The course SearchEngine (L0.2, nlp/search.py) multiplies each term by (k1 + 1): same ranking.

    On the 188 dev claims the course SearchEngine with our tokenizer gives nDCG@10 0.8383, exactly
    as our BM25 with the course defaults (k1=1.2, b=0.75).
    """
    k1, b = 1.2, 0.75
    retriever = BM25Retriever(BM25Config(k1=k1, b=b))
    retriever.index(DOCS)
    query = "risk of heart attack"
    course = (k1 + 1) * naive_bm25(retriever.tokenizer(query), [retriever.tokenizer(d.text()) for d in DOCS], k1, b)
    ours = retriever.score_all(query)
    np.testing.assert_allclose(ours * (k1 + 1), course, rtol=1e-5)
    assert list(np.argsort(-ours)) == list(np.argsort(-course))
