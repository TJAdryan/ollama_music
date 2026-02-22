import json
import urllib.request
from reaper_python import *

def create_midi_notes(track, chords):
    # Create a 4-bar MIDI item (16 quarter notes long)
    start_pos = RPR_GetCursorPosition()
    end_pos = start_pos + 8.0 # 8 seconds (approx 4 bars at 120bpm)
    
    # Create the item on the selected track
    midi_item = RPR_CreateNewMIDIItemInProj(track, start_pos, end_pos, False)
    take = RPR_GetActiveTake(midi_item)

    # Note logic: [Selected, Muted, Start(ppq), End(ppq), Chan, Pitch, Vel]
    # ppq = pulses per quarter note (usually 960 in REAPER)
    ppq = 960
    
    for i, chord in enumerate(chords):
        start_ppq = i * ppq * 4 # One chord per bar
        end_ppq = start_ppq + (ppq * 4)
        for pitch in chord:
            # FNC: (take, sel, muted, start, end, chan, pitch, vel, noSort)
            RPR_MIDI_InsertNote(take, False, False, start_ppq, end_ppq, 0, pitch, 90, True)
    
    RPR_MIDI_Sort(take)
    RPR_UpdateTimeline()

def main():
    track = RPR_GetSelectedTrack(0, 0)
    if not track:
        RPR_ShowConsoleMsg("Select a track to receive MIDI.\n")
        return

    RPR_ShowConsoleMsg("Asking AI to compose a progression...\n")

    # Prompting for a structured response (MIDI note numbers for Cmaj7, Am9, etc.)
    prompt = "Provide a list of 4 chords for a post-rock song. Return ONLY a JSON list of lists containing MIDI note numbers. Example: [[60, 64, 67], [57, 60, 64]]"
    
    url = "http://localhost:11434/api/generate"
    body = json.dumps({"model": "llama3.2", "prompt": prompt, "stream": False}).encode()
    
    try:
        req = urllib.request.Request(url, data=body, headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=20) as f:
            resp = json.loads(f.read().decode())
            # Basic cleanup if AI adds extra text
            raw_text = resp['response'].strip()
            # Extract just the JSON part if the AI talked
            if "[" in raw_text:
                json_str = raw_text[raw_text.find("["):raw_text.rfind("]")+1]
                chords = json.loads(json_str)
                create_midi_notes(track, chords)
                RPR_ShowConsoleMsg("MIDI Item Created Successfully.\n")
    except Exception as e:
        RPR_ShowConsoleMsg(f"Error: {e}\n")

if __name__ == "__main__":
    main()