# Writer report: Line by Line, chapter 1.1 (pilot)

> The original report (below, up to "Revision 1") describes the first draft. Where Revision 1 changed something, the original text is marked *(superseded)*. The current state is in the Revision 1 section at the end.

## Files
- `video/series/story-bible.md`: premise, cast with visual specs, places, recurring objects and motifs, narrator voice, episode grammar, tone and look (palette, code card, motion and sound rules), naming and fact rules, and the arc for all 33 BP101T lessons.
- `video/series/1-1/beats.md`: one block per episode, plus the full coverage checklist (learn, explanation, walkthrough, errors, mistakes, glossary, exam, quiz).
- `video/series/1-1/c1.md`, `c2.md`, `c3.md`, `c4.md`, `w1.md`, `p1.md`, `p2.md`, `p3.md`, `r2.md`: full timed scripts.
- `video/series/1-1/episodes.json`: the same 151 beats in structured form. Each beat has `id`, `speaker` (`narrator` / `meera` / `leela`), `say`, `screen`, and optionally `code`, `highlight` and `output`. Extra fields for convenience: `part`, `start`, `seconds`, plus episode-level `idea`, `check`, `setting`, `words` and `seconds`.

The `.md` scripts and the JSON are generated from one source, so they cannot drift apart. The source and build script are in my scratchpad and can be added to the repo if the team wants to regenerate after edits. *(Superseded: they now live in `video/series/tools/`; see Revision 1.)*

## Lengths (timed at 120 wpm, plus pauses and holds)
| Bite | Episode | Spoken words | Est. running time |
|---|---|---|---|
| c1 | What is a program? | 313 | 3:04 (184 s) |
| c2 | What is a programming language? | 294 | 2:50 (170 s) |
| c3 | Why Python? | 423 | 4:00 (240 s) |
| c4 | How does Python run a program? | 343 | 3:15 (195 s) |
| w1 | Watch it run | 296 | 2:47 (167 s) |
| p1 | Say hello (practice setup) | 68 | 0:40 (40 s) |
| p2 | Make a medicine label (practice setup) | 76 | 0:44 (44 s) |
| p3 | Find the bug (errors, then practice setup) | 333 | 3:11 (191 s): Part A 2:48, Part B 0:23 |
| r2 | Summary | 262 | 2:34 (154 s) |
| | **Total** | **2,408** | **about 23 minutes** |

*(Superseded: see the Revision 1 lengths table, 10 episodes, 24:11.)*

## Code checks
Every code block was run through a copy of the Campus Champ runner's harness (`test-pathway/src/lib/pythonRunner.ts`: Python 3.14, file `program.py`, traceback filtered to the student's frames). Every output revealed on screen matches what it prints, character for character, tracebacks included. The C program in c3 was compiled and run as well, and prints `Drug: Paracetamol`. The binary for "Drug: Paracetamol" in c2 is exact ASCII.

## Pharmacy name *(superseded)*
- The first draft proposed a name of its own. The founder chose **Campus Pharmacy**, a small pharmacy at the gate of Meera's college, with an old neem tree shading its steps. See Revision 1.

## Judgement calls
1. *(Superseded: e1 now exists.)* **Errors live in p3.** The lesson has no bite for its `errors` section, but rule 9 requires it to be taught, and the r2 check tests it (the syntax-error option). So p3 is a full episode: Part A teaches errors (2:48) and Part B is the practice setup (0:23). Recommendation: add an "e1 · When Python gets stuck" bite before p3. Part A becomes that episode unchanged, and Part B becomes p3 with a one-line pickup added, bringing it to about 0:30.
2. **Case-sensitivity is named in r2, not before p3.** It *is* p3's solution, so teaching it earlier would break "never the solution". p3 teaches how to read a NameError ("a word Python doesn't know"). The student finds the capital P, then r2 names it with the real error and the fix.
3. **The other mistakes go in the practice setups** as warnings using *different* examples: curly quotes in p1 (Kabir's `print(“Good morning”)`) and leading spaces in p2. Missing quotes are covered in p3 Part A.
4. **Exam-only facts get a yellow EXAM NOTE sticky**, at most one per episode: OOP in c3, bytecode and the Python Virtual Machine plus source code and statement in c4, dynamically typed in w1. High-level is pictured in c2 (the ladder) and named in c3. "Formal language" is named in c2. Portable and community are in c3. Cmax, Tmax, CADD and cheminformatics are in c3.
5. **Syllabus facts are named; the story world stays fictional.** Guido van Rossum, C, Java, JavaScript, NumPy, Pandas, Matplotlib, Windows, macOS and Linux are stated as facts because the exam needs them. Chat apps and word processors are never named ("the class group chat", "documents"). No town, hospital, company, chain or medicine brand is named.
6. **Campus Champ exists in the story** as the app Meera practises on. This reconciles the lesson's "Welcome to Campus Champ!" with the story pharmacy. *(Superseded: the p2 header is now `CAMPUS PHARMACY`, and Leela's line about the practice app's name is cut.)*
7. **Only three voices** (Narrator, Meera, Leela), matching the JSON speaker spec. Kabir speaks through capital-letter texts and Raj (first draft: another name) through his NO ERRORS SINCE 1998 card. Both can get voices later.
8. **Numbers.** Prescriptions are spoken as short sentences ("Paracetamol, five hundred milligrams. Take one tablet. Three times a day.") and sums in words ("the strength times three"). The automated check's only flags are single quantities spoken as several words.
9. **The c2 customer buys ORS sachets.** An unnamed strip refill could suggest dispensing a prescription drug without a prescription, so she buys ORS instead.

## Problems found in the lesson content (for the content owner)
1. *(Resolved: the runner now uses `TracebackException`; r2-02 shows the hint.)* **The app doesn't show Python's "Did you mean" hint.** `mistakes[0].see` says the student sees `NameError: name 'Print' is not defined. Did you mean: 'print'?`. Plain Python 3.14 prints that, but the app's runner builds its traceback with `traceback.format_exception_only(type(e), e)`, which drops the suggestion. The app prints only `NameError: name 'Print' is not defined`. Either fix the runner (format the exception with its traceback, or compute the suggestion) or change the lesson text. The pilot shows exactly what the app prints.
2. **The curly-quote message is truncated.** `mistakes[1].see` reads `SyntaxError: invalid character '“'`, but Python prints `SyntaxError: invalid character '“' (U+201C)`.
3. **The lesson's error outputs omit the traceback.** `errors.examples[*].output` shows only the final line, while the app shows the full traceback (file, line, caret). The videos show the real output and teach students to find "line N" in it, which is what they will meet in practice.
4. *(Resolved: t2 is now 3 times a day, `250 * 3`.)* **Amoxicillin "250 mg, 4 times a day" (task t2) needs a pharmacist's look.** Amoxicillin is most often given every 8 hours (three times a day). Six-hourly dosing exists but is less typical. The script keeps the lesson's values and makes Ananya a child to stay plausible. A safer alternative is "Frequency : 3 times a day / Daily dose: 750 mg" (`250 * 3`). That changes the task's expected output and check.
5. *(Resolved: e1.)* **The bite map has no home for `errors`** (see judgement call 1). The r2 check depends on it.
6. **Thin spots in the exam answer.** "Cheminformatics" and "Python Virtual Machine" appear only in the exam text, and there is no OOP lesson anywhere in BP101T. The pilot covers each in one sentence with a picture, but the exam answer asks students to list features they will never use in this course.
7. *(Resolved: the header is now `======== CAMPUS PHARMACY ========`.)* **The p2 label header didn't fit the story.**

## Things a reviewer should look at first
- *(Superseded: c3 is now 3:26; p3 is now 0:30.)* c3 is at the 4:00 ceiling because the exam's feature and application list is long. If it must shrink, the community beat (c3-15) and Leela's "Fewer symbols…" (c3-09) are the safest cuts.
- p3's length exceeds the 30–45 s practice setup rule by design (judgement call 1).

---

# Revision 1

Applies `REVIEW-1.md` (Critical 2, Important 9, Minor 26) and the founder's six changes. **No finding was declined.** I9 was fixed by the content owner in en.json.

## Files
- **New:** `video/series/tools/`. It holds `episodes_src.py` (the **canonical** source of every script and of `episodes.json`), `build.py` (generates and checks), `runner_copy.py` (a copy of the app runner's harness) and `README.md` (how to run it).
  - Run from the media repo root: `python3.14 -I video/series/tools/build.py`. If needed, install it first with `uv python install 3.14`.
  - It exits 1 on any failed check.
- **New:** `1-1/e1.md` · When Python gets stuck.
- **Regenerated:** `c1 c2 c3 c4 w1 e1 p1 p2 p3 r2` `.md` and `episodes.json`. That is 10 episodes and 160 beats, in this order.
  - Each script header now carries a **Covers:** line.
  - Each header also says "Generated from `../tools/episodes_src.py`. Edit the source, not this file."
  - The JSON also gains `episode` and `covers` fields.
- **Rewritten:** `story-bible.md` (every section except §6) and `beats.md` (10 episodes and the full coverage tables).

## What `build.py` checks on every run
- Every code block runs under Python 3.14 through the runner copy, and every on-screen output matches it character for character.
- The t1 expected output, the t2 expected output and the t2 solution's output, and the t3 starter all equal `content/bp101t/1-1/en.json` exactly.
- No spoken sentence carries two numbers.
- Retired names do not appear. The list is stored reversed, so the build file does not contain them either.
- Episode order and speaker ids (`narrator` / `meera` / `leela`) are correct.
- Timing is 120 wpm, plus 0.4 s per beat, plus the pause or hold.

## Founder changes applied
1. **Campus Pharmacy.**
   - It is a small pharmacy at the gate of Meera's college, with an old neem tree shading its steps.
   - The neem is the season clock: the series opens in the monsoon with neem fruit on the steps, and the finale is under the neem in blossom.
   - Four o'clock tea happens on the steps under the neem.
   - The retired tree's name appears nowhere in `video/series/` except `REVIEW-1.md`, which is not my file.
   - Leela's line explaining the header as the practice app's name is cut.
2. **Raj.** The character is renamed everywhere, with the same role, look and NO ERRORS SINCE 1998 card. The old name appears only in `REVIEW-1.md`.
3. **The label task.**
   - p2 and the w1 and r2 callbacks use `======== CAMPUS PHARMACY ========` (33 characters) and Amoxicillin 250 mg, 3 times a day.
   - The daily dose is `250 * 3` = 750 mg.
   - The build checks it against en.json t2: expected output and solution output.
4. **The runner.**
   - `runner_copy.py` now formats errors with `traceback.TracebackException(type(e), e, e.__traceback__).format_exception_only()`.
   - All code was re-run. r2-02 now shows `NameError: name 'Print' is not defined. Did you mean: 'print'?`, and the narration uses it ("Python even suggests the fix").
   - The e1 NameError (`weight`) and the p3 starter output are unchanged; neither gets a hint.
5. **e1 · When Python gets stuck** sits between w1 and p1.
   - It teaches error, the WHERE/WHY reading, NameError, missing quotes, the syntax error (nothing runs), bug, debugging, and the wrong-answer bug that calls back to the c1 chalk computer's "10 tablets".
   - p3 is now a normal setup (0:30) with a one-line pickup.
   - I re-checked every pickup and hook along c1 → c2 → c3 → c4 → w1 → e1 → p1 → p2 → p3 → r2.
     - w1 hooks on Kabir's "I BROKE PYTHON. IT'S ALL RED."
     - e1 hooks on the pink slip.
6. **The critical rewrites.**
   - c4 owns the Raj-as-translator picture as the interpreter; c2 only plants it.
   - c3 is 3:26, with the applications told as one medicine's life.
   - Meera speaks in every episode except p1, which has a narrator-only cold read by design. Lines per episode: c1 3, c2 4, c3 1, c4 1, w1 1, e1 1, p2 1, p3 1, r2 7.

## Review findings

### Critical and Important
| # | Status | How |
|---|---|---|
| C1 | Fixed | **c2** plants Raj ("Raj knows both languages. Hold on to that picture."). The programming-language picture is now its own image: a bridge built from code planks, then a strict shorthand ("Cetirizine 10 mg 0-0-1") for formal language. **c4-10** pays off Raj as the interpreter. One meaning per motif is written into bible §4. |
| C2 | Fixed | **c3** is now 3:26 (359 words; it was 4:00). The applications are told as one molecule glyph's life, in the order a drug lives: design, pharmacokinetics (Cmax, Tmax), safety signals, then the label printer. Each exam term is an on-screen tag. Community is folded into the portable line. OOP is the glucometer (I7). The C-versus-Python reaction is Meera's, not a fourth Leela aphorism. |
| I1 | Fixed | Meera has her voice back, with six new lines in c3, c4, w1, e1, p2 and p3, one in each, as the review asked. Examples: c4 "Wait, so does it read the whole thing first?"; w1 "It's a label. I can read every line."; e1 reads the WHY; p2 "No sums in my head. Got it."; p3 "Read the message first. Like a prescription." The bible §2 adds a Meera voice rule. |
| I2 | Fixed | c4-10 says "gets each line carried out, one at a time". c4-17 is now the Meera/Leela exchange ("It checks the whole thing first. Then it runs it, one line at a time."), then one sentence on bytecode and the PVM with "A statement is just one instruction". e1 explains the syntax error with the check-first picture; the bytecode fold is only a silent visual callback. |
| I3 | Fixed | In w1 the bar appears above line 1 and glides past the greyed comment with no tick or pause, and the hash sign glows as it passes. The narration is the reviewer's R4. |
| I4 | Fixed | Errors are now taught in e1, before p1. The p1 and p2 warnings follow the DIM_LAST rule (red strip, every line dimmed except an enlarged last line) and say "Python stopped again". |
| I5 | Fixed | e1-19: "That's why an interpreted language is easy to test and debug." Meera adds it to her INTERPRETER card. The coverage table maps exam feature 2 to c4 and e1-19. |
| I6 | Fixed | w1-11 says the star sign means multiply. w1-12: "One tablet's strength. Three times a day. Python works out the total first…", with the c4 prescription's "3 times a day" ghosting in beside `3`. In p2, Meera says "No sums in my head" against `250 * 3`. |
| I7 | Fixed | OOP is now the c1 glucometer (readings card plus actions card). The drawers stay reserved for variables in 1.3; the bible §4 says so. |
| I8 | Fixed | c3 shows "a classmate's laptop". Meera has only her phone until r2. |
| I9 | Fixed (content owner) | The content owner changed en.json: the hook is now "Your first program, today", and `minutes` is **40**. *(Corrected in Revision 2: the first version of this row wrongly said `minutes: 10` remained.)* |

### Minor (all fixed)
| # | How |
|---|---|
| M1 | The c1 chalk label prints plainly, with no colour and no warning. Meera: "Ten?!" |
| M2 | c2 shows the line first, then "Instructions like this are called code." |
| M3 | c2: "Even one short line of a label becomes all this. Now imagine giving every instruction this way." |
| M4 | The c3 Python card is staggered: line, then output, then tick, over about 6 s. |
| M5 | c3 shows one machine at a time with one tag each and a single shared output. The ticks glow in sequence, holding on the last. |
| M6 | Leela's glasses go on in c3-02, are lifted firmly for "the reason I care about most", and are lowered when she is satisfied. The tea is in a steel tumbler. |
| M7 | Kabir's lowercase "ok fine" is kept and documented in the bible as his rare quiet mode. |
| M8 | The c3 hook is now "Who reads her Python, and in what order?" |
| M9 | c4: "Running a program is also called executing it." |
| M10 | c4 uses ordinary Cut and Paste on the phone, with no line dragging. |
| M11 | c4: "Same as a label. Write it out of order, and it reads out of order." |
| M12 | w1: "You don't have to tell it whether something is a number or text." |
| M13 | w1 matches the printed label from the Drug line down. The welcome line gets a small smile. |
| M14 | The p1 slip reads "Make the screen show exactly". No pink slip has a capital "Print". |
| M15 | p2: "For now, start every line at the left edge." |
| M16 | e1 has the wrong-answer bug ("like the chalk computer's ten tablets"), and the BUG card includes "or give a wrong result". |
| M17 | In e1, Raj glances at a crossed-out entry in his register, then turns the card face down. In r2, the card is "still face down" at his register, seen through the glass door. |
| M18 | r2: "pharmacy uses it more and more." |
| M19 | r2: "like a hand of playing cards." |
| M20 | Exact exam words are now on the cards and tags: PORTABLE (cross-platform), the standard library ("COMES WITH PYTHON") box, safety signal, cheminformatics, and predicting drug properties (in the drug-design scene). |
| M21 | c1, Leela: "I learned that two summers ago, doing our stock sheet." The STOCK SHEET printout is on the wall. The bible is amended. |
| M22 | e1, Leela: "Nothing is broken. Let's read it. Like a prescription." p3 has Meera's echo. |
| M23 | Day 1 is a college holiday (c1-01). |
| M24 | The source and build script are in `video/series/tools/`, and `episodes_src.py` is canonical. Every script has a **Covers:** line, and the full checklist stays in `beats.md`. |
| M25 | r2-02 now carries the hint and the narration uses it. All blocks were re-run, and the e1 and p3 outputs are unchanged. |
| M26 | c3 opens with Raj reading Kabir's message over Meera's shoulder and tapping his card ("why a computer at all?"). The question now comes from the shop. |

The concrete rewrites R1–R10 in the review were used as written, or with the small edits noted above.

## Judgement notes
- **Bible §6.** I didn't edit it except to add the one-line superseded note (pointing to `video/series/style/`), with two exceptions:
  - **The retired tree name is removed from one colour name** ("… vermilion"). That was the only way to obey the founder's "never use that word anywhere" rule.
  - The naming rules moved out of §6 into a new §8, and no other §6 text changed.
- **e1 has no check in the lesson content.** en.json has no bite check for it.
  - A suggestion for the content owner, as an MCQ: "A program has a syntax error on line 2. What happens to line 1?"
  - The answer: "It never runs."
- **Red discipline.** Two picture beats used red outside Python output: the c3 safety-signal cluster and the e1 smudged-prescription inset. Both now use a white outline or a blink. Red appears only for Python errors.
- **Running time.** The chapter grew by e1 (3:34). c1–w1 alone come to 16:04. en.json now promises "Your first program, today" with `minutes: 40`, which the chapter fits.

## Lengths (Revision 1, timed at 120 wpm plus 0.4 s per beat plus pauses and holds)
| Bite | Episode | Spoken words | Est. running time |
|---|---|---|---|
| c1 | What is a program? | 330 | 3:16 |
| c2 | What is a programming language? | 315 | 3:04 |
| c3 | Why Python? | 359 | 3:26 |
| c4 | How does Python run a program? | 372 | 3:33 |
| w1 | Watch it run | 293 | 2:45 |
| e1 | When Python gets stuck | 379 | 3:34 |
| p1 | Say hello (practice setup) | 72 | 0:42 |
| p2 | Make a medicine label (practice setup) | 74 | 0:43 |
| p3 | Find the bug (practice setup) | 47 | 0:30 |
| r2 | Summary | 270 | 2:38 |
| | **Total** | **2,511** | **24:11** |

---

# Revision 2

Applies "Re-review 1" at the end of `REVIEW-1.md`. All edits went into `tools/episodes_src.py`, and the build regenerated the scripts and `episodes.json` ("all checks passed"). N5, the e1 check question, belongs to the coordinator and is skipped here.

| # | Status | How |
|---|---|---|
| N1 (Important) | Fixed | **c2-10** (the prescription line) shows three empty slots first. Sun, midday sun and moon icons fade in over them one by one, and only then do the doctor's digits 0-0-1 write in, small and in ink, with no glow, on the paper prescription only. **c2-11**, Leela: "Morning, afternoon, night. Only at night. No guessing." Her pencil touches each icon, and a tick lands under the moon. **c2-16** and **r2-06** (the code-line ghost and the notebook doodle) use the icons only, with no digits. The digits now appear nowhere near the code line, the ladder or a binary shot. Bible §4 (the shorthand row) and `beats.md` c2 now say so. |
| N2 | Fixed | Leela's glasses now alternate lift, lower, lift, lower across episodes. **c1:** c1-10's lowering is removed (she nods with her glasses still on), so the c1-07 lift is matched by the c1-19 lower. **c2-18:** she sets down her tea; she no longer reaches for her glasses. **c3:** c3-02 leaves the glasses on their chain, so c3-13's lift is the "this matters" beat, and c3-19 lowers them. **w1 and e1:** I found the same unmatched pattern in both. Each lift (w1-02, e1-03) now has a lower (w1-14, after the label match; e1-20, as she hands the phone back). |
| N3 | Fixed | **p1-03:** Kabir is still in the shop and doesn't text. At the end of the counter he wordlessly turns his phone round to Meera: a screenshot of his code, with "AGAIN??" typed across the top. The narration is unchanged. |
| N4 | Fixed | **e1-01:** "Meera's first run went perfectly. Kabir's did not." |
| N5 | Skipped | This is the coordinator's item to place in the bites file. |
| N6 | Fixed | The Revision 1 I9 row and its running-time note are corrected: en.json `minutes` is **40**. |

## Lengths (changed)
Only c2 changed: it went from 315 words and 3:04 to **318 words and 3:05**, because of Leela's added "Morning, afternoon, night." Every other episode is unchanged.

| | Spoken words | Est. running time |
|---|---|---|
| **Total** | **2,514** | **24:12** |

