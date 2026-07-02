from scripts.generate_synthetic_data import build_rows
from telecom_customer_intelligence.model import train_churn_model
from telecom_customer_intelligence.report import build_report, score_customers


def test_report_mentions_synthetic_data_and_business_notes():
    frame = build_rows(count=300)
    result = train_churn_model(frame)
    model_payload = {"pipeline": result.pipeline, "accuracy": result.accuracy, "roc_auc": result.roc_auc}
    scored = score_customers(frame, model_payload)
    report = build_report(scored, model_payload)

    assert "synthetic customer data" in report
    assert "Business notes" in report
