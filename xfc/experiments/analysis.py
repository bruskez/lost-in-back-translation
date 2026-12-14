"""Phase 4: which claim properties explain the failures of retrieval and verification?

1. Claim features (numbers, acronyms, negation, rarity, lexical overlap with the
   evidence, terms lost by the translation, subword fertility).
2. Stratified retrieval and verdict tables with bootstrap CIs.
3. Logistic regressions of "gold abstract at rank 1" for each system, and OLS of
   the per-claim difference dense - lexical.
4. Case study of the claims with a translated acronym (too few for statistics).
5. Sample of failures for the manual error analysis: a sheet of y/n/? questions
   (annotations/error_annotation.md) whose answers are never overwritten, and the
   set of causes of each failure (facts computed here + the annotator's answers).

Usage:
    python main.py analysis
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from xfc.analysis import (
    FeatureExtractor,
    acronym_translated,
    annotation_status,
    binarize,
    build_sample,
    cause_table,
    causes,
    logistic,
    merge_answers,
    ols,
    read_sheet,
    stratify,
    write_sheet,
)
from xfc.data import SciFactDataset
from xfc.data.translations import load_column, load_translations
from xfc.retrieval import Tokenizer, TokenizerConfig, load_run

SYSTEMS = ["bm25_en", "bm25_it2en", "me5_en", "me5_it", "hyb_w_it"]
BINARY = ["has_number", "has_acronym", "negation", "mt_lost_gold_term"]
CONTINUOUS = ["idf_max", "overlap_gold", "fertility_it"]


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="main.py analysis")
    p.add_argument("--data", type=Path, default=Path("data/scifact"))
    p.add_argument("--retrieval", type=Path, default=Path("results/retrieval"))
    p.add_argument("--verification", type=Path, default=Path("results/verification"))
    p.add_argument("--out", type=Path, default=Path("results/analysis"))
    p.add_argument("--annotations", type=Path, default=Path("annotations"))
    args = p.parse_args(argv)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)

    ds = SciFactDataset.from_dir(args.data)
    claims = {c.claim_id: c for c in ds.get_claims("dev")}
    tr = load_translations("translations/claims_dev_it.csv")
    texts = {"it": {cid: t.claim_it for cid, t in tr.items()},
             "it2en": load_column("translations/claims_dev_it2en_opus.csv", "claim_en_mt")}
    acronym_ids = acronym_translated({cid: t.note for cid, t in tr.items()})

    # ------------------------------------------------------------ 1. features
    tok_cfg = json.loads((Path("results/bm25_en/config_tuned.json")).read_text())["tokenizer"]
    from transformers import AutoTokenizer

    subword = AutoTokenizer.from_pretrained("intfloat/multilingual-e5-small")
    fx = FeatureExtractor(Tokenizer(TokenizerConfig(**tok_cfg)), ds.corpus, subword)
    feats = fx.extract(claims.values(), texts["it"], texts["it2en"])
    feats["mt_lost_gold_term"] = feats["n_lost_gold_terms"] > 0
    feats["acronym_translated"] = feats.index.isin(acronym_ids)
    feats.to_csv(out / "claim_features.csv")

    # ------------------------------------------------------------ 2. retrieval, stratified
    pq = {s: pd.read_csv(args.retrieval / "per_query" / f"{s}_evidence.csv", index_col=0, dtype={"qid": str})
          for s in SYSTEMS}
    for s in pq:
        pq[s].index = pq[s].index.astype(str)
    ev_ids = pq["bm25_en"].index
    fe = binarize(feats.loc[ev_ids], CONTINUOUS)
    strat_cols = BINARY + [f"{c}_high" for c in CONTINUOUS]
    ndcg = {s: pq[s]["ndcg@10"] for s in SYSTEMS}
    retrieval_strata = stratify(ndcg, fe, strat_cols)
    retrieval_strata.to_csv(out / "retrieval_strata.csv", index=False)

    # ------------------------------------------------------------ 3. regressions
    reg_rows = []
    for s in ["bm25_en", "bm25_it2en", "me5_it"]:
        y = pq[s]["success@1"].astype(int)
        res = logistic(y, fe, BINARY, CONTINUOUS)
        res.insert(0, "system", s)
        reg_rows.append(res.reset_index(names="predictor"))
        print(f"logit success@1 {s}: n={res.attrs['n']} successes={res.attrs['events']} "
              f"failures={res.attrs['non_events']} pseudo-R2={res.attrs['pseudo_r2']:.3f}")
    logit_table = pd.concat(reg_rows, ignore_index=True)
    logit_table.to_csv(out / "logit_success_at_1.csv", index=False)

    diff = pq["me5_it"]["ndcg@10"] - pq["bm25_it2en"]["ndcg@10"]
    ols_table = ols(diff, fe, BINARY, CONTINUOUS)
    ols_table.to_csv(out / "ols_me5_minus_bm25.csv")
    print(f"OLS nDCG@10 me5_it - bm25_it2en: n={ols_table.attrs['n']} R2={ols_table.attrs['r2']:.3f}")

    # ------------------------------------------------------------ verdicts, stratified (all 300 claims)
    verdict = {}
    for name in ["deberta_gold_it2en", "deberta_bm25_it2en", "deberta_me5_it", "mdeberta_me5_it"]:
        v = pd.read_csv(args.verification / "per_claim" / f"{name}.csv", index_col=0, dtype={"claim_id": str})
        v.index = v.index.astype(str)
        verdict[name] = (v["label"] == v["pred"]).astype(float)
    fv = feats.copy()
    for lab in ["SUPPORT", "NEI", "CONTRADICT"]:
        fv[f"label_{lab.lower()}"] = fv["label"] == lab
    verdict_strata = stratify(verdict, fv, ["label_support", "label_nei", "label_contradict",
                                            "negation", "has_number", "has_acronym"])
    verdict_strata.to_csv(out / "verdict_strata.csv", index=False)

    # ------------------------------------------------------------ 4. translated acronyms (case study)
    ranks = {s: pq[s]["first_rel_rank"] for s in ["bm25_en", "bm25_it2en", "me5_en", "me5_it"]}
    case = pd.DataFrame({"claim_en": [claims[c].text for c in sorted(acronym_ids, key=int)],
                         "claim_it2en": [texts["it2en"][c] for c in sorted(acronym_ids, key=int)]},
                        index=sorted(acronym_ids, key=int))
    for s, r in ranks.items():
        case[f"rank_{s}"] = [r.get(c, float("nan")) for c in case.index]
    case.to_csv(out / "case_translated_acronyms.csv", index_label="claim_id")

    # ------------------------------------------------------------ 5. error sample for annotation
    runs = {s: load_run(args.retrieval / "runs" / f"{s}_dev.trec") for s in ["bm25_it2en", "me5_it"]}
    top1 = {s: {q: r[0][0] for q, r in run.items() if r} for s, run in runs.items()}
    decomposition = pd.read_csv(args.verification / "per_claim" / "decomposition_deberta_bm25_it2en.csv",
                                index_col=0, dtype={"claim_id": str})
    decomposition.index = decomposition.index.astype(str)
    oracle = pd.read_csv(args.verification / "per_claim" / "deberta_gold_it2en.csv", index_col=0,
                         dtype={"claim_id": str, "deciding_doc": str})
    oracle.index = oracle.index.astype(str)
    pipeline = pd.read_csv(args.verification / "per_claim" / "deberta_bm25_it2en.csv", index_col=0,
                           dtype={"claim_id": str, "deciding_doc": str})
    pipeline.index = pipeline.index.astype(str)
    nli_tok = AutoTokenizer.from_pretrained("MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli")
    sample = build_sample(claims, ds.corpus, texts, feats, ranks, decomposition, pipeline["deciding_doc"],
                          oracle, top1, nli_tok, acronym_ids)
    sheet = args.annotations / "error_annotation.md"
    args.annotations.mkdir(parents=True, exist_ok=True)
    annotated = merge_answers(sample, read_sheet(sheet))  # stops on invalid answers, before writing anything
    write_sheet(annotated, sheet)
    annotated["causes"] = [";".join(causes(r)) for _, r in annotated.iterrows()]
    annotated.to_csv(args.annotations / "error_annotation.csv", index=False, encoding="utf-8")
    causes_table = cause_table(annotated)
    causes_table.to_csv(out / "error_causes.csv", index=False)
    status = annotation_status(annotated)
    (out / "annotation_status.json").write_text(json.dumps(status, indent=2))
    # translate-then-BM25 failures: did the translation change the meaning, or only the words?
    bm = annotated[(annotated["error_type"] == "retrieval") & annotated["q_mt_meaning"].isin(["y", "n", "?"])]
    mt_cross = pd.crosstab(
        bm["q_mt_meaning"].map({"y": "meaning kept", "n": "meaning changed", "?": "uncertain"}).rename("translation"),
        [bm["causes"].str.contains("mt_lost_shared_term").rename("lost shared term"),
         bm["causes"].str.contains("vocabulary_mismatch_in_en").rename("BM25 fails on EN too")],
        margins=True)
    mt_cross.to_csv(out / "mt_failure_crosstab.csv")
    stale = out / "annotation_agreement.json"
    if stale.exists():
        stale.unlink()

    # ------------------------------------------------------------ print
    pd.set_option("display.width", 220)
    print("\nFeature prevalence (300 dev claims):")
    print(feats[BINARY + ["acronym_translated"]].mean().round(3).to_string())
    print("\nRetrieval nDCG@10 by claim property (188 claims with evidence):")
    print(retrieval_strata[["property", "value", "n", *SYSTEMS]].to_string(index=False, float_format="%.3f"))
    print("\nLogistic regression, P(gold abstract at rank 1):")
    print(logit_table[["system", "predictor", "coef", "ci_low", "ci_high", "odds_ratio", "p"]]
          .to_string(index=False, float_format="%.3f"))
    print("\nOLS, nDCG@10 me5_it - bm25_it2en:")
    print(ols_table.to_string(float_format="%.3f"))
    print("\nVerdict accuracy by property:")
    print(verdict_strata[["property", "value", "n", *verdict]].to_string(index=False, float_format="%.3f"))
    print("\nTranslated acronyms (case study):")
    print(case.to_string())
    print(f"\nError sample -> {sheet}")
    print(json.dumps(status, indent=1))
    print("\nTranslate-then-BM25 failures, translation x facts:")
    print(mt_cross.to_string())
    print(causes_table[["error_type", "cause", "source", "n_applicable", "n_with_cause", "n_uncertain", "n_missing"]]
          .to_string(index=False))


if __name__ == "__main__":
    main()
