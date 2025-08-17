import argparse
import os
import sys
from pathlib import Path
import logging

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from retrieval import main as run_retrieval


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Retrieval Evaluation with Gemini")
    
    parser.add_argument("--model", type=str, default="gemini-2.5-flash",
                        help="Model ID (Gemini or Groq model)")
    parser.add_argument("--provider", type=str, default="gemini", choices=["gemini", "groq"],
                        help="Which provider to use for API calls")
    parser.add_argument("--rules_file", type=str, 
                        default="scripts/graphrag/fsae_graphrag/input/rules_pdfplumber1.txt",
                        help="Path to the rules text file")
    parser.add_argument("--dev", action="store_true", 
                        help="Process only a small subset for quick testing")
    parser.add_argument("--limit", type=int, default=5, 
                        help="Row limit when --dev is set")
    parser.add_argument("--sleep", type=float, default=5.0, 
                        help="Seconds to sleep between API calls (rate limit)")
    
    return parser.parse_args()


if __name__ == "__main__":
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
    
    # Logging setup
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )
    
    # Run retrieval evaluation
    run_retrieval()
