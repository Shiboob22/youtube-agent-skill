#!/usr/bin/env python3
"""transcribe.py - timestamped SRT transcript of a video/audio file via Gemini.

    python3 transcribe.py recording.mp4 > transcript.srt
    python3 transcribe.py recording.mp4 --model gemini-3.5-flash > transcript.srt

Key: GEMINI_API_KEY, or a proxy that injects it (then any placeholder works).
"""
import base64, json, os, re, subprocess, sys, time, urllib.error, urllib.request

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
PROMPT = ("Transcribe this audio verbatim in its original language and script (never transliterate), including filler words (um, uh, like) and repeated "
          "false starts. Output ONLY valid SRT: one cue per phrase, max ~8 seconds each, "
          "timestamps HH:MM:SS,mmm as accurate as you can. No commentary, no code fences.")


def to_srt(text):
    text = re.sub(r"^```\w*\n|\n```\s*$", "", text.strip())
    assert re.search(r"\d\d:\d\d:\d\d,\d{3} --> \d\d:\d\d:\d\d,\d{3}", text), "Gemini did not return SRT:\n" + text[:500]
    return text + "\n"


def main(a):
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    model = a[a.index("--model") + 1] if "--model" in a else "gemini-3.5-flash"
    # shortcut: whole file sent inline (~20 MB request cap, about 80 min at 32 kbps); upgrade to the Files API for longer recordings
    mp3 = subprocess.run(["ffmpeg", "-v", "error", "-i", a[0], "-vn", "-ac", "1", "-ar", "16000",
                          "-b:a", "32k", "-f", "mp3", "-"], capture_output=True, check=True).stdout
    body = {"model": model, "messages": [{"role": "user", "content": [
        {"type": "text", "text": PROMPT},
        {"type": "input_audio", "input_audio": {"data": base64.b64encode(mp3).decode(), "format": "mp3"}}]}]}
    req = urllib.request.Request(URL, json.dumps(body).encode(), {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + os.environ.get("GEMINI_API_KEY", "proxy-injected")})
    for attempt in range(4):  # free tier answers 503/429 when busy
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                return sys.stdout.write(to_srt(json.load(r)["choices"][0]["message"]["content"]))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or attempt == 3:
                sys.exit(f"Gemini {e.code}: {e.read().decode()[:500]}")
            time.sleep(5 * 2 ** attempt)


if __name__ == "__main__":
    assert to_srt("```srt\n1\n00:00:00,000 --> 00:00:02,000\nhi\n```") == "1\n00:00:00,000 --> 00:00:02,000\nhi\n"
    main(sys.argv[1:])
