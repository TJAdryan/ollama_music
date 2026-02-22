import sys
import os

# We force REAPER to look here BEFORE the system site-packages
venv_path = r"C:\Users\dryanadmin\Projects\Reaper_AI\venv\Lib\site-packages"

if venv_path not in sys.path:
    sys.path.insert(0, venv_path)

try:
    from reaper_python import RPR_ShowConsoleMsg
except ImportError:
    def RPR_ShowConsoleMsg(message):
        print(message, end="")

def main():
    RPR_ShowConsoleMsg("--- REAPER AI Initializing ---\n")
    
    try:
        # If this fails, REAPER still isn't seeing the folder
        import requests
        RPR_ShowConsoleMsg("Success: 'requests' library loaded.\n")
        
        # Calling local Ollama API
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": "llama3.2",
            "prompt": "Give me a one-sentence tip for a clean DI guitar recording.",
            "stream": False
        }
        
        r = requests.post(url, json=payload, timeout=10)
        r.raise_for_status()
        data = r.json()
        
        RPR_ShowConsoleMsg(f"\nOllama Suggestion: {data.get('response')}\n")
        
    except ImportError as e:
        RPR_ShowConsoleMsg(f"Error: Could not find requests. Checked: {venv_path}\n")
        RPR_ShowConsoleMsg(f"Current Sys Path: {sys.path}\n")
    except Exception as e:
        RPR_ShowConsoleMsg(f"Connection Error: {str(e)}\n")

if __name__ == "__main__":
    main()