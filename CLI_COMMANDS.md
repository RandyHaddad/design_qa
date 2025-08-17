# CLI Commands for DesignQA Evaluation

## Setup

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install --no-user -r requirements.txt
```

## Environment Variables

Create a `.env` file or set environment variables:

```powershell
# For Gemini models
$env:GOOGLE_API_KEY='your_gemini_api_key'

# For Groq models
$env:GROQ_API_KEY='your_groq_api_key'
```

## Running Evaluations

### Gemini Models

#### Development Mode (5 samples)
```powershell
# Gemini 2.5 Flash - Quick testing
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider gemini --model gemini-2.5-flash --dev --presence_and_definition --structured_output --checkpoint_interval 3 --sleep 1.5

# Gemini 2.5 Pro - Higher quality
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider gemini --model gemini-2.5-pro --dev --presence_and_definition --structured_output --checkpoint_interval 3 --sleep 2

# Gemini 2.5 Flash Lite - Fastest
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider gemini --model gemini-2.5-flash-lite --dev --presence_and_definition --structured_output --checkpoint_interval 3 --sleep 1
```

#### Full Dataset Run
```powershell
# Full run with resume capability
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider gemini --model gemini-2.5-flash --presence_and_definition --structured_output --resume --checkpoint_interval 10 --sleep 1.5 --max_empty_retries 5 --empty_retry_sleep 2

# Strict error mode (stops on errors)
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider gemini --model gemini-2.5-pro --presence_and_definition --structured_output --resume --checkpoint_interval 10 --sleep 2 --strict_errors
```

### Groq Models (Llama 4 Vision)

#### Development Mode
```powershell
# Llama 4 Scout (without JSON mode - more stable)
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider groq --model meta-llama/llama-4-scout-17b-16e-instruct --dev --presence_and_definition --checkpoint_interval 3 --sleep 1.5

# Llama 4 Maverick (with JSON mode attempt)
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider groq --model meta-llama/llama-4-maverick-17b-128e-instruct --dev --presence_and_definition --structured_output --checkpoint_interval 3 --sleep 1.5
```

#### Full Dataset Run
```powershell
# Full run without structured output (recommended for Groq)
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider groq --model meta-llama/llama-4-scout-17b-16e-instruct --presence_and_definition --resume --checkpoint_interval 10 --sleep 1.5
```

## CLI Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--provider` | LLM provider: `gemini` or `groq` | `gemini` |
| `--model` | Model name (e.g., `gemini-2.5-flash`, `meta-llama/llama-4-scout-17b-16e-instruct`) | `gemini-2.5-flash` |
| `--dev` | Development mode (only 5 samples) | `False` |
| `--limit` | Number of samples in dev mode | `5` |
| `--presence_only` | Run only Presence subset | `False` |
| `--presence_and_definition` | Run Presence and Definition subsets | `False` |
| `--structured_output` | Use JSON mode for structured output | `False` |
| `--resume` | Resume from latest incomplete run | `False` |
| `--checkpoint_interval` | Save progress every N samples | `None` |
| `--sleep` | Sleep seconds between API calls | `2.0` |
| `--max_empty_retries` | Max retries for empty responses | `5` |
| `--empty_retry_sleep` | Sleep between empty response retries | `2.0` |
| `--strict_errors` | Stop on errors (vs continue) | `False` |
| `--results_dir` | Custom results directory | Auto-generated |

## Resume a Run

```powershell
# Resume the latest run for a model
.\.venv\Scripts\python scripts/vanilla_gemini/run_gemini_evaluation.py --provider gemini --model gemini-2.5-flash --presence_and_definition --resume --structured_output --checkpoint_interval 10
```

## Output Locations

Results are saved in timestamped directories:
- `eval/results/<provider>_<model>_<YYYYMMDD_HHMMSS>/`
  - `presence_predictions.csv` - Model predictions for Presence QA
  - `presence_metrics.csv` - Detailed metrics per question
  - `presence_metrics_summary.json` - Aggregate statistics
  - `definition_predictions.csv` - Model predictions for Definition QA
  - `definition_metrics.csv` - Detailed metrics per question
  - `definition_metrics_summary.json` - Aggregate statistics

## Evaluate Results

```powershell
# Evaluate Presence predictions
.\.venv\Scripts\python -c "from eval.metrics.metrics import eval_presence_qa; p=r'eval\results\gemini_2.5_flash_20250813_021751\presence_predictions.csv'; m,d,multi,single,all_ = eval_presence_qa(p); print('macro', m); print('presence', d); print('mentioned', multi); print('not_mentioned', single); print('count', len(all_))"

# Evaluate Definition predictions
.\.venv\Scripts\python -c "from eval.metrics.metrics import eval_definition_qa; p=r'eval\results\gemini_2.5_flash_20250813_021751\definition_predictions.csv'; m,d,multi,single,all_ = eval_definition_qa(p); print('macro', m); print('definition', d); print('mentioned', multi); print('not_mentioned', single); print('count', len(all_))"
```

## Tips

1. **Rate Limits**: Adjust `--sleep` based on your API tier
   - Free tier: Use `--sleep 2` or higher
   - Paid tier: Can use `--sleep 0.5` or lower

2. **Checkpointing**: Use `--checkpoint_interval` to save progress
   - Dev mode: `--checkpoint_interval 3`
   - Full runs: `--checkpoint_interval 10` or `20`

3. **Structured Output**: 
   - Works well with Gemini models
   - May have issues with Groq models (disable if seeing JSON errors)

4. **Resume**: Always use `--resume` for long runs to avoid losing progress

5. **Error Handling**:
   - Default: Continues on errors, logs them
   - `--strict_errors`: Stops immediately on errors
