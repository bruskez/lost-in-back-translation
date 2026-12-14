"""Machine translation wrappers.

The back-translation IT -> EN must come from a DIFFERENT system than the one
that produced the Italian draft (EN -> IT, here an LLM). Otherwise the
round trip tends to reproduce the original English wording and artificially
favours lexical retrieval (round-trip bias).

``MarianTranslator`` wraps the OPUS-MT models (Tiedemann & Thottingal, 2020),
small (~75M parameters) encoder-decoder models that run on a laptop CPU.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Sequence


class Translator(ABC):
    """Interface of a machine translation system."""
    name: str = "translator"

    @abstractmethod
    def translate(self, texts: Sequence[str]) -> list[str]:
        """Translate a batch of sentences, preserving order."""

    def info(self) -> dict:
        """Model name and revision, saved next to the translations."""
        return {"name": self.name}


class MarianTranslator(Translator):
    """OPUS-MT model from Hugging Face (e.g. Helsinki-NLP/opus-mt-it-en)."""

    def __init__(
        self,
        model_name: str = "Helsinki-NLP/opus-mt-it-en",
        batch_size: int = 16,
        num_beams: int = 4,
        max_new_tokens: int = 256,
        device: str | None = None,
    ):
        import torch
        from transformers import MarianMTModel, MarianTokenizer

        self.name = model_name
        self.batch_size = batch_size
        self.num_beams = num_beams
        self.max_new_tokens = max_new_tokens
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = MarianTokenizer.from_pretrained(model_name)
        self.model = MarianMTModel.from_pretrained(model_name, dtype=torch.float32).to(self.device).eval()
        self._torch = torch

    def translate(self, texts: Sequence[str]) -> list[str]:
        """Translate a batch of sentences with beam search, preserving order."""
        out: list[str] = []
        for i in range(0, len(texts), self.batch_size):
            batch = list(texts[i : i + self.batch_size])
            enc = self.tokenizer(batch, return_tensors="pt", padding=True, truncation=True).to(self.device)
            with self._torch.no_grad():
                gen = self.model.generate(
                    **enc,
                    num_beams=self.num_beams,  # beam search, deterministic
                    do_sample=False,
                    max_new_tokens=self.max_new_tokens,
                )
            out.extend(self.tokenizer.batch_decode(gen, skip_special_tokens=True))
        return out

    def info(self) -> dict:
        """Model name and revision, saved next to the translations."""
        import transformers

        return {
            "name": self.name,
            "revision": getattr(self.model.config, "_commit_hash", None),
            "num_beams": self.num_beams,
            "device": self.device,
            "transformers": transformers.__version__,
            "torch": self._torch.__version__,
        }
