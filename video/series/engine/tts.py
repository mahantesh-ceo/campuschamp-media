"""Line by Line voices: renders the clips a plan asks for with Sarvam Bulbul (English).

Usage: SARVAM_KEY_FROM_NETWORK=1 python3 engine/tts.py <plan.json>

The plan (written by build.mjs) lists one job per spoken chunk: {file, speaker, text}. Existing files are
kept (the file name carries a hash of voice + text + settings), so re-running only renders what changed.
The key comes only from the environment's network secret (see tools/sarvam_tts.py); nothing here prints,
logs or writes it.
"""
import base64
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "tools"))
from sarvam_tts import client  # noqa: E402

MODEL = "bulbul:v4-flash"


def render(c, job):
    r = c.text_to_speech.convert(text=job["tts"], model=MODEL, language_code="en-IN", speaker=job["voice"],
                                 pace=job["pace"], temperature=job["temperature"], speech_sample_rate=48000)
    wav = base64.b64decode("".join(r.audios))
    with tempfile.NamedTemporaryFile(suffix=".wav") as w:
        w.write(wav)
        w.flush()
        # trim leading/trailing silence so timing is exact, then normalise loudness (dialogue at -18 LUFS)
        af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,"
              "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,"
              "loudnorm=I=-18:TP=-2:LRA=9")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w.name, "-af", af, "-ar", "48000", "-ac", "1",
                        job["file"]], check=True)


def main():
    plan = json.load(open(sys.argv[1]))
    todo = [j for j in plan["clips"] if not os.path.exists(j["file"])]
    if not todo:
        print("voices: all clips cached")
        return
    c = client()

    def go(job):
        err = ""
        for attempt in range(6):
            try:
                os.makedirs(os.path.dirname(job["file"]), exist_ok=True)
                render(c, job)
                return None
            except Exception as e:  # rate limits and network blips: back off and retry (message only, no request data)
                err = type(e).__name__
                time.sleep(2 + attempt * 3)
        return f"{os.path.basename(job['file'])}: {err}"

    with ThreadPoolExecutor(4) as pool:
        failed = [r for r in pool.map(go, todo) if r]
    print(f"voices: {len(todo) - len(failed)} rendered, {len(failed)} failed")
    for f in failed:
        print("  ", f)
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
