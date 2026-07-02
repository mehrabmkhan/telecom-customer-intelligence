from pathlib import Path

from telecom_customer_intelligence.data import EXPECTED_COLUMNS, load_customers


def test_load_customers_has_expected_columns(tmp_path: Path):
    data_path = tmp_path / "customers.csv"
    data_path.write_text(
        ",".join(EXPECTED_COLUMNS) + "\n" + ",".join(["1"] * len(EXPECTED_COLUMNS)),
        encoding="utf-8",
    )

    frame = load_customers(data_path)
    assert list(frame.columns) == EXPECTED_COLUMNS
