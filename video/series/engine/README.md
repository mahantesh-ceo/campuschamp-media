# Line by Line: episode engine

Renders a "Line by Line" episode (Campus Champ, Python for first-year B.Pharm) from its script beats
to a finished 1920x1080 H.264 video with voices, music bed and sound effects. Everything on screen is
drawn in code (SVG + HTML in headless Chromium); nothing comes from image or video generation services.

```
node engine/build.mjs 1-1 c1             # voices (Sarvam) + timeline + captions
node engine/render.mjs 1-1 c1            # full video  -> out/1-1-c1.mp4 + out/1-1-c1.jpg
```

Run from `video/series/`. Set `SCRATCH=/some/tmp/dir` for intermediate files (frame parts, mix);
it defaults to the OS temp dir. Nothing intermediate is written into the repo.

## Pipeline

1. **build.mjs** reads `<lesson>/episodes.json` (beats: id, part, speaker, say, screen) and the
   episode's direction file `episodes/<lesson>/<bite>.dir.js`. It splits each line into sentences
   (or the `chunks` the direction file gives), applies the spoken-form fixes in `cast.js`, and asks
   **tts.py** to render any missing clip. Clips are cached by content hash in
   `audio/<lesson>/<bite>/<beat>.<n>.<speaker>.<hash>.wav`, so re-running only renders what changed.
   Beats are then **re-timed to the real audio**: `start = previous end`, then `pre` + clips (with
   `gap` between sentences) + `post`. Output: `out/<lesson>-<bite>.timeline.json`, a voice-tagged
   caption file `.vtt` (one cue per sentence) and a chapters file `.chapters.vtt` (one per part).
   `--no-tts` refuses to call the API and uses cached clips only.
2. **tts.py** calls Sarvam Bulbul (`bulbul:v4-flash`, en-IN, 48 kHz) through `tools/sarvam_tts.py`.
   The key comes only from the environment's network secret: run with `SARVAM_KEY_FROM_NETWORK=1`.
   No key or token is printed, logged or written. Each clip gets leading/trailing silence trimmed
   and is loudness-normalised.
3. **stage.html** loads the libraries and an episode file. `renderAt(t)` is deterministic: the
   picture at time `t` depends only on `t` and the timeline (seeded noise, no clocks), so frames can
   be drawn in any order by any number of workers.
4. **render.mjs** opens N Chromium pages (`WORKERS`, default 4), each drawing a slice of frames and
   piping JPEGs into its own ffmpeg; slices are concatenated, **sound.py** mixes voice + music + SFX,
   and the result is muxed (H.264 yuv420p crf 18, 30 fps, AAC 192k). A poster JPEG is taken 2.6 s into
   the title beat (or `POSTER_T`).
5. **sound.py** synthesises everything with numpy: a quiet pad bed (64 bpm, Dmaj9 - Bm7 - Gmaj7 - A6sus,
   with glass notes and air) that ducks under the voices, and small UI sounds (bell, chime, title,
   tick, pop, shutter, chalk, key, enter, paper, whoosh, tap, blink, and low: a calm falling pair of notes
   under a red error message). No downloaded audio.

Checking tools (all write wherever you point them; keep them out of the repo):

```
node engine/render.mjs 1-1 c1 --stills 3,40.5,95 DIR     # PNG stills at those seconds
node engine/render.mjs 1-1 c1 --beatstills DIR 40         # a still after every beat change up to 40 s
node engine/render.mjs 1-1 c1 --range 30,45 OUT.mp4       # a short silent clip to check motion
open engine/test/chars.html?sheet=cast                    # character sheets (cast|meera|leela|others)
open engine/test/code.html?t=0.7                          # code tiles + reader orb + output panel (run progress t)
```

## Files

| file | what it holds |
| --- | --- |
| `cast.js` | the three voices, spoken-form fixes, default pacing (shared by node and browser) |
| `build.mjs`, `tts.py` | voice planning, clip rendering, timeline + captions |
| `render.mjs`, `sound.py`, `stage.html` | frames, mix, mux; the browser page that draws a frame |
| `lib/core.js` | easing, ranges, seeded noise, colour helpers; timeline lookups `E.at`, `E.word`, `E.mouth`, `E.blink` |
| `lib/style.js` | palette (approved D-signature look), SVG filters (rim light, shade, glow, depth of field, chalk), motes |
| `lib/characters.js` | Meera, Leela, Raj, Kabir, Goli, the patient: poses, expressions, talk, blink, gestures, Leela's glasses |
| `lib/sets.js` | the gate exterior (neem, shutter, door, bell) and the Campus Pharmacy interior; `E.SHOP` layout |
| `lib/props.js` | prescription, tags, labels, strip, bubbles, slate + chalk kit, notebook card, EXAM NOTE sticky, screen |
| `lib/diagram.js` | code tiles, reader orb, output panel, arrows, numbered notes, captions, name tags, title, end card |
| `lib/stage.js` | camera (`E.camT`, parallax `E.layer`, `E.camPath`, `E.drift`), shot list, crossfades, frame assembly |
| `episodes/1-1/c1.js` | Episode 1's shots as data + small draw functions, and its sound-effect cues |
| `episodes/1-1/c1.dir.js` | Episode 1's per-beat pacing (pre, post, gap, chunks, fixed durations) |

## Making the next episode (c2 ... c10)

1. Add `episodes/1-1/cN.dir.js`: copy `c1.dir.js` and empty its `beats` map (every beat then gets the
   `cast.js` defaults); tune `pre`/`post`/`gap`/`chunks` once you see the shots.
2. Add `episodes/1-1/cN.js`: register `E.EPISODES['1-1/cN'] = { shots, sfx }`. A shot is
   `{ id, from: beatId, xfade, dip?, at?(), draw(lt, ctx) -> { world, ui } }`. Draw with absolute time
   `ctx.t` and anchor every motion to the voice: `E.at('cN-05', 1)` is the start of sentence 2 of beat
   5, `E.word('cN-05', 1, 'label')` the moment a word is spoken. Shots starting on a beat begin their
   crossfade half a fade early, so the picture has arrived before the voice.
3. Code beats use `E.ui.codeTiles`, `E.ui.reader`, `E.ui.output` (the m-code-run look). **Run every
   snippet in Python and paste its exact output** into the output panel.
4. `node engine/build.mjs 1-1 cN`, then stills, then the full render.

## Voices (chosen by audition, December 2026)

Speakers listed from the Bulbul v4 English personas; 30 candidates were auditioned on lines from
the script, measured for pitch (F0) and pace, and checked with speech-to-text (saarika) for
intelligibility.

| role | voice | pace | temp | why |
| --- | --- | --- | --- | --- |
| Narrator (host) | `ritu_en_reels` | 1.00 | 0.70 | female, lecture-like but cheerful, energetic and conversational; picked by the founder on 13 Dec 2026 from eight female voices (replaces `shubh_en_narration` / `shubh_en_audiobook`) |
| Meera | `ishita_en_stories` | 0.98 | 0.60 | young, bright and expressive (F0 about 220 Hz); sells "Ten?!" |
| Leela ma'am | `chandrika_en_stories` | 0.92 | 0.50 | lowest, steadiest female voice (F0 about 170 Hz), unhurried and kind |

Also tried: narrator (aditi, chandrika, girish, kalpit, ritu, sarang, shubh narration/gentle, simran);
Meera (aparna, ishita social, neha, nupur, roopa, sanchita, simran, sophia); Leela (aditi, amelia,
payal, ritu, roopa, sanchita, shabana, shalini, zarina).

With a female narrator, scenes with Meera and Leela ma'am need a check that the three voices stay distinct.

Spoken-form fixes in `cast.js`: "B.Pharm" is sent as "B Pharm" (read literally it came out as
"B formed"), and "?!" as "?". Captions keep the written form.
