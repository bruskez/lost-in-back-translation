# Lost in Back-Translation?
A project for the Natural Language Processing course focused on **comparing lexical and embedding-based retrieval for claim verification**, analyzing when and why each approach succeeds or fails from evidence retrieval to the final verdict.

## Overview

**Question.** A health claim is written in Italian, the scientific evidence is in English. Is it better to
translate the claim and search with BM25 (*translate-then-BM25*), or to search directly with a multilingual
encoder? Which claims does each approach miss, and how do retrieval errors change the final verdict
(SUPPORT / CONTRADICT / NOT ENOUGH INFO)?
- **Data.** SciFact (5,183 abstracts). The 300 dev claims were translated into Italian (LLM draft, fully
  post-edited by the author) and translated back into English with a different system (OPUS-MT).
- **Retrieval.** BM25 tuned on train, English and multilingual E5 encoders, and two ways of combining them.
- **Verdict.** An off-the-shelf NLI model (DeBERTa-v3) reads the claim and the retrieved abstracts.
- **Error analysis.** Claim properties, logistic regressions and 101 failures inspected by hand.

## Installation

```bash
pip install -e ".[dev,mt,analysis,notebooks]"   # Python >= 3.11; CPU is enough
pytest                                           # 44 tests
```

## Usage

All experiments run through the command-line interface of `main.py`, one sub-command per step:

```bash
python main.py --help              # list of commands
python main.py <command> --help    # options of one command
```

**1. Data preparation.** Download the official SciFact release (checked with SHA-256) into `data/scifact/`
and compute the dataset statistics:

```bash
python main.py download
python main.py stats
```

**2. Translation.** Check the post-edited Italian claims against SciFact, then translate them back into
English with OPUS-MT. Both files are already in `translations/`: this step only regenerates the
back-translation.

```bash
python main.py translation-report
python main.py translate
```

**3. Experiments.** Tune BM25 on the train claims (English, upper bound; the tuned parameters are reused by
all BM25 systems), then run retrieval (RQ1) and verification (RQ2). Run them in this order:

```bash
python main.py bm25 --config configs/bm25_en.toml                  # ~12 min
python main.py retrieval --config configs/retrieval.toml           # ~35 min the first time
python main.py verification --config configs/verification.toml     # ~1 h the first time
```

**4. Analysis and figures.** Claim properties, regressions and manual error causes (RQ3), then the
figures of the report:

```bash
python main.py analysis
python main.py figures
```

Outputs are written to `results/` (one folder per step).
Embeddings and NLI scores are cached in `.cache/`, so later runs take seconds. Everything was run on a
laptop CPU (Intel i5-8250U, no GPU) with small open models (33M-280M parameters).

**Notebooks.** `notebooks/` shows the results (01 retrieval, 02 verdict, 03 error analysis), importing
from the `xfc` package. The per-claim files they read are not in the repository: run `retrieval` and
`verification` first.

## Project structure

```
├── main.py                 # command-line entry point
├── Report.pdf              # the report
├── xfc/                    # Python package with all the logic
│   ├── data/               # SciFact loader, Italian claims
│   ├── retrieval/          # BM25, dense encoders, fusion, BM25 tuning
│   ├── verification/       # NLI verifier and verdict pipeline
│   ├── evaluation/         # retrieval and verdict metrics, bootstrap and paired tests
│   ├── analysis/           # claim properties, regressions, manual error analysis
│   ├── experiments/        # one module per main.py command
│   └── translation.py      # OPUS-MT wrapper
├── configs/                # settings of each experiment
├── translations/           # Italian claims (draft and post-edited) and back-translations
├── annotations/            # manual error analysis: answers and codebook
├── results/                # summaries, paired tests and analysis files
├── notebooks/              # demos and plots
└── tests/                  # unit tests
```
