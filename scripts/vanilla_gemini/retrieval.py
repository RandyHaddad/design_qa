import os
import sys
import csv
import time
import logging
import argparse
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Tuple

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common_prompts import prompt_preamble
from text_providers import get_text_provider, TextResponse


def load_rules(rules_file_path: str) -> str:
    """
    Load rules from the pdfplumber text file.
    
    Args:
        rules_file_path: Path to the rules text file
        
    Returns:
        The full rules text as a string
    """
    with open(rules_file_path, 'r', encoding='utf-8') as f:
        return f.read()


def run_retrieval_subset(
    provider,
    in_csv_path: Path,
    rules_text: str,
    out_csv_path: Path,
    metrics_log_csv_path: Optional[Path] = None,
    metrics_summary_json_path: Optional[Path] = None,
    structured_output: bool = False,
    resume: bool = False,
    checkpoint_interval: int = 1,  # Save after each prediction by default
    max_empty_retries: int = 5,
    empty_retry_sleep: float = 2.0,
    strict_errors: bool = True,
    dev_mode: bool = False,
    dev_limit: int = 5,
    sleep_seconds: float = 5.0,
) -> Tuple[float, List[float]]:
    """
    Run the retrieval evaluation subset.
    
    Args:
        provider: The model provider (Gemini, Groq, etc.)
        in_csv_path: Path to the input CSV with questions and ground truth
        rules_text: The full rules text to use as context
        out_csv_path: Path to save the predictions CSV
        metrics_log_csv_path: Path to save detailed metrics CSV
        metrics_summary_json_path: Path to save metrics summary JSON
        structured_output: Whether to request structured JSON output
        resume: Whether to resume from existing output file
        checkpoint_interval: How often to save checkpoints
        max_empty_retries: Maximum number of retries for empty responses
        empty_retry_sleep: Sleep time between empty response retries
        strict_errors: Whether to raise exceptions on API errors
        dev_mode: Whether to run in development mode (limited samples)
        dev_limit: Number of samples to process in dev mode
        sleep_seconds: Sleep time between API calls
        
    Returns:
        Tuple of (macro_f1_score, list_of_f1_scores)
    """
    # Import evaluation function here to avoid circular imports
    sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "eval"))
    from metrics.metrics import eval_retrieval_qa
    
    # Read input CSV
    with open(in_csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    # Limit rows in dev mode
    if dev_mode:
        rows = rows[:dev_limit]
        logging.info(f"Dev mode: limited to {len(rows)} samples")
    
    # Check if we should resume from existing file
    existing_predictions = {}
    if resume and out_csv_path.exists():
        try:
            with open(out_csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Use question as key to match with input
                    existing_predictions[row['question']] = row['model_prediction']
            logging.info(f"Resuming from {out_csv_path}, found {len(existing_predictions)} existing predictions")
        except Exception as e:
            logging.warning(f"Failed to read existing predictions for resume: {e}")
    
    # Prepare output rows
    output_rows = []
    processed_count = 0
    
    # Process each question
    for i, row in enumerate(rows):
        question = row['question']
        ground_truth = row['ground_truth']
        
        # Skip if already processed and resuming
        if resume and question in existing_predictions:
            output_rows.append({
                'question': question,
                'ground_truth': ground_truth,
                'model_prediction': existing_predictions[question]
            })
            logging.info(f"Skipped {i+1}/{len(rows)}: already processed")
            continue
        
        # Construct full prompt with rules context
        full_prompt = f"{question}\n\nHere is the full FSAE rules document for reference:\n\n{rules_text}"
        
        # Call the model
        prediction = ""
        retry_count = 0
        while retry_count <= max_empty_retries:
            try:
                # Text-only request for retrieval task
                response = provider.generate(full_prompt)
                prediction = response.text.strip()
                
                # Check if we got a non-empty response
                if prediction:
                    break
                
                # Handle empty response
                retry_count += 1
                logging.warning(f"Empty response received, retry {retry_count}/{max_empty_retries}")
                time.sleep(empty_retry_sleep)
            except Exception as e:
                if strict_errors:
                    raise
                logging.error(f"Error calling model: {e}")
                prediction = ""
                break
        
        # Add to output rows
        output_rows.append({
            'question': question,
            'ground_truth': ground_truth,
            'model_prediction': prediction
        })
        
        processed_count += 1
        logging.info(f"Processed {i+1}/{len(rows)}: {question[:50]}...")
        
        # Save checkpoint if needed
        if checkpoint_interval > 0 and processed_count % checkpoint_interval == 0:
            save_predictions(output_rows, out_csv_path)
            logging.info(f"Checkpoint saved after {processed_count} processed items")
        
        # Sleep to respect rate limits
        if i < len(rows) - 1:
            time.sleep(sleep_seconds)
    
    # Save final results
    save_predictions(output_rows, out_csv_path)
    logging.info(f"All {len(output_rows)} predictions saved to {out_csv_path}")
    
    # Evaluate results
    try:
        macro_f1, f1_scores = eval_retrieval_qa(out_csv_path)
        logging.info(f"Evaluation complete: macro F1 = {macro_f1:.4f}")
        
        # Save metrics if paths provided
        if metrics_log_csv_path:
            save_metrics_log(output_rows, f1_scores, metrics_log_csv_path)
            logging.info(f"Metrics log saved to {metrics_log_csv_path}")
        
        if metrics_summary_json_path:
            save_metrics_summary(macro_f1, metrics_summary_json_path)
            logging.info(f"Metrics summary saved to {metrics_summary_json_path}")
        
        return macro_f1, f1_scores
    except Exception as e:
        logging.error(f"Evaluation failed: {e}")
        if strict_errors:
            raise
        return 0.0, []


def save_predictions(rows: List[Dict], out_path: Path) -> None:
    """Save predictions to CSV file."""
    with open(out_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['question', 'ground_truth', 'model_prediction'])
        writer.writeheader()
        writer.writerows(rows)


def save_metrics_log(rows: List[Dict], f1_scores: List[float], out_path: Path) -> None:
    """Save detailed metrics log to CSV file."""
    with open(out_path, 'w', encoding='utf-8', newline='') as f:
        fieldnames = ['question', 'ground_truth', 'model_prediction', 'f1_score']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row, f1 in zip(rows, f1_scores):
            writer.writerow({
                'question': row['question'],
                'ground_truth': row['ground_truth'],
                'model_prediction': row['model_prediction'],
                'f1_score': f1
            })


def save_metrics_summary(macro_f1: float, out_path: Path) -> None:
    """Save metrics summary to JSON file."""
    import json
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump({
            'macro_f1': macro_f1,
            'timestamp': datetime.now().isoformat()
        }, f, indent=2)


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Rule Retrieval Evaluation with Gemini")
    
    parser.add_argument("--model", type=str, default="gemini-2.5-flash",
                        help="Model ID (Gemini or Groq model)")
    parser.add_argument("--provider", type=str, default="gemini", choices=["gemini", "groq"],
                        help="Which provider to use for API calls")
    parser.add_argument("--rules_file", type=str, default="scripts/graphrag/fsae_graphrag/input/rules_pdfplumber1.txt",
                        help="Path to the rules text file")
    parser.add_argument("--dev", action="store_true", help="Process only a small subset for quick testing")
    parser.add_argument("--limit", type=int, default=5, help="Row limit when --dev is set")
    parser.add_argument("--sleep", type=float, default=5.0, help="Seconds to sleep between API calls (rate limit)")
    parser.add_argument("--results_dir", type=str, default=None, help="Optional explicit results directory path")
    parser.add_argument("--structured_output", action="store_true",
                        help="Enable JSON structured output with explanation+answer (per Gemini JSON mode)")
    parser.add_argument("--resume", action="store_true", help="Resume from existing outputs and skip completed rows")
    parser.add_argument("--checkpoint_interval", type=int, default=1,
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


def build_results_dir(model_tag: str) -> Path:
    """Create a timestamped results directory."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_dir = Path("eval") / "results" / f"{model_tag}_{timestamp}"
    results_dir.mkdir(parents=True, exist_ok=True)
    return results_dir


def find_latest_results_dir(model_tag: str) -> Optional[Path]:
    """Find the most recent results directory for the given model tag."""
    base = Path("eval") / "results"
    if not base.exists():
        return None
    candidates = [p for p in base.iterdir() if p.is_dir() and p.name.startswith(f"{model_tag}_")]
    if not candidates:
        return None
    # Pick most recently modified
    candidates.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0]


def main() -> None:
    """Main entry point."""
    # Load .env if present
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except Exception:
        pass
    
    # Check for API key
    if "GOOGLE_API_KEY" not in os.environ or not os.environ.get("GOOGLE_API_KEY"):
        print("Missing GOOGLE_API_KEY environment variable (also not found in .env).", file=sys.stderr)
        sys.exit(1)
    
    args = parse_args()
    
    # Logging setup
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    
    # Setup results directory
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
    provider = get_text_provider(args.provider, args.model)
    
    # Load rules text
    rules_text = load_rules(args.rules_file)
    logging.info(f"Loaded rules from {args.rules_file}, {len(rules_text)} characters")
    
    # Retrieval subset
    retrieval_in_csv = Path("dataset") / "rule_extraction" / "rule_retrieval_qa.csv"
    retrieval_out_csv = results_dir / "retrieval_predictions.csv"
    retrieval_metrics_csv = results_dir / "retrieval_metrics.csv"
    retrieval_summary_json = results_dir / "retrieval_metrics_summary.json"
    
    macro_f1, f1_scores = run_retrieval_subset(
        provider,
        in_csv_path=retrieval_in_csv,
        rules_text=rules_text,
        out_csv_path=retrieval_out_csv,
        metrics_log_csv_path=retrieval_metrics_csv,
        metrics_summary_json_path=retrieval_summary_json,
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
    
    logging.info(f"Retrieval evaluation complete: macro F1 = {macro_f1:.4f}")
    print(f"Retrieval predictions saved to: {retrieval_out_csv}")
    print(f"Retrieval metrics saved to: {retrieval_metrics_csv}")
    print(f"Retrieval summary saved to: {retrieval_summary_json}")
    print(f"Results dir: {results_dir}")


if __name__ == "__main__":
    main()
