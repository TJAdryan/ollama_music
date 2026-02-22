# Reaper AI

Python scripts for integrating REAPER context with a local Ollama model.

## Requirements

- Windows
- Python 3.10+
- REAPER (for scripts using `reaper_python`)
- Ollama running locally at `http://localhost:11434`

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Verify Ollama is running and the model is available:

```powershell
ollama pull llama3.2
ollama run llama3.2
```

## Scripts

- `test_ollama.py`: basic connectivity test from REAPER to Ollama.
- `Reaper_AI_Context.py`: reads selected REAPER track and asks Ollama for a concise mixing tip.

## Notes

- `reaper_python` is provided by REAPER and is not installed from `pip`.
- If REAPER does not detect new Python packages immediately, restart REAPER.