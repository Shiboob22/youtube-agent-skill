---
name: yt-watch
description: >-
  Watch a YouTube video from its link - Gemini returns what is said and what is
  shown, with timestamps. Use whenever the user pastes a YouTube URL, says "watch
  this", "what's in this video", "learn from this tutorial", or wants knowledge
  pulled from one or more videos.
---

# yt-watch

Claude cannot open a YouTube link. Gemini can: it reads the video's frames and audio on Google's
side, so nothing is downloaded here.

```bash
python3 watch.py https://youtu.be/VIDEO_ID > video.md          # transcript + visual notes
python3 watch.py https://youtu.be/VIDEO_ID "your own question"  # ask about the video directly
```

Needs a free Google AI Studio key: injected by the proxy for generativelanguage.googleapis.com,
or set as `GEMINI_API_KEY`. Public and unlisted videos only; private ones fail.
The free tier allows about 20 requests a day per model; a 429 "quota exceeded" on both models
(watch.py falls back to the lite one by itself) means wait until tomorrow.

## Using the output

- Save it to a file and work from the file - a long video's notes are large.
- The `## Transcript` feeds yt-shorts, yt-chapters and yt-seo. Timings are approximate (to the
  second); for dead-air cuts use yt-edit on a Whisper transcript instead.
- Several videos on one subject: watch each, then distil the techniques they share, with the
  video and timestamp each came from. Do not invent a technique no video showed.
- Gemini can mishear names and numbers. Quote it as Gemini's reading, not as fact.
