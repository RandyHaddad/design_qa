import argparse
import os
import sys
from datetime import datetime
from pathlib import Path
import logging

from presence import run_presence_subset
from definition import run_definition_subset
from providers import get_provider


def build_results_dir(model_tag: str) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_dir = Path("eval") / "results" / f"{model_tag}_{timestamp}"
    results_dir.mkdir(parents=True, exist_ok=True)
    return results_dir


def find_latest_results_dir(model_tag: str) -> Path | None:
    base = Path("eval") / "results"
    if not base.exists():
        return None
    candidates = [p for p in base.iterdir() if p.is_dir() and p.name.startswith(f"{model_tag}_")]
    if not candidates:
        return None
    # Pick most recently modified
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Vanilla Gemini evaluation harness (Presence first)")

    parser.add_argument("--model", type=str, default="gemini-2.5-pro",
                        help="Model ID (Gemini or Groq vision model)")
    parser.add_argument("--provider", type=str, default="gemini", choices=["gemini", "groq"],
                        help="Which provider to use for vision calls")
    parser.add_argument("--dev", action="store_true", help="Process only a small subset for quick testing")
    parser.add_argument("--limit", type=int, default=5, help="Row limit when --dev is set")
    parser.add_argument("--sleep", type=float, default=2.0, help="Seconds to sleep between API calls (rate limit)")
    parser.add_argument("--results_dir", type=str, default=None, help="Optional explicit results directory path")
    parser.add_argument("--presence_only", action="store_true", help="Run only the Presence subset")
    parser.add_argument("--presence_and_definition", action="store_true", help="Run Presence and Definition only")
    parser.add_argument("--structured_output", action="store_true",
                        help="Enable JSON structured output with explanation+answer (per Gemini JSON mode)")
    parser.add_argument("--resume", action="store_true", help="Resume from existing outputs and skip completed rows")
    parser.add_argument("--checkpoint_interval", type=int, default=5,
                        help="Write checkpoints every N items (predictions + metrics)")
    parser.add_argument("--max_empty_retries", type=int, default=5,
                        help="Retry up to N times if the model returns an empty response")
    parser.add_argument("--empty_retry_sleep", type=float, default=2.0,
                        help="Seconds to sleep between empty-response retries")
    parser.add_argument("--strict_errors", action="store_true", default=True,
                        help="If set, raise immediately on API/errors or persistent empty responses")
    parser.add_argument("--no_strict_errors", dest="strict_errors", action="store_false",
                        help="Disable strict error mode; continue after logging errors")

    return parser.parse_args()


def main() -> None:
    # Load .env if present
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except Exception:
        pass

    if "GOOGLE_API_KEY" not in os.environ or not os.environ.get("GOOGLE_API_KEY"):
        print("Missing GOOGLE_API_KEY environment variable (also not found in .env).", file=sys.stderr)
        sys.exit(1)

    args = parse_args()

    # Logging setup
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    model_tag = (args.provider + "_" + args.model).replace("-", "_").replace("/", "_")
    if args.results_dir:
        results_dir = Path(args.results_dir)
        results_dir.mkdir(parents=True, exist_ok=True)
        logging.info(f"Using explicit results dir: {results_dir}")
    elif args.resume:
        latest = find_latest_results_dir(model_tag)
        if latest is not None:
            results_dir = latest
            logging.info(f"Resuming in latest results dir: {results_dir}")
        else:
            results_dir = build_results_dir(model_tag)
            logging.info(f"No existing results found; created new results dir: {results_dir}")
    else:
        results_dir = build_results_dir(model_tag)
        logging.info(f"Created new results dir: {results_dir}")

    # Initialize provider
    provider = get_provider(args.provider, args.model)
    
    # Presence subset (visual only; no rulebook)
    presence_in_csv = Path("dataset") / "rule_comprehension" / "rule_presence_qa.csv"
    presence_images_dir = Path("dataset") / "rule_comprehension" / "rule_presence_qa"
    presence_out_csv = results_dir / "presence_predictions.csv"
    presence_metrics_csv = results_dir / "presence_metrics.csv"
    presence_summary_json = results_dir / "presence_metrics_summary.json"

    run_presence_subset(
        provider,
        in_csv_path=presence_in_csv,
        images_dir=presence_images_dir,
        out_csv_path=presence_out_csv,
        metrics_log_csv_path=presence_metrics_csv,
        metrics_summary_json_path=presence_summary_json,
        structured_output=args.structured_output,
        resume=args.resume,
        checkpoint_interval=args.checkpoint_interval,
        max_empty_retries=args.max_empty_retries,
        empty_retry_sleep=args.empty_retry_sleep,
        strict_errors=args.strict_errors,
        dev_mode=args.dev,
        dev_limit=args.limit,
        sleep_seconds=args.sleep,
    )
    logging.info(f"Presence CSV: {presence_out_csv}")
    logging.info(f"Presence metrics CSV: {presence_metrics_csv}")
    logging.info(f"Presence summary JSON: {presence_summary_json}")

    print(f"Presence predictions saved to: {presence_out_csv}")
    print(f"Presence metrics saved to: {presence_metrics_csv}")
    print(f"Presence summary saved to: {presence_summary_json}")
    print(f"Results dir: {results_dir}")

    if args.presence_only:
        return

    # Definition subset (visual only; no rulebook)
    definition_in_csv = Path("dataset") / "rule_comprehension" / "rule_definition_qa.csv"
    definition_images_dir = Path("dataset") / "rule_comprehension" / "rule_definition_qa"
    definition_out_csv = results_dir / "definition_predictions.csv"
    definition_metrics_csv = results_dir / "definition_metrics.csv"
    definition_summary_json = results_dir / "definition_metrics_summary.json"

    run_definition_subset(
        provider,
        in_csv_path=definition_in_csv,
        images_dir=definition_images_dir,
        out_csv_path=definition_out_csv,
        metrics_log_csv_path=definition_metrics_csv,
        metrics_summary_json_path=definition_summary_json,
        structured_output=args.structured_output,
        resume=args.resume,
        checkpoint_interval=args.checkpoint_interval,
        max_empty_retries=args.max_empty_retries,
        empty_retry_sleep=args.empty_retry_sleep,
        strict_errors=args.strict_errors,
        dev_mode=args.dev,
        dev_limit=args.limit,
        sleep_seconds=args.sleep,
    )
    logging.info(f"Definition CSV: {definition_out_csv}")
    logging.info(f"Definition metrics CSV: {definition_metrics_csv}")
    logging.info(f"Definition summary JSON: {definition_summary_json}")

    print(f"Definition predictions saved to: {definition_out_csv}")
    print(f"Definition metrics saved to: {definition_metrics_csv}")
    print(f"Definition summary saved to: {definition_summary_json}")

    if args.presence_and_definition:
        return

    # TODO: Implement Dimensions, Functional Performance, Retrieval, Compilation following baseline_methodology.md
    print("Next steps: implement additional subsets (Dimensions, Functional Performance, Retrieval, Compilation)")


if __name__ == "__main__":
    main()


