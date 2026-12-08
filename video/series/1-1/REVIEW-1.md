> Names in this review were updated after the founder renamed the pharmacy (Campus Pharmacy) and the clerk (Raj).

# Review 1: Line by Line, chapter 1.1 (pilot scripts)

**Reviewer:** independent script review, before style frames and animation.
**Read:** `PILOT-BRIEF.md`, `story-bible.md`, `content/bp101t/1-1/en.json` (the syllabus truth; the path in the brief under `test-pathway/` does not exist, and the coordinator confirmed this one), `beats.md`, all nine scripts, `episodes.json`, `WRITER-REPORT.md`, the bite checks (`test-pathway/.superpowers/sdd/2026-12-07-l1-levels-and-bites/task-A6-report.md`, which matches `episodes.json`), and the app runner (`test-pathway/src/lib/pythonRunner.ts`).
**Scope, per the coordinator:** the founder has renamed the pharmacy to "Campus Pharmacy" and approved four of the writer's proposals: an errors bite before p3, a renamed label header, Amoxicillin three times a day, and restoring the app's "Did you mean" hint. This review raises no findings on the old name or on those four decisions. Where an approved change has a knock-on effect inside a script, it is noted once (M25). The character Raj has also been renamed Raj (same role and look), and the revision pass will apply that. This review still says "Raj", to match the current beat text. No finding is about the name itself; read "Raj" as Raj throughout.

## Verdict: ready after fixes

The bones are strong. Every code output is exactly right. The pickups and hooks chain cleanly. The amber bar, the Output strip and the cards give the series a real visual grammar. p3 Part A, c4's reorder demo, w1's label match and c1's chalk computer are the best teaching in the old or new material. Nine scripts do not need rewriting.

Two things must change before anything is drawn:
- **c2/c4:** the core analogy is wired to two different meanings.
- **c3:** this is the founder's own anti-pattern, a term-dump montage, in a new costume.

Several Important fixes are cheap, but they touch animation directions, so they need to land before style frames.

| Severity | Count |
|---|---|
| Critical | 2 |
| Important | 9 |
| Minor | 26 |

---

## 1. Findings, ranked

### Critical

**C1. The Raj "bridge" means programming language in c2 and interpreter in c4.**
- **Where:** `c2.md` c2-04, c2-05, c2-10; `c4.md` c4-10.
- **Problem:**
  - In c2, Raj translating becomes the picture for a programming language. Leela says "That is exactly your problem with the computer. Remember Raj in the middle." (c2-05). The narrator then calls the programming-language bridge "the same bridge we saw through Raj." (c2-10).
  - In c4, the same picture becomes the interpreter: "Remember Raj, standing in the middle, passing each sentence across? The interpreter does that for the computer." (c4-10).
  - The bible gives every motif one meaning, and says the Raj scene "becomes the picture for the interpreter".
  - These are the two most examined definitions in the lesson (short Q1 and Q2). A student who learns that Raj is a programming language and then that Raj is the interpreter will mix them up in the exam.
- **Fix:** keep the Raj scene in c2, but do not use it as the programming-language picture. Plant it for c4 instead.
  - c2-04 screen: bubbles pass *through* Raj one at a time, with no bridge of light around him.
  - c2-05 Leela: "Raj knows both languages. Hold on to that picture. Now, what does the computer speak?"
  - c2-10 narrator: "So people made new languages. Strict ones, that we can learn to write, and that a computer can be made to follow." Remove "the same bridge we saw through Raj".
  - The bridge planks are made of code. c4-10 then owns Raj as the interpreter, as the bible intends.
  - (Optional, stronger.) Picture a programming language as prescription shorthand, such as "1-0-1, after food": a strict notation that doctor and pharmacist both read the same way, with no guessing. It is a formal language a pharmacy student already knows. It would also make c2-13 "formal language" land without the brackets-in-slots abstraction.

**C2. c3 "Why Python?" is a term dump: one idea in name only, at the 4:00 ceiling before real pauses.**
- **Where:** `c3.md` c3-08…c3-22.
- **Problem:**
  - The check tests one thing ("reads almost like English, and it is free").
  - c3 names and carries about fifteen new terms: high-level, open source, library, NumPy, Pandas, Matplotlib, portable, Windows/macOS/Linux, community, object-oriented programming, pharmacokinetics, Cmax, Tmax, pharmacovigilance/ADR, computer-aided drug design, cheminformatics, machine learning, automation. It also carries a Guido and 1991 card and a C-versus-Python comparison.
  - c3-18…22 is a 54-second montage of five unrelated images, with about nine domain terms and no thread between them. That is the founder's complaint about lesson 5.1 ("switched between three unrelated datasets") in another form.
  - At 423 words, the 4:00 estimate leaves almost nothing for the bible's "real pause after every new name". With about fifteen names, recorded VO will run over 4:00 (rule 7).
- **Fix (keeps every exam point; cuts about 30–40 s and most of the cognitive load):**
  1. Turn the applications montage into **one medicine's life**, in the order a drug actually lives (rewrite in §6, R2). One continuous thread, the same molecule throughout, ending at the counter label. Each exam term stays as an on-screen tag. The narration says it once, inside the story.
  2. Replace the OOP drawer (see I7) with a callback to c1's glucometer. Make it 10 s, not 17.
  3. Cut c3-15 (community) to one line folded into c3-14 ("…on Windows, macOS and Linux. And millions of people use it, so help is never far."). The writer already names it as a safe cut.
  4. Make c3-09 a Meera line (see I1), not a fourth Leela aphorism.

  Target: 3:20–3:30.

### Important

**I1. The hero is silent for six episodes.**
- **Where:** c3, c4, w1, p1, p2, p3 (all beats).
- **Problem:**
  - Spoken-line counts by episode: c1 Meera 2, c2 Meera 3, then **c3 0, c4 0, w1 0, p1 0, p2 0, p3 0**, then r2 Meera 7.
  - The bible's Meera "asks 'Wait, so...?' questions", has "small bursts of delight ('I can read it.')", and "gets things wrong, then gets them right". None of that happens in the episodes where the learning happens. The narrator does it all.
  - This is the biggest drag on warmth and rewatchability. It also wastes Meera as the student's voice at exactly the points where a first-timer gets confused (c4-17, p3-13).
- **Fix:** add about six short lines (no new voice is needed):
  - c2-16: "Print… Drug: Paracetamol. Wait. I can read that." (replaces the flat payoff; see R6)
  - c3-09: Meera, comparing the two cards: "Six lines… or one."
  - c4-17: "Wait, so it reads the whole thing first?" (see I2)
  - w1-14: "It's a label. I can read every line." (Leela's line moves to a nod.)
  - p3-08: Meera reads the WHY line aloud to Kabir: "'weight' is not defined. Python doesn't know that word."
  - p2-03: Meera: "No sums in my head. Got it."

**I2. c4-17 (bytecode) packs four new terms into 23 s, contradicts the episode's own picture, and p3 then builds core reasoning on it.**
- **Where:** `c4.md` c4-10, c4-17, c4-18; `p3.md` c3-13.
- **Problem:**
  - The four terms are source code, bytecode, Python Virtual Machine and statement. "Statement" is spoken but never explained in narration.
  - c4-10 says the interpreter "takes each line of your code, and turns it into something the machine can act on". c4-17 then says "Before running it, Python quickly turns the whole program into… bytecode." A careful student now has two incompatible pictures: line by line, or all at once.
  - "For everything else, keep the simple picture" (c4-18) admits the clash.
  - p3-13 then explains syntax errors with the exam-only picture ("it reads the whole thing first, to turn it into bytecode"). The bible says EXAM NOTE stickies are "never for core ideas".
- **Fix:**
  - c4-10: "…It takes your code and gets each line carried out, one at a time." Drop "turns it into something the machine can act on".
  - Rewrite c4-17 as an exchange (R3 in §6). The interpreter *checks* the whole program first, then *runs* it one line at a time.
  - p3-13: "Before running anything, Python checks the whole program, top to bottom. A broken bracket means it can't even begin." Keep the bytecode-fold visual as a silent callback.

**I3. In w1 the amber bar lands on the comment, though the hook promised Python "won't even look at" it.**
- **Where:** `w1.md` w1-03, w1-04; hook c4-20.
- **Problem:**
  - The amber bar is "the line Python is running right now" (bible §4). w1-03 has it land on line 1: "The amber bar lands on line 1."
  - w1-04 then has it "glide over line 1 without stopping". On screen, the bar stopping on the comment teaches the opposite of the word "skips".
  - It also breaks the c4-20 promise: "one line, Python won't even look at."
- **Fix:**
  - w1-03 screen: on Run, the bar appears above line 1 and glides past the greyed comment with **no tick and no pause**. It lands on line 2 only at w1-05. The hash sign glows while the bar passes.
  - Narration: "Meera presses Run. The first line begins with a hash sign. Watch the amber bar. It doesn't even stop."

**I4. p1 and p2 show red tracebacks before the series has taught what an error is.**
- **Where:** `p1.md` p1-03 (SyntaxError); `p2.md` p2-05 (IndentationError). Error, syntax and the WHERE/WHY reading are taught later, in p3 Part A (the approved e1 bite before p3).
- **Problem:**
  - A zero-background student's first two red messages have File/line/caret lines and the words `SyntaxError` and `IndentationError` on screen, with no frame (rule 5: no term the student hasn't met).
  - Red output is also introduced in a 9-second warning beat, not where the series means to introduce it.
- **Fix (compatible with the approved e1 placement):**
  - In both warnings, show the red strip but **dim everything except the last line, enlarged**.
  - Add one framing line before the cause. p1-03: "He got a red message. Red means Python stopped." Keep p1-04.
  - p2-05: use the same treatment. Then e1/p3-08's WHERE/WHY moment becomes a payoff ("Remember Kabir's red message? Here's how to read all of it.").

**I5. Exam feature 2's "which makes testing and debugging easy" is taught nowhere.**
- **Where:** coverage of `exam.long[0]` feature 2. The writer's checklist marks it ✔ ("debugging by reading line by line in p3-16"), but the link between interpreted and easy testing and debugging is never stated.
- **Fix:** in p3-16, or in the new e1 bite, after "debugging": "And because Python runs one line at a time, it stops at the exact line that's wrong. That's why an interpreted language is easy to test and debug." (One idea per sentence; no numbers.)

**I6. The daily-dose logic (strength × times a day) is never spoken.**
- **Where:** `c4.md` c4-05…08; `w1.md` w1-11, w1-12; `p2.md` p2-03.
- **Problem:**
  - The lesson's payoff is that Python calculates the daily dose. w1-12 says "Python works out the strength times three first." It never says *why* three, and the "three times a day" from c1/c4 is not linked.
  - p2 then asks students to let Python work out a daily dose ("No sums in your head") without anyone having said what a daily dose is made of.
  - With the approved change to three times a day, the p2 sum is now `250 * 3`, which makes the link even more direct.
- **Fix:**
  - w1-11: "The last line has a small sum. The star sign means multiply."
  - w1-12: "One tablet's strength. Three times a day. Python works out the total first, and only then prints it."
  - Screen: the "3 times a day" line from c4's prescription ghosts in beside `3`.

**I7. The OOP "labelled drawer" (c3-16) takes the picture the bible reserves for variables in 1.3.**
- **Where:** `c3.md` c3-16; `story-bible.md` §7 1.3 ("Leela's labelled drawers… labelled boxes").
- **Problem:** the motif rule is one meaning per object. In 1.3, students will see drawers again and recall "object-oriented programming", the wrong concept, in the very next term they learn.
- **Fix:** use c1's glucometer. "One more, for your exam. Remember the glucometer? It keeps its own readings, and has its own buttons to act on them. In Python, a thing can keep its details and its actions together, like that. That's called object-oriented programming." Screen: the glucometer from c1-19, with a details card (readings) and an actions card (measure, show average).

**I8. c3 gives Meera a laptop, but r2's teaser is Leela giving her one.**
- **Where:** `c3.md` c3-14 screen ("the pharmacy's old desktop, Meera's laptop, a sleek office machine"); `r2.md` r2-17 and the continuity log ("Leela has given Meera the old laptop").
- **Fix:** c3-14 screen: "the pharmacy's old desktop, a classmate's laptop, a sleek office machine." Meera has only her phone until r2-17.

**I9. The lesson promises "Your first program, in 10 minutes"; the videos reach the first task at about 16 minutes.**
- **Where:** `en.json` `hook.title` and `minutes: 10`, against the episode lengths. c1 to w1 add up to 15:56 before p1. The chapter runs about 23 minutes, plus the approved e1 bite.
- **Problem:** the first thing the student reads is a timing promise the series breaks. That undercuts trust in the premium pilot.
- **Fix (content owner or founder):** retitle the hook ("Your first program, today") and update `minutes`. C2's trims recover only about 35 s, so the copy has to change.

### Minor

| # | File · beat | Problem | Fix |
|---|---|---|---|
| M1 | c1 · c1-17 | The chalk label "Take 10 tablets" prints "with a red glow". Red is reserved for Python errors (bible §4), and the glow implies the computer flagged it, which contradicts "the computer won't stop you". | No colour. It prints cheerfully and plainly. Meera gasps. Leela's wince is the only alarm. |
| M2 | c2 · c2-12 | Rule 5: "code" is named before the line appears ("…are called code. Here's one line of it."). | Show the line first: "Here's one line, written in a programming language. Instructions like this are called code." |
| M3 | c2 · c2-08 | The binary is the stored *text* "Drug: Paracetamol". "Now imagine writing a whole program like this" implies that programs are ASCII text in binary. | "Even one short line of a label becomes all this. Now imagine giving every instruction this way." |
| M4 | c3 · c3-07 | A 3-second beat holds five animations: the line appears, runs, output, the C card dims, a tick. This breaks "one thing moves at a time". | Make it about 6 s, and stagger: line, output, then the tick. |
| M5 | c3 · c3-14, c3-23 | Over the three-text-element limit. c3-14 has three computers × (OS tag + output) + a card. c3-23 has five ticks. | c3-14: one machine at a time, one tag each, and a single shared output. c3-23: the ticks glow in sequence; hold on the last. |
| M6 | c2-18 → c3-02, c3-17 | c2-18 ends with Leela "reaches for her glasses", but c3 never shows them on. In c3-17 she "takes off her glasses" for "the reason I care about most", which is the opposite of the gesture grammar (lift = matters). Also, c3-26 has "a cup of tea" instead of the steel tumbler. | c3-02: glasses go on. c3-17: she lifts them firmly onto her nose. c3-23: she lowers them (satisfied). Make it a steel tumbler. |
| M7 | c3 · c3-24 | Kabir replies "ok fine" in lowercase. The bible says Kabir writes in CAPITALS. | Either "OK FINE" or note in the bible that lowercase is his rare deflated mode. Lowercase is funnier, so document it. |
| M8 | c3-25 / c4-01 | The hook asks "how does a line of Python ever get carried out?" (the translation question). c4's idea and check are about *order*. The answer arrives only in c4-10. | c3-25: "One question still bothers Meera. Who actually reads her line of Python, and in what order?" |
| M9 | c4 · c4-12 | "Pressing Run is also called executing the program." Executing means running, not pressing. | "Running a program is also called executing it." |
| M10 | c4 · c4-13 | Meera "long-presses line 3 and drags it". The app's code editor doesn't drag lines, and students will try it. | Show a cut-and-paste of the line, or stage it on Leela's slate as an "imagine". |
| M11 | c4 · c4-16 | "Change the order, and you change the meaning." This overclaims: the reordered label means the same thing, just in a different order. | "Same as a label. Write it out of order, and it reads out of order." |
| M12 | w1 · w1-10 | "You **never** have to tell it what kind of value something is". "Never" is too strong, and "value" is a term not yet met. | "You don't have to tell it whether something is a number or text." |
| M13 | w1 · w1-14 | A real pharmacy label "matches line for line" with the output, including "Welcome to Campus Champ!". A label printer wouldn't print that. | Match from the Drug line down. The welcome line gets a small smile instead. |
| M14 | p1 · p1-01 | The pink slip reads "TASK 1 · Print exactly:" with a capital P, which is the exact bug of task 3, put in front of beginners. | "TASK 1 · Make the screen show exactly:" (matches the app's wording, "prints exactly"). |
| M15 | p2 · p2-06 | The lesson's fix says "Start each line at the left edge **(for now)**". The script says "Start every line at the left edge." That will be contradicted in Unit II (indented blocks). | "For now, start every line at the left edge. Over to you." |
| M16 | p3 · p3-16 | The glossary's bug is "makes it stop **or give the wrong result**". The script covers only "a mistake in code". | Add a beat: "Or worse, it runs and gives the wrong answer, like the chalk computer's ten tablets." This links back to c1-17. |
| M17 | p3-17 → r2-16 | Raj turns the card face down in p3-17. In r2-16 he looks "at his register card, NO ERRORS SINCE 1998", which can't be visible. His motive in p3-17 is also unclear. | r2-16: "…then at his register card, still face down." p3-17: before turning the card, Raj glances at a crossed-out entry on today's register page. The joke lands, and it says why. |
| M18 | r2 · r2-07 | "pharmacy uses it everywhere" overclaims the lesson's "widely used". | "…and pharmacy uses it more and more." |
| M19 | r2 · r2-12 | The cards fan out "like pink slips". Pink slips mean practice tasks (one meaning per motif). | "…fan out in Meera's hand like a hand of cards." |
| M20 | c3 · c3-13, c3-14, c3-20, c3-21 | Some exam wording is never spoken: "cross-platform" (feature 5), "standard library" alongside third-party (feature 6), "safety signals" (app 3), "cheminformatics" (tag only), "predicting drug properties" (app 4). | Put the exact exam words on cards and tags. "Portable" card: "PORTABLE (cross-platform)". Library shelf: a "comes with Python" box beside the add-on boxes. Fold "safety signal" and "cheminformatics" into the R2 rewrite. |
| M21 | bible vs p1, p2, p3 | The bible says Leela "is not a programmer", yet she diagnoses curly quotes, indentation errors and tracebacks. Viewers will wonder how. | Give her one line in c1 or c2 ("I learned it two summers ago, for the stock sheet."), or amend the bible. |
| M22 | all | Leela's recurring line "Read it like a prescription." is never said verbatim (w1-02 is close). | p3-03: "Nothing is broken. Let's read it. Like a prescription." |
| M23 | c1–c4 | Day 1 is a full weekday, dawn to dusk. The bible says Meera helps "evenings and weekends". | Make day 1 a college holiday (one word in c1-01: "…a college holiday, and her first day…"), or adjust the bible. |
| M24 | process / rule 9 | Rule 9 says each script carries a coverage checklist. It lives only in beats.md. The shared source and build script for the .md and JSON are in the writer's scratchpad, so edits to the .md will drift from episodes.json. | Commit the source and build script, and name one file as canonical. Add a short "Covers:" line to each script header. |
| M25 | r2 · r2-02 (knock-on of an approved change) | Once the runner prints Python's hint, the r2-02 output becomes `NameError: name 'Print' is not defined. Did you mean: 'print'?`. I checked under Python 3.14.6: p3-06 (`weight`) and p3-10 (`Paracetamol`) get no hint, so they are unchanged. | Update the r2-02 output. Let the narration use it: "Python even suggests the fix." Re-run all blocks after the runner change. |
| M26 | c3 · c3-01…05 (rule 2) | c3's "problem" is a text message, not a pharmacy moment, and c4's is observation only. Both are acceptable, but they are the weakest problem-first openings. | c3: Raj scoffs (taps his card) as Meera reads Kabir's message, so the "why learn this at all?" question comes from the shop. |

---

## 2. (A) Syllabus coverage, built from en.json

Legend: ✔ taught on screen and in narration · ◐ partly · ✘ missing.

### learn
| Item | Where | |
|---|---|---|
| What a program and a programming language are | c1-15, c2-11 | ✔ |
| Why Python is the language pharmacy students learn | c3 | ✔ |
| How Python runs a program, line by line, top to bottom | c4-06…08, c4-18; w1; r2-09 | ✔ |

### explanation
| Item | Where | |
|---|---|---|
| Prescription = clear instructions in order; the patient follows step by step | c1-08, c1-09 | ✔ |
| Quote "Take 1 tablet of Paracetamol 500 mg, three times a day, after food" | c1-08 (as three lines) | ✔ |
| A program is the same idea, for a computer, followed exactly | c1-14, c1-15, c1-16 | ✔ |
| Computers do not understand English | c1-22, c2-06 | ✔ |
| A programming language is understood by humans and computers; we write in it, the computer carries it out | c2-10, c2-11 (see C1) | ✔ |
| Examples: C, Java, JavaScript, Python | c2-14, c2-16 | ✔ |
| Guido van Rossum; first released 1991 | c3-03 | ✔ |
| One of the most popular languages; chosen for the syllabus | c3-05 | ✔ |
| Reads almost like English, easy for beginners | c3-06, c3-07, c3-09 | ✔ |
| Free for everyone | c3-10 | ✔ |
| Ready-made toolkits (libraries) for data, graphs, science | c3-12, c3-13 | ✔ |
| Used in pharmacy: trial data, concentration curves, ADR reports, drug design | c3-18…21 | ✔ |
| The pharmacist reads line 1, then the next, in order, and acts on each | c4-03 | ✔ |
| Interpreter reads code and runs it one line at a time, top to bottom (callout) | c4-09 (card), c4-18 | ✔ |

### walkthrough (first_program.py)
| Item | Where | |
|---|---|---|
| Intro and step 1: one line at a time, top to bottom | w1-01, w1-03 | ✔ |
| Line 1: hash = comment, a note for humans, skipped | w1-03, w1-04 (see I3) | ✔ |
| Line 2: print shows on screen; quoted words shown exactly | w1-05, w1-06 | ✔ |
| Line 3: each print starts on a new line | w1-07 | ✔ |
| Line 4: three comma-separated items, with spaces between | w1-08 | ✔ |
| Line 5: calculated first, then printed; star = multiply | w1-11, w1-12 (see I6) | ✔ |
| Closing: four instructions in order | w1-13 | ✔ |
| keyTerms: Comment, print(), String, * | cards in w1-04, 05, 06, 11 | ✔ |
| Exact output | w1 (verified) | ✔ |

### errors
| Item | Where | |
|---|---|---|
| Intro: mistakes are normal; Python tells you where it got stuck | p3-03, p3-08, p3-17 | ✔ |
| Example 1: NameError `weight`; line 1 runs, line 3 never runs; like a pharmacist stopping | p3-04…07 | ✔ |
| Example 2: missing bracket; nothing prints; whole program checked first; syntax error | p3-11…14 | ✔ |
| Callout: syntax = grammar rules | p3-14 | ✔ |

### mistakes
| Item | Where | |
|---|---|---|
| `Print` → NameError; case-sensitive; use lowercase | r2-01…03 (after the task, by design) | ✔ |
| Curly quotes → SyntaxError invalid character; type straight quotes | p1-03, p1-04 | ✔ |
| Leading spaces → IndentationError; start at the left edge **(for now)** | p2-05, p2-06 | ◐ ("for now" dropped, M15) |
| Missing quotes `print(Paracetamol)` → NameError; put text in quotes | p3-10 | ✔ |

### glossary (16)
| Term | Shown → named | |
|---|---|---|
| Program | c1-14 → c1-15 | ✔ |
| Code | c2-12 (named before shown, M2) | ◐ |
| Programming language | c2-10 → c2-11 | ✔ |
| Run / execute | c4-06 → c4-12 | ✔ |
| Interpreter | c4-06…08 → c4-09 | ✔ |
| Library | c3-12 → c3-13 | ✔ |
| print() | w1-05 (output first, then named) | ✔ |
| Output | c4-06 → c4-12 | ✔ |
| String | w1-06 | ✔ |
| Comment | w1-03 → w1-04 | ✔ |
| Error | p3-06 → p3-08 | ✔ |
| Syntax | p3-14 | ✔ |
| Syntax error | p3-12 → p3-14 | ✔ |
| Bug ("stop **or give the wrong result**") | p3-16 | ◐ (M16) |
| Debugging | p3-16 | ✔ |
| Case-sensitive | r2-02 → r2-03 | ✔ |

### exam answer points
| Point | Where | |
|---|---|---|
| Program: instructions, in order, **to perform a task** | c1-15 | ✔ |
| Programming language: a **formal language** both understand | c2-11, c2-13 | ✔ |
| Interpreter reads **source code**, executes **statement by statement**; **interpreted language** | c4-09, c4-11, c4-17 | ✔ (dense, I2) |
| F1 simple, readable, close to English | c3-06…09 | ✔ |
| F2 interpreted… **makes testing and debugging easy**; bytecode → PVM | c4-11, c4-17 | ◐ (**testing/debugging ✘**, I5) |
| F3 high-level, no memory or hardware management | c3-08 | ✔ |
| F4 free and open source (use, share, modify) | c3-10, c3-11 | ✔ |
| F5 portable / **cross-platform** (Windows, macOS, Linux) | c3-14 | ◐ (word "cross-platform" missing, M20) |
| F6 large **standard** and third-party libraries (NumPy, Pandas, Matplotlib) | c3-13 | ◐ (standard library not distinguished, M20) |
| F7 dynamically typed | w1-09, w1-10 | ✔ |
| F8 object-oriented programming; large active community | c3-16, c3-15 | ✔ (picture conflict, I7) |
| A1 clinical trial data, cleaning and summarising | c3-18 | ✔ |
| A2 pharmacokinetics, Cmax, Tmax, concentration–time curves | c3-19 | ✔ |
| A3 pharmacovigilance, ADR reports, **safety signals** | c3-20 | ◐ (M20) |
| A4 CADD and **cheminformatics**, **predicting drug properties** | c3-21 | ◐ (tag only, M20) |
| A5 automation: reports, labels, dosage calculations | c3-22; lived in w1, p2 | ✔ |
| A6 machine learning and AI | c3-21 | ✔ |

### tasks, quiz, summary
| Item | Where | |
|---|---|---|
| t1 Say hello | p1 (no solution shown) | ✔ |
| t2 Medicine label (calculated dose) | p2 (no solution shown) | ✔ |
| t3 Find the bug | p3 Part B (starter not run) | ✔ |
| Quiz 1–5 | c3-03; c4/w1/r2-09; w1-05/06 and r2-03; w1-04 and r2-11; w1-08/12 | ✔ |
| Summary bullets 1–5 | r2-05…14 | ✔ |

**Summary:** nothing is wholly missing except the "easy testing and debugging" half of exam feature 2 (I5). Seven items are partial (◐), all of them one-line fixes.

---

## 3. (B) The ten rules, per episode

| Rule | c1 | c2 | c3 | c4 | w1 | p1 | p2 | p3 | r2 |
|---|---|---|---|---|---|---|---|---|---|
| 1 One idea = the check | P | P | **F** (C2) | P (I2) | P | P | P | P | P |
| 2 Problem → picture → name → code → payoff | P | P | ◐ (M26) | ◐ | P | n/a | n/a | P | n/a |
| 3 No symbol-by-symbol code | P | P | P | P | P | P | P | P | P |
| 4 ≤ 1 number per sentence | P | P | P | P | P (I6) | P | P | P | P |
| 5 Shown before named; no unmet term | P | ◐ (M2) | ◐ (M20) | ◐ ("statement", I2) | P (M12) | **F** (I4) | **F** (I4) | P | P |
| 6 Pickup and hook | P | P | ◐ (M8) | P | P | P | P | P | P |
| 7 Length | P 3:04 | P 2:50 | ◐ 4:00, will overrun | P 3:15 | P 2:47 | P 0:40 | P 0:44 | (approved split) | P 2:34 |
| 8 Rewatchable, payoff | P | ◐ (flat payoff, R6) | P | P | P | P | P | P | P |
| 9 Coverage | ◐ checklist only in beats.md (M24); F2 gap (I5) | | | | | | | | |
| 10 Copy and medical | P | P | P | P | P | P | P | P | P |

Evidence for each fail or partial:
- **c3 R1:** "One more, for your exam… object-oriented programming." (c3-16) and the c3-18…22 montage. About fifteen terms against a two-point check.
- **c3 R7:** 423 words "about 4:00 with pauses", with about fifteen required name-pauses.
- **c4 R5:** "carries it out, one statement at a time" (c4-17). "Statement" is defined only on the sticky.
- **p1 R5:** `SyntaxError: invalid character '“' (U+201C)` on screen at p1-03, before error or syntax is met.
- **p2 R5:** `IndentationError: unexpected indent` at p2-05, the same problem.
- **c2 R5:** "Instructions written in a programming language are called code. Here's one line of it." (c2-12).
- **c2 R8:** "And one of them sits very close to us. It's the one on your syllabus. Python." (c2-16). This is a box rising; it needs a human payoff (R6).
- **c3 R6:** the c3-25 hook ("how does a line of Python ever get carried out?") is answered in c4-10 only, not by c4's idea.
- **R3 passes everywhere:** symbols are named once, as things ("a hash sign", "the star sign"), never read as code.
- **R4:** my sentence scan found no sentence with two quantities. The five flags are single quantities in several words ("five hundred"), or "first" plus a year.

---

## 4. (C) Comprehension, one viewing, zero background

| Episode | Verdict | Where a first-timer trips |
|---|---|---|
| c1 | **Yes.** The best opener in the course. | None of substance. The chalk computer (c1-12…14) is exactly the "picture before jargon" the founder asked for. |
| c2 | Mostly | The Raj/bridge double meaning (C1). The binary wall (c2-08) is great, but its line implies programs are stored text (M3). "Formal language" (c2-13) is abstract; the 1-0-1 shorthand would ground it. |
| c3 | **No.** It will be watched, not understood. | Fifteen names. The montage jumps ward → graph → reports → molecules → counter with no thread. OOP arrives from nowhere (C2, I7). |
| c4 | Yes, until c4-17 | c4-17 says "the whole program first" right after "one line at a time" (I2). |
| w1 | Yes | The bar stopping on the comment (I3). "The strength times three": why three? (I6). |
| p1 | Yes | The red traceback is unexplained (I4). "Print exactly" on the slip (M14). |
| p2 | Yes | The red traceback is unexplained (I4). |
| p3 | **Yes.** The strongest teaching episode. | p3-13's bytecode reasoning (I2). |
| r2 | Yes | None. |

Lines carrying two numbers: none. Code read symbol by symbol: none. Jumps: c3-15 → c3-16 (community → OOP) and c4-16 → c4-17 (reorder → bytecode). Both are fixed above.

---

## 5. (D) Continuity

**The chain works.** Every pickup quotes the previous hook:
- the blinking cursor (c1 → c2)
- Kabir's text (c2 → c3)
- off and on (c3 → c4)
- "a longer program" and the skipped line (c4 → w1)
- the pink slip (w1 → p1)
- "hello works" (p1 → p2)
- "label printed" (p2 → p3)
- "Meera found it" (p3 → r2)

Recurring objects return with meaning: the prescription (c1 → c4 → p3), the ladder (c2 → c3), the bytecode fold (c4 → p3), the amber glow passing from Leela's finger to Meera's (c4-18). The day 1 / day 2 timeline holds ("Tomorrow" in c4-20, "Only yesterday morning" in r2-15).

**Contradictions and drift:**
- Raj/bridge meaning (C1).
- Drawer motif collides with 1.3 (I7).
- Meera's laptop (I8).
- Face-down card still read (M17).
- Glasses gesture inverted (M6).
- Kabir lowercase (M7).
- Red glow outside errors (M1).
- Pink-slip simile (M19).
- Leela's programming knowledge versus the bible (M21).
- Weekday versus "evenings and weekends" (M23).

**Cast against the bible:**
- **Leela:** looks ✔, three-beat lines ✔ (c4-04, c3-09), "Never make them guess" ✔ (c1-07), "Read it like a prescription" ✘ (M22), glasses partly right (M6).
- **Meera:** looks ✔, notebook ✔, but no "Wait, so…?", no "I can read it", and almost no voice (I1).
- **Kabir:** capitals ✔, arm's-length phone ✔ (p3-02), look ✔.
- **Raj:** non-speaking ✔, card gag ✔, translation scene ✔.
- **Goli:** stays on the step and at the door, never inside ✔. Grace notes only ✔.

---

## 6. (E) Correctness

**Code.** I re-ran every code block in a replica of the app harness: `compile(..., 'program.py')`, frames filtered to program.py, `format_exception_only`. I ran it under **Python 3.14.6** and 3.13; the output is identical on both. **Every revealed output matches the scripts character for character**, including the two-space-indented SyntaxError and IndentationError blocks, the carets, and the absence of a "Did you mean" hint in the current runner.

Blocks checked: c2/c3 one-liner; c4 forward and reordered; w1; p1 curly quotes; p2 indent; p3 NameError, no-quotes, missing bracket, fixed; r2 `Print` and fixed; plus the t2 solution and quiz 5.

Other checks:
- The c3 C program compiles with gcc `-Wall` and prints `Drug: Paracetamol`.
- The c2-08 binary is exact 8-bit ASCII for "Drug: Paracetamol" (17 bytes).

**Python facts.**
- Correct: Guido van Rossum, 1991; named after a comedy show; open source; portable; the bytecode and PVM statement; a syntax error means nothing runs (a compile-time error).
- Imprecise: c4-12, "Pressing Run is also called executing" (M9); w1-10, "never have to" (M12); c4-10 against c4-17 (I2); the c2-08 framing (M3).

**Pharmacy facts.**
- Paracetamol 500 mg, one tablet three times a day after food: 1.5 g a day, realistic.
- "10 tablets" is shown as a dangerous slip and wiped (good, apart from the red glow, M1).
- ORS sold without a prescription: correct.
- The pharmacist phones the doctor at an unclear line (p3-04): correct practice.
- Cmax as the peak and Tmax as the time to reach it: correct.
- Amoxicillin: out of scope (approved change).

**Could mislead:** C1 (two meanings for one picture), I3 (the bar on the comment), I2 (whole program against line by line).

---

## 7. (F) Quality and rewrites

**Flat or preachy beats:**
- c3-18…22: a "In X, to Y." list, repeated five times.
- c3-15: generic community fireflies.
- c3-16: "One more, for your exam."
- c4-17: a lecture.
- c2-16: the payoff is a box.
- w1-10: "Exam note." interrupts the walkthrough's rhythm.
- c3-23: "It's a pharmacy skill." This is fine, but better from Leela.

**Most rewatchable:**
- c1-11: "She could ask you. That machine can't."
- c2-09: "No. Absolutely not." with Goli's yawn.
- c3-04: the snake nudged off.
- c3-24: Kabir's typing dots, then "ok fine".
- c4-18/19: the glow under Meera's finger.
- w1-14: the label match.
- p3-02: the phone at arm's length.
- r2-16: "Even Raj looks impressed. Almost."

### Concrete rewrites (the worst lines)

**R1. c2-05 and c2-10 (C1).**
- Leela: "Raj knows both languages. Hold on to that picture. Now, what does the computer speak?"
- Narrator, c2-10: "So people made new languages. Strict ones, that we can learn to write, and that a computer can be made to follow."

**R2. c3-18…22, the montage as one medicine's life (C2).**
- "Now follow one medicine through its whole life."
- "Before it exists, it's designed on a computer. Machine learning guesses which molecules might work." (tags: Computer-aided drug design · cheminformatics · Machine learning and AI)
- "Then a clinical trial. Python cleans and sums up the data from every patient." (tag: Clinical trial data)
- "Inside the body, Python plots its level rising, peaking and falling. The peak is C max. The time to reach it is T max." (tag: Pharmacokinetics)
- "Once it's sold, reports of side effects arrive. Python helps spot a safety signal early." (tag: Pharmacovigilance · ADR reports)
- "And at the very end, right here at the counter, Python prints its label." (tag: Automation)
- Visual: the same small molecule glyph travels through every scene and ends as the label's drug name.

**R3. c4-17 (I2, I1).**
- Narrator: "One detail for your exam. The code you write is called source code."
- Meera: "Wait, so does it read the whole thing first?"
- Leela: "It checks the whole thing first. Then it runs it, one line at a time."
- Narrator: "Inside, Python packs your program into a compact form called bytecode. A part called the Python Virtual Machine carries it out, one statement, one instruction, at a time."

**R4. w1-03 (I3).** "Meera presses Run. The first line begins with a hash sign. Watch the amber bar. It doesn't even stop."

**R5. w1-12 (I6).** "One tablet's strength. Three times a day. Python works out the total first, and only then prints it."

**R6. c2-16 (I1, flat payoff).**
- Meera, squinting at the code line: "Print… Drug: Paracetamol. Wait. I can read that."
- Narrator: "That's Python. The one on your syllabus." (Then the box rises with the chime.)

**R7. c3-16 (I7).** "One more, for your exam. Remember the glucometer? It keeps its own readings, and has its own buttons to act on them. In Python, a thing can keep its details and its actions together, like that. That's called object-oriented programming."

**R8. p3-16 addition (I5, M16).**
- "Sometimes a bug doesn't stop the program at all. It just gives a wrong answer, like the chalk computer's ten tablets."
- "But when Python does stop, it points at the exact line. That's why an interpreted language is easy to test and debug."

**R9. p1-03 (I4).** "Kabir has already tried. He copied a line from the class group chat, and got a red message. Red means Python stopped."

**R10. c4-12 (M9).** "Running a program is also called executing it. And whatever it shows on the screen is called the output."

---

## 8. (G) Copy rules

| Rule | Result |
|---|---|
| No real town names; never the founder's home town | ✔ Searched all scripts, beats, bible and report: no hits. "Our country" (c2-14) and real Tamil script (c2-02, language unnamed) are not place names. |
| No real pharmacy, hospital or brand names | ✔ Generic drugs only (Paracetamol, Amoxicillin, ORS). Unbranded makers (c3-12). Syllabus facts (NumPy, Pandas, Matplotlib, Windows, macOS, Linux, C, Java, JavaScript, Guido van Rossum) are allowed by the bible. Chat apps and word processors are never named ("the class group chat", "documents"). |
| Never "donation" | ✔ No hits. |
| No PCI or university approval claims | ✔ None. |
| No "Pharmacist" certificate claims | ✔ "Pharmacist" appears only as Leela's job, and in t1's own expected output ("a future pharmacist"), which is aspiration, not a credential. |
| No "coming soon" or timing promises | ✔ r2-17 has a chapter card with no date. The only timing promise is the lesson's "10 minutes" (I9). |
| No live AI | ✔ "Machine learning and AI" appears only as a pharmacy application. |

---

## 9. (H) The writer's judgement calls

| # | Call | Verdict |
|---|---|---|
| 1 | Errors live in p3 (Part A plus a practice setup). | **Agree** that errors need their own episode (now approved as e1 before p3). One remaining gap: p1 and p2 still show red tracebacks before e1 (I4). |
| 2 | Case-sensitivity is named in r2, not before p3. | **Agree.** Naming it would hand over t3's fix. Strengthen p3-09 with the method, not the answer: "Look at the word it names. Compare it, letter by letter, with a word you know works." |
| 3 | Other mistakes go in the practice setups, with different examples. | **Agree.** Curly quotes in p1 are a perfect fit, and the examples never leak a solution. Add "for now" in p2 (M15). |
| 4 | Exam-only facts on EXAM NOTE stickies, one per episode. | **Partly agree.** The device and the limit are right. But the OOP picture collides with 1.3 (I7), c4-17 is too dense and contradicts its own episode (I2), and p3-13 turns an exam-only fact into core reasoning, against the bible. |
| 5 | Syllabus facts named; story world fictional. | **Agree.** This is applied consistently (§8). |
| 6 | Campus Champ exists in the story. | **Agree** for the welcome line and the app. The label-header question is settled by the founder. |
| 7 | Only three voices. | **Agree** on cost. **Disagree with the execution:** one of the three voices is the hero, and she is nearly unused from c3 to p3 (I1). |
| 8 | Numbers as short sentences and sums in words. | **Agree.** My scan confirms it. But "the strength times three" lost the *why* (I6). |
| 9 | The c2 customer buys ORS. | **Agree.** It's OTC, plausible, and kind. |

### The writer's claims, checked
- **Outputs character for character:** ✔ verified (3.14.6).
- **C program compiles:** ✔.
- **Binary is exact ASCII:** ✔.
- **Word counts and timings:** ✔ episodes.json and the .md files agree beat for beat. The word counts match my count exactly, and the beat timings are contiguous.
- **Coverage checklist "every item ✔":** overstated. F2 testing and debugging is ✘ (I5), and seven items are partial (§2).
- **Content-owner notes 2, 3 and 6:** valid. The curly-quote text is truncated in en.json, the error outputs omit tracebacks, and the exam-only terms are thin.

---

# Re-review 1 (Revision 1)

**Scope:** a scoped re-review. It checks each REVIEW-1 finding against the regenerated scripts, checks the founder's changes, and flags only problems the revision itself introduced.

**Read:** WRITER-REPORT.md "Revision 1" (treated as claims), c1 c2 c3 c4 w1 e1 p1 p2 p3 r2, episodes.json, story-bible.md, `tools/README.md`, en.json and the app runner.

**Not run:** `tools/build.py`. It regenerates the scripts, and this review may not edit them. Every check below used my own independent harness.

## Verdict: needs another pass (a short, script-only one)

- All 37 REVIEW-1 findings are fixed. I checked each in the text, not from the writer's table.
- Every founder change is applied correctly, and every output is exact.
- The revision introduces **one new Important issue**. c2 now teaches the computer's 0 and 1, then shows a prescription's "0-0-1" ten seconds later. That is a two-beat fix in c2 (N1).
- It also introduces five Minor issues.
- Fix N1 and the episodes are ready to animate. No episode needs rewriting.

| | Count |
|---|---|
| Fixed ✅ | 37 of 37 (Critical 2, Important 9, Minor 26) |
| Not fixed ❌ | 0 |
| Partly ⚠️ | 0 |
| New issues | 6 (Critical 0 · Important 1 · Minor 5) |

## Verification

**Outputs.** All 20 on-screen outputs in episodes.json were re-run under Python 3.14.6. The harness copies the app runner as it now stands (`pythonRunner.ts:147`, which uses `TracebackException(type(e), e, e.__traceback__).format_exception_only()`), with frames filtered to `program.py`. Result: **20 of 20 match, character for character, 0 mismatches.**
- r2-02 now ends `NameError: name 'Print' is not defined. Did you mean: 'print'?`.
- e1-06 (`weight`) and e1-11 (`Paracetamol`) correctly get no hint.

**episodes.json against the .md files.** Every spoken line and beat id is in its .md file. Word counts match my count exactly. Beat timings are contiguous. The total is 24:11.

**Numbers.** No spoken sentence carries two numbers. The only flags are single quantities spoken in several words ("five hundred", "two hundred and fifty").

**Cross-episode references.** "Episode 1/3/4/5/6" callouts in c1-17, c1-20, c2-01, c2-05, c2-18, c3-08, c3-12, w1-12, e1-14, e1-18, p1 and r2 all point to the right episode under the new numbering.

## Founder changes

| Change | Status | Evidence |
|---|---|---|
| Campus Pharmacy at the college gate, under a neem | ✅ | c1-01 (gate, iron arch, neem, CAMPUS PHARMACY sign), r2-04 (tea on the steps under the neem), bible §3. `grep -ri neem` over the whole media repo finds **nothing**, not even in this file. |
| Raj → Raj | ✅ | Raj in every script and in the bible. "Raj" survives only in this REVIEW-1.md. |
| p2 label = en.json t2 | ✅ | The p2-03 slip is **byte-identical** to `tasks[1].expectedOutput`. The header `======== CAMPUS PHARMACY ========` is 33 characters. p2-02 says "Three times a day". The episode check says `250 * 3`, and en.json's `mustContain` is `['250 * 3']`, with 750 mg. |
| "Did you mean" hint | ✅ | The app runner itself is updated (`pythonRunner.ts:147`). r2-02's output and narration ("Python even suggests the fix") use it. Re-run as above. |
| Order c1 c2 c3 c4 w1 e1 p1 p2 p3 r2; pickups and hooks follow it | ✅ | episodes.json order and `episode` 1–10 are correct. The chain holds: c1 cursor → c2; c2 Kabir's text → c3; c3 "Who reads her Python…?" → c4-01; c4 "longer program" → w1; w1 Kabir's "I BROKE PYTHON" → e1-01; e1 pink slip → p1; p1 → p2 "hello works"; p2 → p3 "label printed"; p3 → r2 "Meera found it". The end cards are correct (w1: When Python gets stuck; e1: Your turn). |
| English only | ✅ | All narration and dialogue are English. The c2-02 customer's bubble is real Tamil script, as a picture: unspoken and unnamed, and the point of the scene. |

## REVIEW-1 findings

### Critical
| ID | Status | Where | Note |
|---|---|---|---|
| C1 | ✅ | c2-04, c2-05, c2-12, c4-10, r2-06, r2-09 | Raj is planted with "No bridge, no glow" (c2-04). The programming language is the bridge of code planks (c2-12), with "Raj is never on it" in bible §4. Raj means the interpreter only in c4-10 ("this is the only meaning of the Raj picture") and in r2-09. |
| C2 | ✅ | c3-14…18 | 359 words, 3:26. The applications are one molecule glyph's life (design → trial → pharmacokinetics → safety signal → counter label), one thread with tags. Community is folded into c3-11. Still term-rich, but now followable on one viewing. |

### Important
| ID | Status | Where | Note |
|---|---|---|---|
| I1 | ✅ | c2-15, c3-07, c4-18, w1-14, e1-09, p2-04, p3-03 | Meera speaks in every episode except p1, which is a 0:42 setup, acceptable by design. "Wait, so…?" (c4-18), "Wait. I can read that." (c2-15), "I can read every line." (w1-14). |
| I2 | ✅ | c4-10, c4-17…20, e1-14 | c4-10 now says "gets it carried out, one at a time". The check-then-run exchange is in c4-18/19. "A statement is just one instruction" is spoken (c4-20). e1-14 uses check-first, and the bytecode fold is silent there. |
| I3 | ✅ | w1-03, w1-05 | The bar glides past the comment ("do not let it rest on line 1"). The first tick is on line 2. This now matches the c4-23 hook. |
| I4 | ✅ | e1 placed before p1; p1-03, p2-05 | Red output is introduced in e1-06 ("Red means Python stopped"). The p1 and p2 warnings use the dim-all-but-last-line rule and say "stopped again". Bible §5 adds "errors come before practice". |
| I5 | ✅ | e1-19 | "That's why an interpreted language is easy to test and debug." The INTERPRETER card is updated. |
| I6 | ✅ | w1-12 | "One tablet's strength. Three times a day." The ghosted "Three times a day" and the tag "daily dose = strength × times a day" are in place. |
| I7 | ✅ | c3-12; bible §4 and §7 1.3 | The glucometer (planted in c1-20) carries object-oriented programming. Drawers are reserved for 1.3. |
| I8 | ✅ | c3-11 | "a classmate's laptop (macOS)". |
| I9 | ✅ | en.json | The hook is now "Your first program, today", and `minutes` is **40**. (WRITER-REPORT still says `minutes: 10` remains; that is stale, see N6.) |

### Minor
| ID | Status | Where |
|---|---|---|
| M1 | ✅ | c1-17/18: plain chalk, no colour. Meera's "Ten?!" is the alarm. |
| M2 | ✅ | c2-14 shows the line, then c2-16 names code. |
| M3 | ✅ | c2-08 uses the recommended line. |
| M4 | ✅ | c3-06: staggered over 6 s. |
| M5 | ✅ | c3-11 (one machine at a time), c3-18 (ticks in sequence). |
| M6 | ✅ | c3-02 (glasses on), c3-13, c3-19 (lowered); c3-22 steel tumbler. *See N2 for a new double-gesture.* |
| M7 | ✅ | c3-20 "for once in small letters"; documented in bible §2. |
| M8 | ✅ | c3-21 and c4-01 ask the same question, and c4 answers it. |
| M9 | ✅ | c4-12. |
| M10 | ✅ | c4-13: cut and paste, "no line dragging". |
| M11 | ✅ | c4-16. |
| M12 | ✅ | w1-10. |
| M13 | ✅ | w1-14: matched from the Drug line down. |
| M14 | ✅ | p1-01: "Make the screen show exactly". |
| M15 | ✅ | p2-06: "For now…". |
| M16 | ✅ | e1-17 card ("stop or give a wrong result"), e1-18 callback. |
| M17 | ✅ | e1-20 (crossed-out entry, card face down), r2-16 ("still face down", seen through the door). |
| M18 | ✅ | r2-07. |
| M19 | ✅ | r2-12. |
| M20 | ✅ | c3-10 (standard library), c3-11 (cross-platform, spoken), c3-14 (predicts how molecules behave; cheminformatics tag), c3-17 (safety signal). |
| M21 | ✅ | c1-23 ("two summers ago, doing our stock sheet") plus the STOCK SHEET printout; bible §2. |
| M22 | ✅ | e1-03, echoed in p3-03. |
| M23 | ✅ | c1-01 is a college holiday; bible premise updated. |
| M24 | ✅ | `video/series/tools/` (canonical `episodes_src.py`); a "Covers:" line in every header. |
| M25 | ✅ | r2-02; verified. |
| M26 | ✅ | c3-01: Raj taps his card over Meera's shoulder. |

## New issues introduced by the revision

### Important
**N1. c2: the doctor's "0-0-1" arrives ten seconds after "Off is zero. On is one."**
- **Where:** c2-07/08 (the switches and the binary wall), then c2-10/11 (the prescription "0-0-1" glows), c2-16 ("a small ghost of the 0-0-1 shorthand" beside the code line), and r2-06. This came from my own optional suggestion in C1, and the placement is the problem.
- **Problem:**
  - A zero-background viewer has just learned that 0 and 1 are what the computer runs on. Seeing "0-0-1" glow on a prescription invites "so the doctor writes in computer code?"
  - c2-16 then sets the 0-0-1 ghost beside the Python line, just before that line rides up a ladder whose bottom rung reads "0 and 1".
  - Bible §4 gives the 0/1 digits one meaning (the switch grid). This reuses the glyphs for something else, in the episode that defines the difference between human and machine language.
- **Fix (keeps the shorthand and its formal-language payoff):**
  - c2-10 screen: the sun, midday-sun and moon icons appear **first**, over three slots. The digits write in under them. No glow on the digits themselves.
  - c2-11 Leela: "Morning, afternoon, night. Only at night. No guessing."
  - c2-16 and r2-06: replace "a small ghost of the 0-0-1 shorthand" with the icon version (sun, sun, moon with a tick under the moon). The digits never appear near the code line or the ladder.

### Minor
- **N2. c1 and c3: glasses gesture doubled.**
  - c1-10 already has Leela "lowers her glasses (satisfied)", then c1-19 lowers them again with no lift in between.
  - c3-02 puts them on, and c3-13 "lifts her glasses firmly onto her nose" while they are already on.
  - Fix: delete the c1-10 lowering, so c1-07 lifts and c1-19 lowers. In c3-02, leave the glasses on the chain, so c3-13's lift is the "this matters" beat.
- **N3. p1-03: Kabir texts a screenshot while standing in the shop.** He arrived in e1-02, and p3-02 says he is "still at the counter". Yet p1-03 has "Meera's phone buzzes. KABIR: 'AGAIN??'". Fix: Kabir, at the end of the counter, wordlessly turns his phone round to Meera, showing the screenshot with "AGAIN??" typed on it. The narration is unchanged.
- **N4. e1-01: "Meera's first program ran perfectly."** In w1 she ran Leela's program, and e1-21 says her *first task* is to write one. Fix: "Meera's first run went perfectly. Kabir's did not."
- **N5. e1 has no check (open item for the content owner, not a script fix).** en.json has no bites yet. The new bite needs an authored check before release, or the track has a check-less learning bite.
  - The writer's suggestion is good: "A program has a syntax error on line 2. What happens to line 1?" Answer: "It never runs."
  - The r2 check relies on e1 for its syntax-error option.
- **N6. WRITER-REPORT, Revision 1, I9 row: stale claim.** It says "`minutes: 10` is still in en.json". en.json now has `minutes: 40`. Update the report so the founder isn't told something is open when it's done.
