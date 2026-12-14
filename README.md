# Lost in Back-Translation?

Project for the Natural Language Processing course (2026-27), **Track 2: Fact-Checking and Retrieval**.
Report: [`Report.pdf`](Report.pdf).

**Question.** A health claim is written in Italian, the scientific evidence is in English. Is it better to
translate the claim and search with BM25 (*translate-then-BM25*), or to search directly with a multilingual
encoder? Which claims does each approach miss, and how do retrieval errors change the final verdict
(SUPPORT / CONTRADICT / NOT ENOUGH INFO)?

**Reference paper.** Pikuliak et al., *Multilingual Previously Fact-Checked Claim Retrieval*, EMNLP 2023.

## Overview

- **Data.** SciFact (5,183 abstracts). The 300 dev claims were translated into Italian (LLM draft, fully
  post-edited by the author) and translated back into English with a different system (OPUS-MT).
- **Retrieval.** BM25 tuned on train, English and multilingual E5 encoders, and two ways of combining them.
- **Verdict.** An off-the-shelf NLI model (DeBERTa-v3) reads the claim and the retrieved abstracts.
- **Error analysis.** Claim properties, logistic regressions and 101 failures inspected by hand.

## Main results (dev set)

| | Result |
|---|---|
| Retrieval, nDCG@10 (188 claims) | translate-then-BM25 **0.785**, multilingual encoder on Italian **0.730** (difference not significant); combined **0.853**, on par with BM25 on the English claim (0.842) |
| Verdict, macro-F1 (300 claims) | no evidence 0.180, gold evidence 0.672, Italian pipeline 0.554: the verifier is the bottleneck |
| Why BM25 fails | the back-translation uses a different word from the abstract (odds ratio 0.21); 29 of 36 failing translations keep the meaning |

## Installation

```bash
pip install -e ".[dev,mt,analysis,notebooks]"   # Python >= 3.11; CPU is enough
python main.py download                          # SciFact official release, checked with SHA-256
pytest                                           # 44 tests
```

## Usage

Every step is a sub-command of `main.py` (`python main.py <command> -h` for its options):

```bash
python main.py stats                                        # dataset statistics
python main.py bm25 --config configs/bm25_en.toml           # BM25 on English claims, tuned on train (~12 min)
python main.py translate                                    # Italian -> English with OPUS-MT
python main.py retrieval --config configs/retrieval.toml    # RQ1, all retrievers (~35 min the first time)
python main.py verification --config configs/verification.toml   # RQ2, NLI verdicts (~1 h the first time)
python main.py analysis                                     # RQ3, claim properties and manual causes
python main.py figures                                      # figures of the report
```

Embeddings and NLI scores are cached in `.cache/`, so later runs take seconds. Everything was run on a
laptop CPU (Intel i5-8250U, no GPU) with small open models (33M-280M parameters).

The notebooks in `notebooks/` show the results (01 retrieval, 02 verdict, 03 error analysis). The
per-claim files they read are not in the repository: run `retrieval` and `verification` first.

## Project structure

```
├── main.py                 # command-line entry point
├── Report.pdf              # the report (LaTeX sources in paper/)
├── src/xfc/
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
├── tests/                  # unit tests
└── paper/                  # LaTeX sources and figures of the report
```

## Use of generative AI

Claude Opus 5.5 (Anthropic) was used to produce the draft Italian translation of the dev claims (fully
post-edited by the author), as a coding assistant to design the experiments and write the code (covered by
unit tests; every result re-run and checked), and to draft the report and the presentation from the result
files (every number checked by the author). The manual error analysis (117 answers) was done by the author;
no LLM was used as a judge. Details in the report.
