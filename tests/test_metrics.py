import math

import numpy as np
import pytest

from xfc.evaluation.metrics import (
    mrr_at_k,
    ndcg_at_k,
    paired_bootstrap_test,
    per_query_metrics,
    recall_at_k,
    success_at_k,
)


def test_recall_and_success():
    ranked = ["a", "b", "c", "d"]
    assert recall_at_k(ranked, {"b", "z"}, 1) == 0.0
    assert recall_at_k(ranked, {"b", "z"}, 2) == 0.5
    assert success_at_k(ranked, {"b", "z"}, 2) == 1.0
    assert success_at_k(ranked, {"z"}, 4) == 0.0


def test_ndcg_hand_computed():
    # relevant docs at ranks 2 and 3, two relevant in total
    ranked = ["x", "a", "b"]
    dcg = 1 / math.log2(3) + 1 / math.log2(4)
    idcg = 1 / math.log2(2) + 1 / math.log2(3)
    assert ndcg_at_k(ranked, {"a", "b"}, 10) == pytest.approx(dcg / idcg)
    assert ndcg_at_k(["a", "b"], {"a", "b"}, 10) == pytest.approx(1.0)


def test_mrr():
    assert mrr_at_k(["x", "y", "a"], {"a"}, 10) == pytest.approx(1 / 3)
    assert mrr_at_k(["x", "y", "a"], {"a"}, 2) == 0.0


def test_missing_query_counts_as_failure():
    pq = per_query_metrics({}, {"q1": {"a"}})
    assert pq.loc["q1", "ndcg@10"] == 0.0
    assert math.isinf(pq.loc["q1", "first_rel_rank"])


def test_paired_bootstrap_detects_clear_difference():
    rng = np.random.default_rng(0)
    b = rng.uniform(0, 0.5, size=200)
    a = b + 0.2
    res = paired_bootstrap_test(a, b)
    assert res["mean_diff"] == pytest.approx(0.2)
    assert res["p"] < 0.01
    same = paired_bootstrap_test(b, b)
    assert same["mean_diff"] == 0.0
