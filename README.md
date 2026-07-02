# Telecom customer intelligence

Customer churn modeling for a telecom-style service dataset.

The sample data is synthetic and generated locally so the repo stays runnable without private customer records.

## What this demonstrates

- synthetic customer records with service and billing features
- a churn classifier with scored output
- feature importance and retention notes
- dashboard-ready exports for customer triage
- tests, docs, and example outputs
- CI checks for package install, syntax, sample data validation, and unit tests

## Layout

- `data/` synthetic sample data only
- `src/` package code and CLI entry points
- `tests/` unit tests for parser and model behavior
- `reports/` example output and scored exports
- `docs/` notes on the approach and validation
- `diagrams/` architecture sketch
- `screenshots/` placeholder only

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e . -r requirements.txt
```

## Train the model

```bash
python -m telecom_customer_intelligence.cli train --data data/synthetic_customers.csv --model artifacts/churn_model.joblib
```

## Score customers

```bash
python -m telecom_customer_intelligence.cli report --data data/synthetic_customers.csv --model artifacts/churn_model.joblib --output reports/churn_summary.md --scores reports/customer_scores.csv
```

## Validation

```bash
pytest -q
python scripts/validate_sample_data.py
python -m compileall src tests scripts
```

CI runs package install, syntax compilation, synthetic data generation, sample data validation, and pytest on relevant pushes and pull requests.

## Cleanup

Remove `artifacts/` and generated `reports/` files if you want a clean tree after a local run.
