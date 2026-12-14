import numpy as np
import pytest

from xfc.data.scifact import Document
from xfc.evaluation import holm_adjust
from xfc.retrieval.dense import DenseConfig, DenseRetriever, l2_normalize, pool
from xfc.retrieval.fusion import minmax, rrf, weighted_fusion

DOCS = [
    Document("1", "Aspirin", ("Aspirin reduces heart attack risk.",)),
    Document("2", "Vitamin D", ("Vitamin D deficiency is common in winter.",)),
    Document("3", "Statins", ("Statins lower cholesterol.",)),
]


class BagOfWordsEncoder:
    """Deterministic fake encoder: hashed bag of lowercase words, L2-normalised."""

    name = "fake"

    def __init__(self, dim: int = 64):
        self.dim = dim
        self.calls: list[tuple[str, int]] = []

    def encode(self, texts, kind):
        self.calls.append((kind, len(texts)))
        out = np.zeros((len(texts), self.dim), dtype=np.float32)
        for i, t in enumerate(texts):
            for w in t.lower().replace(".", " ").split():
                out[i, sum(map(ord, w)) % self.dim] += 1.0
        return l2_normalize(out)


def make(tmp_path=None):
    enc = BagOfWordsEncoder()
    r = DenseRetriever(DenseConfig(model_name="fake/model"), encoder=enc, cache_dir=tmp_path)
    r.index(DOCS)
    return r, enc


def test_dense_ranks_by_cosine():
    r, _ = make()
    run = r.search({"q": "aspirin heart attack"}, k=3)
    assert run["q"][0][0] == "1"
    scores = [s for _, s in run["q"]]
    assert scores == sorted(scores, reverse=True)
    assert np.allclose(r.score_all("aspirin heart attack")[0], scores[0])


def test_dense_k_larger_than_corpus():
    r, _ = make()
    assert len(r.search({"q": "statins"}, k=100)["q"]) == len(DOCS)


def test_dense_cache_roundtrip(tmp_path):
    r1, enc1 = make(tmp_path)
    assert enc1.calls == [("passage", 3)]
    r2, enc2 = make(tmp_path)  # second index() must load from disk, not re-encode
    assert enc2.calls == []
    assert np.array_equal(r1._emb, r2._emb)


def test_dense_cache_key_changes_with_config():
    a = DenseRetriever(DenseConfig(model_name="fake/model"), encoder=BagOfWordsEncoder(), cache_dir=None)
    b = DenseRetriever(DenseConfig(model_name="fake/model", passage_prefix=""), encoder=BagOfWordsEncoder(), cache_dir=None)
    assert a.cache_key(DOCS) != b.cache_key(DOCS)


def test_mean_pool_ignores_padding():
    torch = pytest.importorskip("torch")
    hidden = torch.tensor([[[1.0, 1.0], [3.0, 3.0], [100.0, 100.0]]])
    mask = torch.tensor([[1, 1, 0]])
    assert torch.allclose(pool(hidden, mask, "mean"), torch.tensor([[2.0, 2.0]]))
    assert torch.allclose(pool(hidden, mask, "cls"), torch.tensor([[1.0, 1.0]]))


def test_rrf_rewards_agreement():
    a = {"q": [("x", 9.0), ("y", 5.0), ("z", 1.0)]}
    b = {"q": [("y", 0.9), ("w", 0.8), ("x", 0.1)]}
    fused = rrf([a, b], k_rrf=60)["q"]
    assert fused[0][0] in {"x", "y"} and fused[1][0] in {"x", "y"}
    assert fused[0][1] == pytest.approx(1 / 61 + 1 / 62)  # x and y tie: (1,3) vs (2,1)
    assert {d for d, _ in fused} == {"x", "y", "z", "w"}


def test_minmax():
    assert minmax([("a", 10.0), ("b", 5.0), ("c", 0.0)]) == {"a": 1.0, "b": 0.5, "c": 0.0}
    assert minmax([("a", 3.0), ("b", 3.0)]) == {"a": 1.0, "b": 1.0}
    assert minmax([]) == {}


def test_weighted_fusion_extremes():
    a = {"q": [("x", 10.0), ("y", 0.0)]}
    b = {"q": [("y", 0.9), ("x", 0.1)]}
    assert [d for d, _ in weighted_fusion(a, b, alpha=1.0)["q"]] == ["x", "y"]
    assert [d for d, _ in weighted_fusion(a, b, alpha=0.0)["q"]] == ["y", "x"]
    with pytest.raises(ValueError):
        weighted_fusion(a, b, alpha=1.5)


def test_holm_adjust():
    adj = holm_adjust([0.01, 0.04, 0.03, 0.5])
    # sorted: 0.01*4=0.04, 0.03*3=0.09, 0.04*2=0.08 -> raised to 0.09 (monotone), 0.5*1
    assert adj == pytest.approx([0.04, 0.09, 0.09, 0.5])
