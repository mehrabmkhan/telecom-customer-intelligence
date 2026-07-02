import pandas as pd


def top_feature_importance(model_payload: dict, top_n: int = 10) -> pd.DataFrame:
    pipeline = model_payload["pipeline"]
    feature_names = pipeline.named_steps["preprocessor"].get_feature_names_out()
    model = pipeline.named_steps["model"]
    if hasattr(model, "feature_importances_"):
        importances = model.feature_importances_
    else:
        importances = abs(model.coef_[0])

    frame = pd.DataFrame({"feature": feature_names, "importance": importances})
    return frame.sort_values("importance", ascending=False).head(top_n).reset_index(drop=True)


def retention_recommendation(row: pd.Series) -> str:
    if row["churn_probability"] >= 0.75:
        return "Priority retention call and service review"
    if row["churn_probability"] >= 0.5:
        return "Proactive outreach and billing check"
    return "Monitor and keep in regular lifecycle cadence"
