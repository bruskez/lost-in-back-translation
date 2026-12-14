"""Dense (bi-encoder) retrieval.

A bi-encoder maps the query and every document *independently* to a vector;
relevance is the cosine similarity of the two vectors:

    score(q, d) = cos(E(prefix_q + q), E(prefix_d + d))

Because documents are encoded without seeing the query, the corpus is encoded
once and cached; at search time only the (short) claims are encoded.

Models used in this project (both from the E5 family, Wang et al., 2022/2024):

* ``intfloat/e5-small-v2``: English-only, 33M parameters.
* ``intfloat/multilingual-e5-small``: same recipe, multilingual (XLM-R based),
  118M parameters. Its embedding space is shared across languages, so an
  Italian claim can be compared directly with an English abstract.

E5 models were trained with the prefixes ``"query: "`` and ``"passage: "``,
mean pooling over the last hidden states and L2 normalisation. Using them
differently (no prefix, CLS pooling) silently degrades retrieval, so all three
choices are explicit in :class:`DenseConfig`.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Literal, Mapping, Protocol, Sequence

import numpy as np

from xfc.data.scifact import Document
from xfc.retrieval.base import Retriever, Run

Kind = Literal["query", "passage"]


@dataclass
class DenseConfig:
    """Encoder name, E5 prefixes, pooling, normalisation and batch options."""
    model_name: str = "intfloat/multilingual-e5-small"
    query_prefix: str = "query: "
    passage_prefix: str = "passage: "
    pooling: Literal["mean", "cls"] = "mean"
    normalize: bool = True
    max_length: int = 512
    batch_size: int = 32
    include_title: bool = True


class Encoder(Protocol):
    """Anything that turns texts into a (n, dim) float32 matrix."""

    name: str

    def encode(self, texts: Sequence[str], kind: Kind) -> np.ndarray:
        """Embed texts as queries or passages, one row per text."""
        ...


def pool(hidden, mask, pooling: str = "mean"):
    """Turn token vectors (batch, seq, dim) into one vector per text (torch tensors).

    Mean pooling averages only real tokens: padding positions (mask = 0) must not
    count, otherwise a text's vector would depend on the other texts in its batch.
    """
    if pooling == "cls":
        return hidden[:, 0]
    m = mask.unsqueeze(-1).to(hidden.dtype)
    return (hidden * m).sum(1) / m.sum(1).clamp(min=1e-9)


def l2_normalize(x: np.ndarray) -> np.ndarray:
    """Scale each row to unit length, so that the dot product is the cosine similarity."""
    return x / np.clip(np.linalg.norm(x, axis=1, keepdims=True), 1e-12, None)


class HFEncoder:
    """Transformer encoder from the Hugging Face hub (plain ``transformers``)."""

    def __init__(self, config: DenseConfig, device: str | None = None):
        import torch
        from transformers import AutoModel, AutoTokenizer

        self.config = config
        self.name = config.model_name
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(config.model_name)
        # float32 explicitly: transformers 5 loads checkpoints in their stored dtype, and
        # fp16 matmuls are emulated (about 10x slower) on CPUs without native fp16 support.
        self.model = AutoModel.from_pretrained(config.model_name, dtype=torch.float32).to(self.device).eval()
        self._torch = torch

    def encode(self, texts: Sequence[str], kind: Kind, show_progress: bool = False) -> np.ndarray:
        """Embed texts as queries or passages (with the matching prefix), in the original order."""
        prefix = self.config.query_prefix if kind == "query" else self.config.passage_prefix
        texts = [prefix + t for t in texts]
        # Sort by length so each batch has similar lengths (much less padding on CPU),
        # then restore the original order.
        order = np.argsort([len(t) for t in texts])[::-1]
        out = np.zeros((len(texts), self.model.config.hidden_size), dtype=np.float32)
        bs = self.config.batch_size
        for start in range(0, len(texts), bs):
            idx = order[start : start + bs]
            enc = self.tokenizer(
                [texts[i] for i in idx],
                padding=True,
                truncation=True,
                max_length=self.config.max_length,
                return_tensors="pt",
            ).to(self.device)
            with self._torch.inference_mode():
                hidden = self.model(**enc).last_hidden_state
            vec = pool(hidden, enc["attention_mask"], self.config.pooling)
            out[idx] = vec.float().cpu().numpy()
            if show_progress:
                print(f"\r  encoded {min(start + bs, len(texts))}/{len(texts)}", end="", flush=True)
        if show_progress:
            print()
        return l2_normalize(out) if self.config.normalize else out

    def info(self) -> dict:
        """Model name and revision, saved next to the results for reproducibility."""
        import transformers

        return {
            "model": self.name,
            "revision": getattr(self.model.config, "_commit_hash", None),
            "device": self.device,
            "transformers": transformers.__version__,
            "torch": self._torch.__version__,
        }


class DenseRetriever(Retriever):
    """Exhaustive cosine-similarity search over cached document embeddings.

    5k abstracts x 384 dimensions fit in a few MB, so exact search with one
    matrix product is both simpler and more faithful than an approximate index.
    """

    def __init__(
        self,
        config: DenseConfig | None = None,
        encoder: Encoder | None = None,
        cache_dir: str | Path | None = ".cache/embeddings",
    ):
        self.config = config or DenseConfig()
        self.encoder = encoder if encoder is not None else HFEncoder(self.config)
        self.cache_dir = Path(cache_dir) if cache_dir else None
        self.name = f"dense({self.config.model_name})"
        self._doc_ids: list[str] = []
        self._emb: np.ndarray | None = None

    # ---------------------------------------------------------------- indexing
    def cache_key(self, documents: Sequence[Document]) -> str:
        """Changes whenever the model, the encoding options or the corpus change."""
        h = hashlib.sha256()
        h.update(json.dumps(asdict(self.config), sort_keys=True).encode())
        for d in documents:
            h.update(d.doc_id.encode())
            h.update(d.text(self.config.include_title).encode())
        slug = self.config.model_name.replace("/", "__")
        return f"{slug}_{h.hexdigest()[:16]}"

    def index(self, documents: Sequence[Document], show_progress: bool = False) -> None:
        """Embed the corpus, or load the embeddings from the disk cache."""
        self._doc_ids = [d.doc_id for d in documents]
        path = self.cache_dir / f"{self.cache_key(documents)}.npy" if self.cache_dir else None
        if path is not None and path.exists():
            self._emb = np.load(path)
            return
        texts = [d.text(include_title=self.config.include_title) for d in documents]
        kwargs = {"show_progress": show_progress} if isinstance(self.encoder, HFEncoder) else {}
        self._emb = self.encoder.encode(texts, "passage", **kwargs).astype(np.float32)
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            np.save(path, self._emb)

    # ---------------------------------------------------------------- search
    def encode_queries(self, texts: Sequence[str]) -> np.ndarray:
        """Embed a list of queries."""
        return self.encoder.encode(list(texts), "query").astype(np.float32)

    def search(self, queries: Mapping[str, str], k: int = 100) -> Run:
        """Return the top-k documents for each query by cosine similarity."""
        if self._emb is None:
            raise RuntimeError("Call index() before search().")
        qids = list(queries)
        if not qids:
            return {}
        scores = self.encode_queries([queries[q] for q in qids]) @ self._emb.T
        k = min(k, len(self._doc_ids))
        top = np.argpartition(-scores, k - 1, axis=1)[:, :k]
        run: Run = {}
        for row, qid in enumerate(qids):
            cand = top[row][np.argsort(-scores[row, top[row]], kind="stable")]
            run[qid] = [(self._doc_ids[i], float(scores[row, i])) for i in cand]
        return run

    def score_all(self, query: str) -> np.ndarray:
        """Cosine similarity of one query with every document."""
        if self._emb is None:
            raise RuntimeError("Call index() before score_all().")
        return (self.encode_queries([query]) @ self._emb.T)[0]

    @property
    def doc_ids(self) -> list[str]:
        """Ids of the indexed documents, in index order."""
        return self._doc_ids
