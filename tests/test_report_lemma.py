import numpy as np
import pandas as pd
import pytest

from xfc.evaluation.report import discordant, paired_comparisons
from xfc.retrieval.bm25 import Tokenizer, TokenizerConfig


def test_discordant_is_exact_mcnemar():
    # A succeeds alone on 2 claims, B alone on 8, both/neither on the rest.
    a = np.array([1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0])
    b = np.array([0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0])
    d = discordant(a, b)
    assert (d["n_A_better"], d["n_B_better"]) == (2, 8)
    # Exact two-sided binomial: P(X <= 2) * 2 with X ~ Bin(10, 0.5) = 2 * 56/1024
    assert d["p_exact"] == pytest.approx(2 * 56 / 1024)


def test_discordant_all_ties():
    assert discordant(np.ones(5), np.ones(5)) == {"n_A_better": 0, "n_B_better": 0, "p_exact": 1.0}


def test_paired_comparisons_columns():
    idx = pd.Index(["q1", "q2", "q3", "q4"], name="qid")
    pq = {
        "x": pd.DataFrame({"ndcg@10": [1.0, 0.5, 0.0, 1.0]}, index=idx),
        # Same claims stored in a different order: the comparison must realign them.
        "y": pd.DataFrame({"ndcg@10": [0.5, 0.0, 0.5, 0.0]}, index=idx[::-1]),
    }
    df = paired_comparisons(pq, [("x", "y")], ["ndcg@10"])
    row = df.iloc[0]
    assert row["diff"] == pytest.approx(0.375)
    assert (row["n_A_better"], row["n_B_better"]) == (2, 0)
    assert {"ci_low", "ci_high", "ci_excludes_0", "p_exact", "p_boot", "p_boot_holm"} <= set(df.columns)


def _spacy_available(model="en_core_web_lg"):
    try:
        import spacy

        spacy.load(model, disable=["parser", "ner"])
        return True
    except Exception:
        return False


@pytest.mark.skipif(not _spacy_available(), reason="spaCy model en_core_web_lg not installed")
def test_lemmatizer_vs_stemmer():
    lemma = Tokenizer(TokenizerConfig(lemmatize=True, stem=False))
    stem = Tokenizer(TokenizerConfig())
    text = "Statins lowered the cholesterol levels of mice."
    assert lemma(text) == ["statin", "lower", "cholesterol", "level", "mouse"]
    # The stemmer truncates strings and cannot map the irregular plural "mice" to "mouse".
    assert "mice" in stem(text) and "mouse" not in stem(text)
    # Batch and single-text tokenisation agree (and the cache does not change results).
    assert lemma.tokenize_many([text, "IL-6 was 5%"]) == [lemma(text), lemma("IL-6 was 5%")]
