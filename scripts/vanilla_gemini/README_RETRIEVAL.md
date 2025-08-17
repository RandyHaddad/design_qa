# Rule Retrieval Evaluation

This module provides a simple approach to evaluate rule retrieval performance using Gemini 2.5 Flash (or other models).

## Overview

The retrieval evaluation script:

1. Loads the entire FSAE rules document from a text file
2. Processes each question from the retrieval dataset
3. Sends the question along with the full rules text as context to the model
4. Evaluates the model's response against the ground truth using macro F1 score
5. Saves predictions and metrics to a timestamped directory

## Usage

### Basic Usage

```bash
python scripts/vanilla_gemini/run_retrieval_evaluation.py
```

This will run the evaluation with default settings using Gemini 2.5 Flash.

### Command Line Options

```bash
python scripts/vanilla_gemini/run_retrieval_evaluation.py --model gemini-2.5-flash --provider gemini --dev
```

Key arguments:
- `--model`: Model ID (default: "gemini-2.5-flash")
- `--provider`: Provider to use ("gemini" or "groq")
- `--rules_file`: Path to the rules text file
- `--dev`: Run on a small subset for testing
- `--limit`: Number of samples to process in dev mode (default: 5)
- `--sleep`: Seconds to sleep between API calls (default: 2.0)

### Advanced Options

The underlying `retrieval.py` script supports additional options:

```bash
python scripts/vanilla_gemini/retrieval.py --resume --checkpoint_interval 10
```

Additional arguments:
- `--results_dir`: Specify explicit results directory path
- `--structured_output`: Enable JSON structured output
- `--resume`: Resume from existing outputs and skip completed rows
- `--checkpoint_interval`: Write checkpoints every N items
- `--max_empty_retries`: Retry limit for empty responses
- `--empty_retry_sleep`: Sleep time between retries
- `--strict_errors`: Raise immediately on API errors
- `--no_strict_errors`: Continue after logging errors

## Requirements

- Google API key set as `GOOGLE_API_KEY` environment variable
- Python dependencies (install via pip):
  - google-generativeai
  - pandas
  - nltk
  - rouge
  - sentence-transformers (for metrics)
  - python-dotenv (optional, for loading .env file)

## Output

Results are saved to `eval/results/{model_tag}_{timestamp}/` with these files:
- `retrieval_predictions.csv`: Questions, ground truth, and model predictions
- `retrieval_metrics.csv`: Detailed per-question metrics
- `retrieval_metrics_summary.json`: Overall macro F1 score

## Implementation Details

This is a simple baseline approach that:
1. Provides the entire rules document as context
2. Does not use any sophisticated retrieval techniques
3. Relies on the model's ability to find relevant information in a large context

For more advanced retrieval approaches, consider using:
- Chunking and embedding-based retrieval
- GraphRAG or other structured retrieval methods
- Hybrid search approaches
