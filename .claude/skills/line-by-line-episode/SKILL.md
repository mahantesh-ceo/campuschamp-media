---
name: line-by-line-episode
description: Build, check and ship one episode of the Campus Champ "Line by Line" BP101T video series (lesson 1.1 onward) in this repo. Use when writing or changing an episode script, voicing it, rendering it, checking its frames, making its review page, or committing it.
---

# Line by Line: one episode, start to finish

Work on **one episode at a time**: script → voice → render → frame check → founder approval → commit → next.
English only for now. Never start the next episode before the founder approves the current one.

## Video budget (founder, 2026-12-15)

- Each lesson gets **one** concept film, 3–4 minutes, on the concept bite that carries the lesson's
  central idea. Choose that bite when the lesson's bites are written.
- Walkthrough, practice and recap bites get no film. The in-app step-through, the task card and the
  quiz from memory do that job.
- Error bites use clips from `content/bp101t/error-films.json`. Each clip covers one error, names no
  lesson number and has no "next" hook, so any lesson can reuse it. Make a new clip only when no
  existing clip covers that error.
- `tools/pathway/validate_bp101t_bites.py` enforces this. Lessons 1.1–1.3 keep the films already
  approved; lesson 1.3's episodes end at e1.

## Where things are (run from the repo root unless stated)

- Script source: `video/series/tools/episodes_src.py`. Build with
  `python3.14 -I video/series/tools/build.py` → regenerates `video/series/1-1/*.md` and `episodes.json`,
  runs every code sample on Python 3.14 and enforces one number-word per sentence. It must print "all checks passed".
- Pacing: `video/series/engine/episodes/1-1/<bite>.dir.js` (pre/post/gap; last beat post 2.6).
- Picture: `video/series/engine/episodes/1-1/<bite>.js` (shots `{id, from, xfade, draw(lt,c)}`,
  registered as `E.EPISODES['1-1/<bite>']`). Copy the art kit from the previous episode file.
- Engine docs: `video/series/engine/README.md`.

## Steps (from `video/series/`)

1. Script beats narrator-only: `part='Episode N'`, `who='host'`. Each beat links to an earlier
   episode by name. Practice episodes set the task and never show the solution.
2. Voice: `SARVAM_KEY_FROM_NETWORK=1 node engine/build.mjs 1-1 <bite>` (key only from the network secret).
3. Speech check: transcribe the clips (Sarvam saarika, en-IN) and compare to the script; reword any
   word the transcriber mishears (for example "caret" → "little arrow").
4. Render: `node engine/render.mjs 1-1 <bite>` → `out/1-1-<bite>.{mp4,jpg,vtt,chapters.vtt}`.
5. Key frames: stills at about 75% of each beat (`--stills t1,t2,... DIR`) plus a contact sheet
   (ffmpeg xstack). **Always pass `-nostdin` to ffmpeg inside `while read` loops.** Look at every
   frame: overlaps, empty halves of the screen, text cut off, labels on the wrong line.
6. Copy masters to `media/bp101t/1-1/en/series-<bite>.{mp4,jpg,vtt}`.
7. Review page: re-encode (crf 26, preset slow, AAC 128k, faststart) into a scratch folder, list the
   moments with tap-to-seek times, publish it, and ask the founder to approve in chat.

## Commit (only after approval)

- Stage explicit paths only; never `git add -A`. Never commit `package-lock.json`, the held template
  videos in the media root, or untracked `media/bp101t/4-x` and `5-x`.
- Voice clips live under the git-ignored `audio/`: add only the clips listed in
  `out/1-1-<bite>.plan.json`, with `git add -f`.
- Identity: `git -c user.name="Mahantesh" -c user.email="mahantesh-ceo@users.noreply.github.com" commit`.
- Push: `git pull -q --rebase --autostash && git push -q origin HEAD:main`.

## Content rules that always apply

- The pharmacy is "Campus Pharmacy"; the clerk is "Raj".
- Never say "today" in narration: learners watch several episodes in one sitting (build.py enforces it).
- No PCI or university-approval claims. No video for unpublished units. No "coming soon" without a plan.
- Never print, log or commit keys or tokens.
