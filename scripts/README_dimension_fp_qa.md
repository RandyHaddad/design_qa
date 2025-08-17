# Dimension and Functional Performance QA Evaluation

This script evaluates Gemini 2.5 Pro on the DesignQA Dimension and Functional Performance tasks.

## Prerequisites

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your Gemini API key in one of these ways:
   
   **Option 1: Create a .env file in the project root:**
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
   
   **Option 2: Set as environment variable:**
   ```bash
   # On Linux/Mac
   export GEMINI_API_KEY="your_api_key_here"
   
   # On Windows
   set GEMINI_API_KEY=your_api_key_here
   ```

## Running the Evaluation

Run the script from the project root directory:

```bash
# Use regular context for dimension QA (default)
python scripts/gemini_dimension_fp_qa.py

# Use detailed context for dimension QA
python scripts/gemini_dimension_fp_qa.py --dimension_context_type detailed

# For testing without an API key
python scripts/gemini_dimension_fp_qa.py --mock_api
```

### Command Line Arguments

- `--dimension_context_type`: Choose between `context` (default) or `detailed` context for dimension QA
- `--mock_api`: Run with mock API responses for testing without a Gemini API key

## Output

The script will:

1. Process all Dimension QA questions
2. Process all Functional Performance QA questions
3. Run the evaluation on both sets of predictions
4. Save results to `eval/results/gemini_2.5_pro_YYYYMMDD_HHMMSS/`

The output directory will contain:
- `dimension_predictions.csv`: Predictions for the Dimension QA task
- `functional_performance_predictions.csv`: Predictions for the Functional Performance QA task
- `results.txt`: Evaluation metrics and scores

## Notes

- The script uses temperature=0 for deterministic outputs
- A small delay is added between API calls to avoid rate limits
- The evaluation follows the DesignQA benchmark format requirements
