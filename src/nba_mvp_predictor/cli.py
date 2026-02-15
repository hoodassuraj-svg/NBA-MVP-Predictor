from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="NBA MVP predictor")
    subparsers = parser.add_subparsers(dest="command", required=True)

    predict = subparsers.add_parser("predict", help="Generate MVP prediction CSV")
    predict.add_argument("--season", type=int, required=True, help="NBA season year (e.g., 2024)")
    predict.add_argument("--output", type=str, default="output/mvp_predictions.csv", help="Output CSV path")

    dashboard = subparsers.add_parser("dashboard", help="Generate an HTML odds dashboard from a CSV")
    dashboard.add_argument("--predictions", type=str, default="output/mvp_predictions.csv", help="Input prediction CSV")
    dashboard.add_argument("--output", type=str, default="output/dashboard.html", help="Output HTML file")
    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.command == "predict":
        from .pipeline import run_pipeline

        output = run_pipeline(season=args.season, output_path=args.output)
        print(f"Saved predictions to {output}")
    elif args.command == "dashboard":
        from .dashboard import build_dashboard_html

        output = build_dashboard_html(predictions_csv=args.predictions, output_html=args.output)
        print(f"Saved dashboard to {output}")


if __name__ == "__main__":
    main()
