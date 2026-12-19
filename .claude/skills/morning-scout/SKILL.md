---
name: morning-scout
description: Daily web design & dev news briefing. Finds the top 5 highest-impact stories in web design, UI/UX, frontend tooling, CSS/browser features, and AI-assisted design/dev workflows, dedupes against the last report, and saves to Google Docs plus a local markdown mirror. Use when the user runs /morning-scout or asks for the morning briefing.
---

# Morning Scout

All rules below are permanent. They live here so cloud scheduled runs get them without any other file.

## 1. Time window
- Get today's date (local to the user if known, otherwise UTC).
- Monday: cover everything since Friday 00:00 (Fri, Sat, Sun, Mon morning).
- Tuesday to Friday: cover the last 24 hours.
- Saturday/Sunday: last 24 hours (only runs if triggered manually).

## 2. Topics (in scope)
- Web design and UI/UX: notable patterns, design system releases, critiques.
- Frontend tooling: React, Next.js, Tailwind, Vite, bundlers, Vercel platform changes.
- CSS and browser features: new specs, Baseline status changes, Chrome/Safari/Firefox releases.
- AI-assisted design/dev workflows: Claude Code / Codex skills and features, Figma updates, AI design tools.
- Notable editorial or interactive web launches (award-level sites, studio launches).

Out of scope: funding rounds with no product change, generic AI model news with no design/dev angle, listicles, SEO spam, opinion pieces without new information.

## 3. Research
- Use web search. Prefer primary sources: official blogs, changelogs, release notes, spec pages, the launch itself.
- Use a secondary source (newsletter, article) only when no primary source exists.
- Verify each story's publish date falls inside the time window.
- Collect 10 to 15 candidates, then rank by impact: how many of our audience (founders, creative directors, designers, frontend devs) it changes work for, and how soon.

## 4. Deduplicate
1. Open Google Drive folder `Web Design & Dev/Briefings/Morning Scout`. Read the most recent `Scout - YYYY-MM-DD` doc.
2. If Drive is unavailable or the folder is empty, read the newest file in local `morning-scout/archive/` (and `morning-scout/output/` if archive is empty).
3. Drop any candidate that covers the same release, launch, or announcement as an item in that report, even with a different source link. A genuinely new development on the same topic (for example, stable release after a beta) is allowed.
4. Keep the top 5 that remain. If fewer than 5 qualify, publish fewer. Never pad.

## 5. Format (exact)
```
# Scout - YYYY-MM-DD

Window: <start date> to <end date>

1. <One plain sentence on what happened and why it matters to our audience.> [Source](<direct URL>)
2. ...
3. ...
4. ...
5. ...
```
Rules:
- Exactly one sentence per story. Max 35 words.
- Plain English, no hype, no exclamation marks, no emoji.
- Name the specific thing (feature, version, property, product). No vague "big update".
- Link goes directly to the primary source, not a homepage or aggregator.
- No intro paragraph, no outro, no "key takeaways" section.

## 6. Save
1. Google Docs: create a doc named `Scout - YYYY-MM-DD` inside `Web Design & Dev/Briefings/Morning Scout`. If a doc with that name exists, add ` (2)` rather than overwrite.
2. Local mirror: before writing, move any existing file in `morning-scout/output/` to `morning-scout/archive/`. Then write `morning-scout/output/Scout-YYYY-MM-DD.md` with identical content.
3. Never delete files.

## 7. Boundaries
- Do not email, message, or share the doc with anyone.
- If Drive save fails, still write the local file and report the failure in the final message.

## 8. Done when
- 1 to 5 stories, each one sentence with a working direct source link.
- No story duplicates the previous report.
- Google Doc exists in the right folder (or failure reported) and the local mirror is written.
- Final message lists: the window covered, the doc link, the local path, and any skipped step.
