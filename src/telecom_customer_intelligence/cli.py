from argparse import ArgumentParser
from pathlib import Path

from .data import load_customers
from .model import load_model, save_model, train_churn_model
from .report import build_report, export_dashboard_csv, score_customers, write_report


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(prog="telecom-churn")
    subparsers = parser.add_subparsers(dest="command", required=True)

    train_parser = subparsers.add_parser("train", help="Train the churn model")
    train_parser.add_argument("--data", required=True)
    train_parser.add_argument("--model", required=True)

    report_parser = subparsers.add_parser("report", help="Create churn report and dashboard exports")
    report_parser.add_argument("--data", required=True)
    report_parser.add_argument("--model", required=True)
    report_parser.add_argument("--output", required=True)
    report_parser.add_argument("--scores", required=True)

    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.command == "train":
        frame = load_customers(args.data)
        result = train_churn_model(frame)
        save_model(args.model, result)
        print(f"Accuracy: {result.accuracy:.3f}")
        print(f"ROC AUC: {result.roc_auc:.3f}")
        print(f"Saved model to {args.model}")
        return

    if args.command == "report":
        frame = load_customers(args.data)
        model_payload = load_model(args.model)
        scored = score_customers(frame, model_payload)
        report_text = build_report(scored, model_payload)
        write_report(args.output, report_text)
        export_dashboard_csv(args.scores, scored)
        print(f"Wrote report to {Path(args.output)}")
        print(f"Wrote scores to {Path(args.scores)}")


if __name__ == "__main__":
    main()
