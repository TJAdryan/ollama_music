import json
import urllib.request
import urllib.error

try:
    from reaper_python import RPR_GetSelectedTrack, RPR_GetTrackName, RPR_ShowConsoleMsg
except ImportError:
    def RPR_GetSelectedTrack(project_index, track_index):
        return None

    def RPR_GetTrackName(track, name, buf_size):
        return False, track, "", buf_size

    def RPR_ShowConsoleMsg(message):
        print(message, end="")

def main():
    # 1. Get Context
    track = RPR_GetSelectedTrack(0, 0)
    if not track:
        RPR_ShowConsoleMsg("Please select a track first.\n")
        return
    _, _, track_name, _ = RPR_GetTrackName(track, "", 256)

    RPR_ShowConsoleMsg(f"Consulting Ollama for '{track_name}'...\n")

    # 2. Prepare Request
    url = "http://localhost:11434/api/generate"
    data = json.dumps({
        "model": "llama3.2",
        "prompt": f"One short mix tip for a {track_name} track in post-rock.",
        "stream": False
    }).encode("utf-8")

    # 3. Execute via standard urllib (REAPER-safe)
    try:
        req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
        # 30s timeout to allow model loading
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            RPR_ShowConsoleMsg(f"\nAI: {result.get('response')}\n")
            
    except urllib.error.URLError as e:
        RPR_ShowConsoleMsg(f"\nConnection Error: {str(e.reason)}\n")
    except Exception as e:
        RPR_ShowConsoleMsg(f"\nError: {str(e)}\n")

if __name__ == "__main__":
    main()