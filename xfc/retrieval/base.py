"""Common interface for all retrievers (lexical, dense, hybrid)."""

from __future__ import annotations

import csv
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Mapping, Sequence

from xfc.data.scifact import Document

# A run maps a query id to its ranked list of (doc_id, score), best first.
Run = dict[str, list[tuple[str, float]]]


class Retriever(ABC):
    """Index a corpus once, then rank documents for many queries."""

    name: str = "retriever"

    @abstractmethod
    def index(self, documents: Sequence[Document]) -> None:
        """Build the index over the corpus."""

    @abstractmethod
    def search(self, queries: Mapping[str, str], k: int = 100) -> Run:
        """Return the top-k documents for each query (query id -> query text)."""


def save_run(run: Run, path: str | Path, tag: str = "run") -> None:
    """Save a run in TREC format: qid Q0 docid rank score tag."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=" ")
        for qid, ranking in run.items():
            for rank, (doc_id, score) in enumerate(ranking, start=1):
                w.writerow([qid, "Q0", doc_id, rank, f"{score:.6f}", tag])


def load_run(path: str | Path) -> Run:
    """Read a run in TREC format (qid Q0 doc_id rank score tag)."""
    run: Run = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            qid, _, doc_id, _rank, score, _tag = line.split()
            run.setdefault(qid, []).append((doc_id, float(score)))
    return run
