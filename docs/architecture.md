# Architecture

The workflow is straightforward.

1. Generate synthetic customer records with churn-relevant signals.
2. Train a classifier that predicts churn risk.
3. Export scored customers for dashboard use.
4. Summarize feature importance and retention actions.

The synthetic labels are rule-based so the dataset stays explainable. That makes the repo useful for data science interviews and customer analytics discussions without pretending to contain production customer data.

## Design boundaries

This is a synthetic telecom analytics lab, not a production churn system. It does not contain private customer records, live billing data, or real subscriber outcomes. The goal is to show an explainable churn workflow from clean data through scoring and retention-oriented reporting.
