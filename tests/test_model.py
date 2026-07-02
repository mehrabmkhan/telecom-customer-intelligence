from scripts.generate_synthetic_data import build_rows
from telecom_customer_intelligence.model import train_churn_model


def test_training_runs_on_synthetic_customer_data():
    frame = build_rows(count=300)
    result = train_churn_model(frame)

    assert result.accuracy > 0.7
    assert result.roc_auc > 0.7
