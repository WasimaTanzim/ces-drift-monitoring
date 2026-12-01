"""Usage: python src/build_dashboard_data.py notebook/outputs/tables dashboard/data

Builds the dashboard's data files from the result tables that
CES_Drift_Monitoring_Code.ipynb saves to outputs/tables. Only reshapes: no new numbers."""
import json, sys
from pathlib import Path
import pandas as pd

T = Path(sys.argv[1])          # outputs/tables folder
OUT = Path(sys.argv[2])
CODE = Path(__file__).read_text()

def label(k):                  # '2020Q1' -> 'Q1 2020'
    return f"{k[4:]} {k[:4]}"

def save(name, rows, inputs):
    meta = [{"label": "build.py", "value": CODE, "type": "code", "lang": "python"},
            {"label": "Input", "value": ", ".join(inputs)}]
    (OUT / f"{name}.json").write_text(json.dumps({"rows": rows, "meta": meta}, indent=1))

r = lambda v, n=3: None if pd.isna(v) else round(float(v), n)

cbpe = pd.read_csv(T / "06_cbpe_estimated_performance.csv")
real = pd.read_csv(T / "09_realized_vs_business_thresholds.csv")
pca = pd.read_csv(T / "11_multivariate_drift_pca.csv")
dc = pd.read_csv(T / "12_multivariate_drift_domain_classifier.csv")
out = pd.read_csv(T / "17_output_and_utilization_monitoring.csv")
avg = pd.read_csv(T / "21_summary_stats_average.csv")
dq = pd.read_csv(T / "20_data_quality_out_of_range.csv")
bv = pd.read_csv(T / "10_business_value.csv")

quarters = []
for i, k in enumerate(cbpe["chunk | key"]):
    dqa = dq.loc[dq["chunk | key"] == k, [c for c in dq.columns if c.endswith("| alert")]]
    bvr = bv.loc[bv["chunk"] == k]
    quarters.append({
        "quarter": label(k), "period": "2019 reference" if k.startswith("2019") else "2020 production",
        "est_f1": r(cbpe.loc[i, "f1 | value"]), "est_f1_alert": bool(cbpe.loc[i, "f1 | alert"]),
        "real_f1": r(real.loc[i, "f1 | value"]), "real_f1_alert": bool(real.loc[i, "f1 | alert"]),
        "est_precision": r(cbpe.loc[i, "precision | value"]),
        "real_precision": r(real.loc[i, "precision | value"], 4), "real_precision_alert": bool(real.loc[i, "precision | alert"]),
        "real_recall": r(real.loc[i, "recall | value"]), "real_roc_auc": r(real.loc[i, "roc_auc | value"]),
        "est_value": r(bvr["Estimated $/household"].iloc[0], 2) if len(bvr) else None,
        "pct_flagged": r(out.loc[i, "% flagged (y_pred=1)"], 1), "pct_high": r(out.loc[i, "% actual high spenders"], 1),
        "scored": int(out.loc[i, "Households scored"]), "flagged": int(out.loc[i, "Households flagged"]),
        "pca_error": r(pca.loc[i, "reconstruction_error | value"]), "pca_threshold": r(pca.loc[i, "reconstruction_error | upper_threshold"]),
        "pca_alert": bool(pca.loc[i, "reconstruction_error | alert"]),
        "dc_auroc": r(dc.loc[i, "domain_classifier_auroc | value"]), "dc_threshold": r(dc.loc[i, "domain_classifier_auroc | upper_threshold"]),
        "dc_alert": bool(dc.loc[i, "domain_classifier_auroc | alert"]),
        "dq_alerts": int(dqa.values.sum()),
        "food_away": r(avg.loc[i, "Food-Away | value"], 0), "food_home": r(avg.loc[i, "Food-Home | value"], 0),
    })
save("quarters", quarters, ["06_cbpe_estimated_performance.csv", "09_realized_vs_business_thresholds.csv",
     "10_business_value.csv", "11_multivariate_drift_pca.csv", "12_multivariate_drift_domain_classifier.csv",
     "17_output_and_utilization_monitoring.csv", "20_data_quality_out_of_range.csv", "21_summary_stats_average.csv"])

lab = pd.read_csv(T / "01_target_label_distribution.csv")
names = {"ces_2017_2019": "2017–2019", "ces_Q1_2020": "Q1 2020", "ces_Q2_2020": "Q2 2020",
         "ces_Q3_2020": "Q3 2020", "ces_Q4_2020": "Q4 2020"}
save("label_share", [{"period": names[p], "rows": int(n), "pct_high": r(v * 100, 1)}
     for p, n, v in zip(lab["Period"], lab["Rows"], lab["High lead-Food-Away Spending (Yes = 1)"])],
     ["01_target_label_distribution.csv"])

cd = pd.read_csv(T / "24_concept_drift.csv")
save("concept", [{"band": b, "rate_before": r(a, 1), "rate_2020": r(c, 1), "n_2020": int(n)}
     for b, a, c, n in zip(cd["Spend_bin"], cd["2017–2019"], cd["2020"], cd["n 2020"])],
     ["24_concept_drift.csv"])

op = pd.read_csv(T / "25_issue_resolution.csv")
op = op.rename(columns={"$ per household scored": "$ per household"})   # newer notebook runs use the clearer name
save("options", [{"option": o, "threshold": r(t), "precision": r(p), "recall": r(rc), "f1": r(f), "value": r(v, 2)}
     for o, t, p, rc, f, v in zip(op["Option"], op["Threshold"], op["Precision"], op["Recall"], op["F1"], op["$ per household"])],
     ["25_issue_resolution.csv"])

# One file the standalone dashboard can load without a web server (double-click index.html)
bundle = {n: json.loads((OUT / f"{n}.json").read_text())["rows"] for n in ["quarters", "label_share", "concept", "options"]}
(OUT / "bundle.js").write_text("window.DASH_DATA = " + json.dumps(bundle) + ";\n")
