from pathlib import Path
from random import Random

import pandas as pd


def churn_probability(row: dict) -> float:
    score = 0.0
    score += (100 - row["service_quality_score"]) / 100 * 2.2
    score += min(row["ticket_count_90d"] * 0.25, 1.5)
    score += min(row["outage_hours_90d"] * 0.12, 1.8)
    score += min(row["payment_late_count"] * 0.35, 1.2)
    score += 0.8 if row["bandwidth_plan"] in {"5Mbps", "10Mbps"} else 0.2 if row["bandwidth_plan"] == "25Mbps" else 0.0
    score += 0.4 if row["segment"] == "small-business" else 0.0
    return min(0.95, max(0.03, score / 5.5))


def build_rows(seed: int = 21, count: int = 700) -> pd.DataFrame:
    rng = Random(seed)
    plans = ["5Mbps", "10Mbps", "25Mbps", "50Mbps", "100Mbps"]
    segments = ["residential", "small-business", "enterprise"]
    payment_methods = ["card", "bank-transfer", "direct-debit"]

    rows: list[dict] = []
    for index in range(count):
        row = {
            "customer_id": f"C{index:05d}",
            "segment": rng.choices(segments, weights=[0.62, 0.22, 0.16])[0],
            "bandwidth_plan": rng.choices(plans, weights=[0.18, 0.2, 0.24, 0.22, 0.16])[0],
            "service_quality_score": round(min(100, max(25, rng.gauss(78, 12))), 1),
            "ticket_count_90d": max(0, int(rng.gauss(2.1, 2.0))),
            "outage_hours_90d": round(max(0, rng.gauss(1.8, 2.2)), 1),
            "payment_late_count": max(0, int(rng.gauss(0.8, 1.1))),
            "avg_usage_gb": round(max(0, rng.gauss(420, 180)), 1),
            "tenure_months": max(1, int(rng.gauss(26, 15))),
            "monthly_charges": round(max(25, rng.gauss(68, 22)), 2),
            "payment_method": rng.choice(payment_methods),
        }

        if row["service_quality_score"] < 60:
            row["ticket_count_90d"] += rng.randint(1, 4)
        if row["outage_hours_90d"] > 3:
            row["service_quality_score"] -= rng.uniform(4, 10)
        if row["bandwidth_plan"] in {"5Mbps", "10Mbps"}:
            row["avg_usage_gb"] += rng.uniform(40, 160)

        probability = churn_probability(row)
        churn = 1 if probability >= 0.45 else 0
        row["churn_probability"] = round(probability, 3)
        row["churn_label"] = churn
        rows.append(row)

    return pd.DataFrame(rows)


def main() -> int:
    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    frame = build_rows()
    frame.to_csv(data_dir / "synthetic_customers.csv", index=False)
    print(f"Wrote {len(frame)} rows to {data_dir / 'synthetic_customers.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
