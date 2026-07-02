from pathlib import Path

import pandas as pd

from .insights import retention_recommendation, top_feature_importance


def score_customers(frame: pd.DataFrame, model_payload: dict) -> pd.DataFrame:
    pipeline = model_payload["pipeline"]
    scored = frame.copy()
    scored["churn_probability"] = pipeline.predict_proba(frame[pipeline.feature_names_in_])[:, 1]
    scored["predicted_churn"] = (scored["churn_probability"] >= 0.5).astype(int)
    scored["risk_tier"] = scored["churn_probability"].apply(
        lambda value: "high" if value >= 0.75 else "medium" if value >= 0.5 else "low"
    )
    scored["recommended_action"] = scored.apply(retention_recommendation, axis=1)
    scored["risk_score"] = scored["risk_tier"].map({"high": 3, "medium": 2, "low": 1})
    scored = scored.sort_values(["risk_score", "churn_probability"], ascending=[False, False])
    return scored.drop(columns=["risk_score"])


def build_report(scored: pd.DataFrame, model_payload: dict) -> str:
    counts = scored["risk_tier"].value_counts().reindex(["high", "medium", "low"], fill_value=0)
    top_features = top_feature_importance(model_payload, top_n=5)

    lines = [
        "# Telecom churn summary",
        "",
        "This summary is based on synthetic customer data only.",
        "",
        f"- Model accuracy: {model_payload['accuracy']:.3f}",
        f"- ROC AUC: {model_payload['roc_auc']:.3f}",
        f"- High risk customers: {int(counts['high'])}",
        f"- Medium risk customers: {int(counts['medium'])}",
        f"- Low risk customers: {int(counts['low'])}",
        "",
        "## Top retention cases",
        "",
    ]

    for _, row in scored.head(8).iterrows():
        lines.append(
            f"- {row['customer_id']} | {row['segment']} | {row['bandwidth_plan']} | risk={row['risk_tier']} | prob={row['churn_probability']:.2f} | {row['recommended_action']}"
        )

    lines.extend(
        [
            "",
            "## Feature importance",
            "",
        ]
    )

    for _, row in top_features.iterrows():
        lines.append(f"- {row['feature']}: {row['importance']:.4f}")

    lines.extend(
        [
            "",
            "## Business notes",
            "",
            "- Customers with repeated tickets and outage exposure should be routed first.",
            "- Payment delays and low service quality are the easiest levers for retention planning.",
            "- The scored CSV can feed a dashboard, call list, or retention workbook.",
        ]
    )

    return "\n".join(lines)


def write_report(path: str | Path, report_text: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(report_text, encoding="utf-8")


def export_dashboard_csv(path: str | Path, scored: pd.DataFrame) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    scored.to_csv(path, index=False)
