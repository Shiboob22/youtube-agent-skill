#!/usr/bin/env python3
"""watch.py - have Gemini watch a public YouTube video: what is said AND what is shown.

    python3 watch.py https://youtu.be/VIDEO_ID                 # transcript + visual notes
    python3 watch.py https://youtu.be/VIDEO_ID "List every editing technique shown, with timestamps"

Key: GEMINI_API_KEY, or a proxy that injects it (then any placeholder works).
"""
import json, os, re, sys, time, urllib.error, urllib.request

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODELS = ["gemini-3.5-flash", "gemini-3.5-flash-lite"]  # flash first; lite when flash is overloaded
DEFAULT = ("Watch this whole video. Output two sections.\n"
           "## Transcript\nEvery word said, verbatim, one line per sentence, each prefixed [MM:SS].\n"
           "## Visuals\nWhat is shown, [MM:SS] per change: on-screen text, cuts, b-roll, graphics, "
           "demonstrations, camera moves. Note anything shown but not said.")


def is_youtube(u):
    return bool(re.match(r"https?://(www\.|m\.)?(youtube\.com/(watch\?|shorts/|live/)|youtu\.be/)", u))


def ask(url, prompt):
    for model in MODELS:
        body = json.dumps({"model": model, "messages": [{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": url}}]}]}).encode()  # compat endpoint takes video links here
        for attempt in range(3):
            req = urllib.request.Request(URL, body, {
                "Content-Type": "application/json",
                "Authorization": "Bearer " + os.environ.get("GEMINI_API_KEY", "proxy-injected")})
            try:
                with urllib.request.urlopen(req, timeout=900) as r:
                    return json.load(r)["choices"][0]["message"]["content"]
            except urllib.error.HTTPError as e:
                err = f"Gemini {e.code} ({model}): {e.read().decode()[:400]}"
                if e.code not in (429, 503):
                    sys.exit(err)
                time.sleep(5 * 2 ** attempt)  # free tier answers 503/429 when busy
    sys.exit(err)


if __name__ == "__main__":
    assert is_youtube("https://youtu.be/abc") and is_youtube("https://www.youtube.com/watch?v=abc")
    assert is_youtube("https://youtube.com/shorts/abc") and not is_youtube("https://evil.com/youtube.com/watch?v=1")
    a = sys.argv[1:]
    if not a or not is_youtube(a[0]):
        sys.exit(__doc__)
    print(ask(a[0], a[1] if len(a) > 1 else DEFAULT))
