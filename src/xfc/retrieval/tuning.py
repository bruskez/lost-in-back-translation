"""Grid search for BM25 hyper-parameters on the training split.

Tuning on train and reporting on dev (our test set) keeps the lexical baseline
strong without leaking test information, which is what the track asks for
("a well-configured lexical retriever, not a strawman").
"""

from __future__ import annotations

import itertools
from dataclasses import replace
from typing import Mapping, Sequence

import pandas as pd

from xfc.data.scifact import Document
from xfc.evaluation.metrics import aggregate, per_query_metrics
from xfc.retrieval.bm25 import BM25Config, BM25Retriever, TokenizerConfig


def grid_search_bm25(
    documents: Sequence[Document],
    queries: Mapping[str, str],
    qrels: Mapping[str, set[str]],
    k1_values: Sequence[float],
    b_values: Sequence[float],
    tokenizer_variants: Mapping[str, TokenizerConfig],
    include_title_values: Sequence[bool] = (True,),
    k: int = 100,
) -> pd.DataFrame:
    """Evaluate every combination; returns one row per configuration."""
    rows = []
    for (tok_name, tok_cfg), include_title in itertools.product(
        tokenizer_variants.items(), include_title_values
    ):
        # Tokenise once per preprocessing variant, then only rebuild the index.
        retriever = BM25Retriever(
            BM25Config(k1=k1_values[0], b=b_values[0], include_title=include_title, tokenizer=tok_cfg)
        )
        retriever.index(documents)
        for k1, b in itertools.product(k1_values, b_values):
            retriever.set_params(k1, b)
            run = retriever.search(queries, k=k)
            metrics = aggregate(per_query_metrics(run, qrels))
            rows.append(
                {"tokenizer": tok_name, "include_title": include_title, "k1": k1, "b": b, **metrics}
            )
    return pd.DataFrame(rows)


def best_config(
    results: pd.DataFrame,
    tokenizer_variants: Mapping[str, TokenizerConfig],
    metric: str = "ndcg@10",
) -> tuple[BM25Config, pd.Series]:
    """Pick the configuration with the highest ``metric`` (ties: first in grid order)."""
    best = results.loc[results[metric].idxmax()]
    cfg = BM25Config(
        k1=float(best["k1"]),
        b=float(best["b"]),
        include_title=bool(best["include_title"]),
        tokenizer=replace(tokenizer_variants[best["tokenizer"]]),
    )
    return cfg, best
