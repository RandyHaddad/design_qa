# Vanilla Vision Harness

Vanilla, baseline-aligned vision runner (Gemini or Groq). Starts with Presence subset.

Run (PowerShell):

```powershell
python -m venv .venv
\.venv\Scripts\Activate.ps1
pip install --no-user -r requirements.txt

# API keys
$env:GOOGLE_API_KEY="<your_key>"  # for Gemini
$env:GROQ_API_KEY="<your_key>"    # for Groq

# Gemini
python scripts/vanilla_gemini/run_gemini_evaluation.py --provider gemini --model gemini-2.5-pro --dev --presence_only

# Groq (Llama 4 Scout)
python scripts/vanilla_gemini/run_gemini_evaluation.py --provider groq --model meta-llama/llama-4-scout-17b-16e-instruct --dev --presence_only

# Groq (Llama 4 Maverick)
python scripts/vanilla_gemini/run_gemini_evaluation.py --provider groq --model meta-llama/llama-4-maverick-17b-128e-instruct --dev --presence_only
```

Outputs are written under `eval/results/<provider>_<model>_<timestamp>/`.

