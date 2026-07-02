from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = [
    "customer_id",
    "segment",
    "bandwidth_plan",
    "service_quality_score",
    "ticket_count_90d",
    "outage_hours_90d",
    "payment_late_count",
    "avg_usage_gb",
    "tenure_months",
    "monthly_charges",
    "payment_method",
    "churn_probability",
    "churn_label",
]


def load_customers(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    missing = [column for column in EXPECTED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing customer columns: {', '.join(missing)}")
    return frame[EXPECTED_COLUMNS].copy()
