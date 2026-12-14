"""Claim verification with a Natural Language Inference (NLI) classifier.

An NLI model reads a pair (premise, hypothesis) and says whether the premise
*entails* the hypothesis, *contradicts* it, or neither (*neutral*). For fact
checking, the premise is the evidence (an abstract) and the hypothesis is the
claim, so the three NLI classes map onto the three SciFact verdicts:

    entailment    -> SUPPORT
    neutral       -> NEI (not enough info)
    contradiction -> CONTRADICT

The model is a BERT-style encoder with a classification head on the first
token (as in the course, L1.3): the pair is given as
``[CLS] premise [SEP] hypothesis [SEP]`` and the head reads the vector of [CLS].
It is used off the shelf (no fine-tuning on SciFact), so the verifier is the
same for every retrieval system and any difference comes from the evidence.

Every (premise, hypothesis) score is cached on disk: many pairs are shared
between conditions (e.g. a gold abstract that is also retrieved).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol, Sequence

import numpy as np

# Fixed order of the probability columns everywhere in the package.
VERDICTS = ("SUPPORT", "NEI", "CONTRADICT")
_NLI_TO_VERDICT = {"entailment": "SUPPORT", "neutral": "NEI", "contradiction": "CONTRADICT"}


@dataclass
class NLIConfig:
    """NLI model name, maximum input length and batch size."""
    model_name: str = "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli"
    max_length: int = 512
    batch_size: int = 8


class PairScorer(Protocol):
    """Anything that scores (premise, hypothesis) pairs with NLI probabilities."""
    name: str

    def score(self, premises: Sequence[str], hypotheses: Sequence[str]) -> np.ndarray:
        """Return an (n, 3) array of probabilities in the order of ``VERDICTS``."""


class NLIModel:
    """Hugging Face sequence-pair classifier, with its labels mapped onto ``VERDICTS``."""

    def __init__(self, config: NLIConfig | None = None, device: str | None = None):
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        self.config = config or NLIConfig()
        self.name = self.config.model_name
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(self.name)
        # float32 explicitly: these checkpoints are stored in fp16, which transformers 5
        # keeps by default and which is ~13x slower on a CPU without native fp16.
        self.model = (
            AutoModelForSequenceClassification.from_pretrained(self.name, dtype=torch.float32)
            .to(self.device)
            .eval()
        )
        id2label = {int(i): l.lower() for i, l in self.model.config.id2label.items()}
        if set(id2label.values()) != set(_NLI_TO_VERDICT):
            raise ValueError(f"{self.name}: unexpected labels {id2label}")
        # column j of the output = model logit index for VERDICTS[j]
        inv = {_NLI_TO_VERDICT[l]: i for i, l in id2label.items()}
        self._columns = [inv[v] for v in VERDICTS]
        self._torch = torch

    def score(self, premises: Sequence[str], hypotheses: Sequence[str]) -> np.ndarray:
        """Return an (n, 3) array of probabilities in the order of ``VERDICTS``."""
        out = np.zeros((len(premises), 3), dtype=np.float32)
        bs = self.config.batch_size
        # Long premises first: batches of similar length waste less padding.
        order = np.argsort([-len(p) for p in premises], kind="stable")
        for start in range(0, len(order), bs):
            idx = order[start : start + bs]
            enc = self.tokenizer(
                [premises[i] for i in idx],
                [hypotheses[i] for i in idx],
                truncation="only_first",  # if too long, cut the evidence, never the claim
                max_length=self.config.max_length,
                padding=True,
                return_tensors="pt",
            ).to(self.device)
            with self._torch.inference_mode():
                probs = self.model(**enc).logits.softmax(-1).float().cpu().numpy()
            out[idx] = probs[:, self._columns]
        return out

    def info(self) -> dict:
        """Model name and revision, saved next to the results."""
        import transformers

        return {
            "model": self.name,
            "revision": getattr(self.model.config, "_commit_hash", None),
            "device": self.device,
            "transformers": transformers.__version__,
            "torch": self._torch.__version__,
        }


class CachedScorer:
    """Wraps a scorer with an append-only JSONL cache keyed by (model, premise, hypothesis)."""

    def __init__(self, scorer: PairScorer, cache_dir: str | Path | None = ".cache/nli"):
        self.scorer = scorer
        self.name = scorer.name
        self.path = Path(cache_dir) / f"{scorer.name.replace('/', '__')}.jsonl" if cache_dir else None
        self._cache: dict[str, list[float]] = {}
        if self.path is not None and self.path.exists():
            with open(self.path, encoding="utf-8") as f:
                for line in f:
                    rec = json.loads(line)
                    self._cache[rec["key"]] = rec["p"]

    def _key(self, premise: str, hypothesis: str) -> str:
        h = hashlib.sha256(f"{self.name}\x00{premise}\x00{hypothesis}".encode())
        return h.hexdigest()[:32]

    def score(self, premises: Sequence[str], hypotheses: Sequence[str], chunk: int = 64,
              show_progress: bool = False) -> np.ndarray:
        """Return an (n, 3) array of probabilities in the order of ``VERDICTS``."""
        keys = [self._key(p, h) for p, h in zip(premises, hypotheses)]
        todo = list(dict.fromkeys(k for k in keys if k not in self._cache))
        first = {k: i for i, k in reversed(list(enumerate(keys)))}
        # Score in chunks and append to disk after each one: a long run can be resumed.
        for start in range(0, len(todo), chunk):
            part = todo[start : start + chunk]
            probs = self.scorer.score([premises[first[k]] for k in part], [hypotheses[first[k]] for k in part])
            new = {k: [round(float(x), 6) for x in p] for k, p in zip(part, probs)}
            self._cache.update(new)
            if self.path is not None:
                self.path.parent.mkdir(parents=True, exist_ok=True)
                with open(self.path, "a", encoding="utf-8") as f:
                    for k, p in new.items():
                        f.write(json.dumps({"key": k, "p": p}) + "\n")
            if show_progress:
                print(f"\r  {self.name}: {min(start + chunk, len(todo))}/{len(todo)} new pairs", end="", flush=True)
        if show_progress and todo:
            print()
        return np.array([self._cache[k] for k in keys], dtype=np.float32).reshape(-1, 3)
