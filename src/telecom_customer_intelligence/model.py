from dataclasses import dataclass
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


FEATURE_COLUMNS = [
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
]

CATEGORICAL_COLUMNS = ["segment", "bandwidth_plan", "payment_method"]
NUMERIC_COLUMNS = [
    "service_quality_score",
    "ticket_count_90d",
    "outage_hours_90d",
    "payment_late_count",
    "avg_usage_gb",
    "tenure_months",
    "monthly_charges",
]


@dataclass
class TrainingResult:
    pipeline: Pipeline
    accuracy: float
    roc_auc: float
    report_text: str


def train_churn_model(frame: pd.DataFrame, random_state: int = 42) -> TrainingResult:
    features = frame[FEATURE_COLUMNS]
    target = frame["churn_label"]

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.25,
        random_state=random_state,
        stratify=target,
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_COLUMNS),
            ("numeric", StandardScaler(), NUMERIC_COLUMNS),
        ]
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", LogisticRegression(max_iter=2000, random_state=random_state, class_weight="balanced")),
        ]
    )

    pipeline.fit(x_train, y_train)
    predictions = pipeline.predict(x_test)
    probabilities = pipeline.predict_proba(x_test)[:, 1]

    accuracy = accuracy_score(y_test, predictions)
    roc_auc = roc_auc_score(y_test, probabilities)
    report_text = classification_report(y_test, predictions, zero_division=0)

    return TrainingResult(pipeline=pipeline, accuracy=accuracy, roc_auc=roc_auc, report_text=report_text)


def save_model(path: str | Path, result: TrainingResult) -> None:
    payload = {
        "pipeline": result.pipeline,
        "accuracy": result.accuracy,
        "roc_auc": result.roc_auc,
        "report_text": result.report_text,
        "feature_columns": FEATURE_COLUMNS,
    }
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(payload, path)


def load_model(path: str | Path) -> dict:
    return joblib.load(path)
