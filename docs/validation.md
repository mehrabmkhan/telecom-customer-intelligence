# Validation

Run these commands from the repo root:

```bash
python -m pip install -e . -r requirements.txt
python scripts/generate_synthetic_data.py
python scripts/validate_sample_data.py
pytest -q
python -m telecom_customer_intelligence.cli train --data data/synthetic_customers.csv --model artifacts/churn_model.joblib
python -m telecom_customer_intelligence.cli report --data data/synthetic_customers.csv --model artifacts/churn_model.joblib --output reports/churn_summary.md --scores reports/customer_scores.csv
```

The report should show churn probabilities, risk tiers, and a short retention note.

CI runs package install, syntax compilation, sample data generation, sample data validation, and pytest for relevant pushes and pull requests. The workflow can also be started manually from GitHub Actions.
