---
name: repurpose
description: Turns project notes, changelogs, or scripts in repurposer/input/ into platform-native drafts for Behance, Instagram Reels, Instagram carousels, LinkedIn, and X threads, without reusing past hooks. Use when the user runs /repurpose or asks to repurpose a project into social content.
---

# Repurpose

Read `CLAUDE.md` (root) and `repurposer/CLAUDE.md` first for voice and boundaries.

## 1. Inputs
- Read every file in `repurposer/input/` (or only the file the user names).
- If the input is missing the outcome, the stack, or who the client is (and whether they can be named), ask before drafting.
- Skim `repurposer/examples/` for the matching type (`case-studies/`, `dev-breakdowns/`, `ui-ux-notes/`) and match its structure and length.

## 2. Hook check
- Read `repurposer/hooks-log.md`.
- Do not reuse any logged hook, and do not reuse the same angle on the same project.
- Each platform draft gets a different hook.

## 3. Drafts
Write one file per platform into `repurposer/output/<platform>/`, named `<project-slug>_<platform>_v1.md`. If the name exists, increment the version. Never overwrite.

**behance/** — clean editorial case study.
Sections: Problem. Design system and typography choices (typefaces, scale, grid, color, why). Technical build (stack, notable components, performance/accessibility numbers). Result (measurable where possible). Include a shot list of images to export.

**instagram-reels/** — punchy script, 20 to 45 seconds.
Open with a concrete visual or result hook (the finished screen, a before/after, a number). No question openers unless the user asks. Format: timestamped lines with on-screen text and voiceover. End with one takeaway, not a "follow for more".

**instagram-carousels/** — slide-by-slide, 6 to 10 slides.
Slide 1: hook. Middle: one UI/UX lesson or before/after per slide, max 25 words each. Last slide: the takeaway. Include a short caption.

**linkedin/** — practical founder/builder takeaway.
150 to 250 words. Short paragraphs. Zero corporate jargon. One lesson a founder or creative director can apply this week.

**x-threads/** — concise, scannable thread.
5 to 8 posts, each under 280 characters. First post stands alone. Concrete UI/dev insights: name the property, component, or metric.

## 4. Log hooks
Append one line per new hook to `repurposer/hooks-log.md`:
`| YYYY-MM-DD | project-slug | platform | hook text | angle |`

## 5. Scope rules
- Client names, project specifics, and one-off requests stay in this run's drafts only.
- Promote a rule to `repurposer/CLAUDE.md` or this skill only if it is a universal voice or layout rule, and only after the user confirms.

## 6. Boundaries
- Drafts only. Never post, schedule, or send.
- Do not name a client or show unreleased work unless the input says it is cleared.

## 7. Done when
- One draft per requested platform exists in the right folder.
- No hook repeats the log or another draft from this run.
- `hooks-log.md` has the new lines.
- Final message lists the file paths and any open questions.
