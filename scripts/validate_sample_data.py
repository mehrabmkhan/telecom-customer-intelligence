from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = {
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
}


def main() -> int:
    data_path = Path("data") / "synthetic_customers.csv"
    frame = pd.read_csv(data_path)
    missing = EXPECTED_COLUMNS.difference(frame.columns)

    if missing:
        print(f"Missing columns: {sorted(missing)}")
        return 1

    print(f"Loaded {len(frame)} synthetic customer rows from {data_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
