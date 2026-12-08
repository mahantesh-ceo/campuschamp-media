# Chapter 1.1: What Python is and how a program runs (beat sheet, Revision 1)

Ten episodes, one per bite (Exam Corner r1 has no video), in this order: **c1 c2 c3 c4 w1 e1 p1 p2 p3 r2**. The running time is about 24 minutes in total. Full scripts are in `c1.md` … `r2.md` and `episodes.json`. All of them are generated from `../tools/episodes_src.py`; edit there. Cast, places and the visual conventions (amber bar, Output strip, red output, notebook cards, pink slips, EXAM NOTE sticky) are in `../story-bible.md`.

Story time: **day 1**, a college holiday (c1–c4: Meera's first day, from morning to evening rush), and **day 2**, Saturday (w1–r2, ending with four o'clock tea on the steps under the neem).

---

## c1 · What is a program? (3:16)
- **Problem:** Meera's first job is to write a label. She writes "Paracetamol. Take tablet." The patient can't tell how many, how often, or before or after food.
- **Picture:** Meera reads the prescription aloud. It is clear lines, in order, followed exactly. Leela's chalk-slate computer is stuck on "make a label", then follows four clear steps and a tiny label slides out. A smudged "10 tablets" prints cheerfully with no warning: the computer follows instructions *exactly*. Meera: "Ten?!"
- **Name:** program, "a list of clear instructions, written in order, that a computer follows exactly to do a task". Prescription is to patient as program is to computer.
- **Code:** none.
- **Payoff:** the patient's question bubbles pop. Programs glow inside the billing computer, a glucometer and Meera's phone.
- **Hook:** Meera types English into the computer and it just blinks. Leela: "It just doesn't read English. I learned that two summers ago, doing our stock sheet." "So how do we talk to it?"
- **Prepares for check (MCQ):** "A program is most like… a prescription: clear instructions, written in order and followed exactly."

## c2 · What is a programming language? (3:04)
- **Pickup:** the computer blinked back at Meera's English.
- **Problem:** a customer speaks a language Meera doesn't know.
- **Picture:**
  - Raj passes each sentence across, one at a time. This is *planted only*, with no bridge: "Hold on to that picture."
  - Inside the computer: switches, off is 0 and on is 1. One label line becomes a wall of real binary ("No. Absolutely not.").
  - The doctor's strict shorthand (sun, sun, moon: "Morning, afternoon, night. Only at night.") is read the same way by every pharmacist: no guessing. Icons first; the digits 0-0-1 appear only on the paper prescription, never near the code line, the ladder or a binary shot.
  - People made strict languages like that for computers. A bridge of code planks builds.
- **Name:** programming language. Code (after the line is shown). Formal language (strict rules, one meaning). C, Java, JavaScript. The ladder from "your words" to "0 and 1".
- **Code:** one line of Python, shown and not run.
- **Payoff:** Meera: "It says print... Drug: Paracetamol. Wait. I can read that." Then that line's language, Python, rises near the top of the ladder with a chime.
- **Hook:** Kabir's message: "WHY PYTHON?? MY COUSIN SAYS JAVA IS BETTER". Meera: "Ma'am... why Python?"
- **Prepares for check (MCQ):** "Why do we write programs in a programming language and not in plain English? Computers do not understand English."

## c3 · Why Python? (3:26)
- **Pickup:** Kabir's "why Python?" is still on Meera's phone. Raj taps his NO ERRORS card: why a computer at all?
- **Problem:** Meera needs a real answer for Kabir, and the shop needs one too.
- **Picture:** Leela reads Python's "medicine label": created by Guido van Rossum, first released in 1991, very popular, named after a comedy show and not the snake. Then the reasons:
  1. It reads like English: C needs six lines, Python one (Meera: "Six lines. Or one.").
  2. It's free and open source.
  3. It has libraries: the pharmacy stocks ready-made medicines, and Python has the standard library plus add-ons (NumPy, Pandas, Matplotlib).
  4. It's portable, or cross-platform (Windows, macOS, Linux), and has millions of users.
  5. EXAM NOTE: object-oriented programming, pictured as the glucometer from c1 (readings and buttons kept together).
  6. Leela lifts her glasses: pharmacy uses it every day.
- **The montage, as one medicine's life:** one molecule glyph travels the whole way.
  - It is designed on a computer (CADD, cheminformatics, machine learning).
  - It goes through a clinical trial (data).
  - Inside the body, its level rises and falls (pharmacokinetics, Cmax, Tmax).
  - After sale, side-effect reports arrive (pharmacovigilance, ADR, safety signal).
  - At the counter, Python prints its label (automation).
- **Name:** high-level (the ladder), open source, library and standard library, portable / cross-platform, object-oriented programming, pharmacokinetics, Cmax, Tmax.
- **Code:** `print("Drug: Paracetamol")` runs and prints `Drug: Paracetamol`, staggered.
- **Payoff:** Leela lowers her glasses: "Not just a computer subject. A pharmacy skill." Kabir, deflated: "ok fine".
- **Hook:** "Who reads her Python, and in what order?" Leela: "Watch me during the evening rush."
- **Prepares for check (MCQ):** "It reads almost like English, and it is free to use." The distractors are also answered: there are other languages, it runs on any computer, and it *has* libraries.

## c4 · How does Python run a program? (3:33)
- **Pickup:** who reads a line of Python, and in what order?
- **Problem:** the evening rush. Meera watches how Leela handles a prescription.
- **Picture:** Leela's fingertip, with the amber glow under it, acts on line 1, then 2, then 3, never two at once and never out of order. The same amber bar runs a three-line program on Meera's phone, with the output line by line.
- **Name:**
  - interpreter, with Raj's c2 picture now given its one meaning: each line is passed across and carried out, one at a time
  - interpreted language
  - run = execute
  - output
  - EXAM NOTE, as an exchange: source code. Meera: "Wait, so does it read the whole thing first?" Leela: "It checks the whole thing first. Then it runs it, one line at a time." Then bytecode, the Python Virtual Machine, and statement = one instruction.
- **Code:** the three-line program. Meera cuts the last line and pastes it at the top, and the output order changes. "Write it out of order, and it reads out of order."
- **Payoff:** the amber glow appears under *Meera's* finger. "She's been reading like an interpreter all along."
- **Hook:** Leela: "Tomorrow, a longer program… And one line, Python won't even look at."
- **Prepares for check (fill in the blank):** the narrator says the check sentence almost word for word in c4-21.

## w1 · Watch it run (2:45)
- **Pickup:** the promised longer program, `first_program.py`, on Meera's phone.
- **Problem:** before printing a label for a patient, read a program like a prescription.
- **Picture, name and code, line by line:**
  - The amber bar glides **past** the hash line without stopping (a pencil note in the margin): **comment**.
  - Line 2 makes the welcome appear: **print()**. The quoted words land exactly: **string**.
  - Line 3: every print starts on a new line.
  - Line 4 has three items, which pop apart like tablets on a tray. The commas glow and the output gets spaces between the items. The number has no quotes, and Python tells number from text by itself (EXAM NOTE: **dynamically typed**).
  - Line 5: the star means multiply. "One tablet's strength. Three times a day." The prescription's "three times a day" ghosts in, and the sum becomes 1500 *before* it prints.
- **Payoff:** a real printed label matches Meera's output from the Drug line down. Meera: "It's a label. I can read every line."
- **Code beat for the check:** the four print lines shuffle and go back into order. "The order you write is the order you get."
- **Hook:** Kabir's message: "I BROKE PYTHON. IT'S ALL RED."
- **Prepares for check (Parsons):** order the four print lines: welcome, drug, strength, daily dose.

## e1 · When Python gets stuck (3:34). New bite, placed before the practice
- **Pickup:** Meera's program ran perfectly; Kabir's did not.
- **Problem:** Kabir arrives holding his red phone at arm's length. Leela: "Nothing is broken. Let's read it. Like a prescription."
- **Picture:** a pharmacist acts on clear line 1, stops at smudged line 2 and phones the doctor. Line 3 is untouched.
- **Code 1 (name error):**
  - Line 1 prints `Patient: Ravi`. Line 2 meets the unknown word `weight` and stops. "Red means Python stopped." Line 3 never runs.
  - **Error** is named; WHERE is the line number. Meera reads WHY aloud: "weight is not defined. Python doesn't know that word."
  - **Name error** is named, with the method: compare the word it names, letter by letter, with one you know works.
  - Inset: `print(Paracetamol)` without quotes gives the same NameError.
- **Code 2 (syntax error):**
  - A missing bracket, so *nothing* prints and the amber bar never appears.
  - Callback to Leela in c4: Python checks the whole program first (the bytecode fold is shown silently).
  - **Syntax** and **syntax error** are named. Kabir adds the bracket, and all three lines print.
- **Name:**
  - **bug** (a beetle), which makes a program stop *or give a wrong result* (callback to the chalk "10 tablets")
  - **debugging**
  - "when Python stops, it points at the exact line. That's why an interpreted language is easy to test and debug."
- **Payoff:** Leela: "Mistakes are normal. Read the message." Raj glances at a crossed-out entry in his own register and turns his NO ERRORS card face down.
- **Hook:** Leela tears the first pink slip.
- **Prepares for:** p1–p3 (every red message after this is already explained) and r2's check option on syntax errors. The bite has no check yet; a suggested one is in WRITER-REPORT.

## p1 · Say hello (0:42, practice setup)
- **Pickup:** the pink slip: "TASK 1 · Make the screen show exactly: Hello, I am a future pharmacist!"
- **Task:** Leela points at the comma, the capital I and the exclamation mark.
- **Warning (a different example):** Kabir pasted `print(“Good morning”)` from the class group chat. "Red message. Python stopped again." Only the last line is enlarged: `SyntaxError: invalid character '“' (U+201C)`. Curly against straight quotes: type your own.
- **Hand-over:** an empty screen with "# Write your code below". "Your turn."
- **Prepares for check (write):** exact output. The solution line is never shown.

## p2 · Make a medicine label (0:43, practice setup)
- **Pickup:** Meera's hello works. A father brings his daughter Ananya's prescription: Amoxicillin 250 mg, three times a day.
- **Task:** the second pink slip shows the exact target label (`======== CAMPUS PHARMACY ========` … `Daily dose: 750 mg`). Leela: let Python work out the daily dose, "No sums in your head." Meera: "No sums in my head. Got it."
- **Warning (a different example):** spaces *inside* quotes are part of the label, but spaces *before* a line make Python stop (only the last line is enlarged: `IndentationError: unexpected indent`). "For now, start every line at the left edge."
- **Hand-over:** an empty screen with "# Prescription label". "Over to you."
- **Prepares for check (write):** exact output, and the code must contain `250 * 3`. The *what* of the daily dose was taught in w1 (strength × times a day); the code is never shown.

## p3 · Find the bug (0:30, practice setup)
- **Pickup:** Meera's label printed perfectly, so Leela tears off the third slip: a program with one bug. The starter `Print("Drug: Amoxicillin")` is shown and not run.
- **Task:** Leela: "Run it, read what Python tells you, and fix it." Meera: "Read the message first. Like a prescription."
- **Hand-over:** the starter loaded. "Your turn. Find the bug."
- **Prepares for check (fix the bug):** e1 taught how to read a NameError and compare the named word. Case-sensitivity is not named until r2.

## r2 · Summary (2:38)
- **Pickup:** Meera found it, a capital P. The real error is shown, ending `Did you mean: 'print'?` ("Python even suggests the fix"), then the fix with a green tick. **Case-sensitive** is named.
- **Setting:** four o'clock tea on the steps under the neem. Meera reads her notebook back while Leela prompts.
- **Recap through the pictures:**
  - the prescription (program)
  - the code bridge and shorthand (programming language)
  - Python's label (why Python)
  - the amber bar (the interpreter runs code one line at a time, top to bottom)
  - the comment (skipped, never shown)
  - print, strings and the star
  - errors: a name error stops at that line; a syntax error stops everything first
- **Payoff:** "Only yesterday morning, Meera couldn't read a single line of code…" Raj's card is still face down. He gives one slow nod.
- **Teaser for 1.2:** the dusty laptop from the storeroom. "Bring your notebook."
- **Prepares for check (MCQ):** the true statement is said by Meera verbatim, and every distractor is corrected explicitly.

---

## Coverage checklist

Every item of the lesson's `learn`, `explanation`, `walkthrough`, `errors`, `mistakes` and `glossary`, plus everything the `exam` answers rely on, is mapped to the beats that teach it. ✔ means it is taught on screen and in narration. Each script's header also carries a "Covers:" line.

### learn
| Item | Beats |
|---|---|
| What a program and a programming language are | c1-15/16; c2-12/13 ✔ |
| Why Python is the language pharmacy students are learning | c3 ✔ |
| How Python runs a program, line by line, top to bottom | c4-06…08, c4-21; w1; r2-09 ✔ |

### explanation
| Item | Beats |
|---|---|
| Prescription = clear instructions in order; the patient follows step by step | c1-08/09 ✔ |
| The quote "Take 1 tablet of Paracetamol 500 mg, three times a day, after food" | c1-08 (three short sentences; full text on screen) ✔ |
| A program is the same idea, for a computer, followed exactly | c1-14…17 ✔ |
| Computers do not understand English | c1-22/23 (shown and said), c2-06 ✔ |
| A programming language: both humans and computers understand it; we write, the computer carries out | c2-12/13 ✔ |
| Examples: C, Java, JavaScript, Python | c2-17, c2-19 ✔ |
| Created by Guido van Rossum, first released 1991 | c3-03 ✔ |
| One of the most popular languages; chosen for the syllabus | c3-03/04 ✔ |
| Reads almost like English; easy for beginners | c3-05…08 ✔ |
| Free for everyone | c3-09 ✔ |
| Ready-made toolkits (libraries) for data, graphs, science | c3-10 ✔ |
| Used in pharmacy: clinical trial data, concentration curves, ADR reports, drug design | c3-13…18 ✔ |
| A pharmacist reads line 1, then the next, in order, and acts on each | c4-03/04 ✔ |
| Interpreter reads code and runs it one line at a time, top to bottom (callout) | c4-09, c4-21 ✔ |

### walkthrough (first_program.py)
| Item | Beats |
|---|---|
| Step 1: one line at a time, top to bottom | w1-03 ✔ |
| Line 1: hash = comment, a note for humans, Python skips it (the bar glides past) | w1-03/04 ✔ |
| Line 2: print shows on the screen; quoted words shown exactly | w1-05/06 ✔ |
| Line 3: each print starts on a new line | w1-07 ✔ |
| Line 4: three comma-separated items, with a space between each | w1-08 ✔ |
| Line 5: calculated first, then printed; the star means multiply (strength × times a day) | w1-11/12 ✔ |
| Closing: four instructions in order | w1-13 ✔ |
| keyTerms: Comment (#), print(), String ("..."), * | w1-04, w1-05, w1-06, w1-11 (cards) ✔ |
| Exact output | w1-05…12, verified ✔ |

### errors
| Item | Beats |
|---|---|
| Intro: mistakes are normal; Python tells you exactly where it got stuck | e1-03, e1-08, e1-20 ✔ |
| Example 1: line 1 runs, `weight` is not defined (NameError) so Python stops, line 3 never runs; like a pharmacist stopping | e1-04…10 ✔ |
| Example 2: missing bracket, nothing printed, not even line 1; Python checks the whole program first; syntax error | e1-12…16 (with c4-18/19) ✔ |
| Callout: syntax = the grammar rules of a programming language | e1-15 ✔ |

### mistakes
| Item | Beats |
|---|---|
| `Print` with a capital P gives NameError (`Did you mean: 'print'?`); case-sensitive; use lowercase | p3 task (practice); r2-01…03 (named, with the real error and the fix) ✔ |
| Curly quotes from chats or documents give `SyntaxError: invalid character '“' (U+201C)`; type straight quotes | p1-03/04 ✔ |
| Spaces at the start of a line give `IndentationError: unexpected indent`; start at the left edge **(for now)** | p2-05/06 ✔ |
| Forgetting quotes, `print(Paracetamol)`, gives NameError; put text in quotes | e1-11 ✔ |

### glossary
| Term | Shown, then named |
|---|---|
| Program | c1-14 → c1-15 ✔ |
| Code | c2-14/15 (line shown, read) → c2-16 ✔ |
| Programming language | c2-10…12 → c2-13 ✔ |
| Run (also called execute) | c4-06 → c4-12 ✔ |
| Interpreter | c4-06…08 → c4-09 ✔ |
| Library | c3-10 (shelf, then named) ✔ |
| print() | w1-05 (output first, then named) ✔ |
| Output | c4-06 → c4-12 ✔ |
| String | w1-06 ✔ |
| Comment | w1-03 → w1-04 ✔ |
| Error | e1-06 → e1-08 ✔ |
| Syntax | e1-15 ✔ |
| Syntax error | e1-13 → e1-15 ✔ |
| Bug (stops it *or gives a wrong result*) | e1-16 → e1-17, e1-18 (callback to c1-17) ✔ |
| Debugging | e1-17 ✔ |
| Case-sensitive | p3 task (experienced) → r2-02/03 ✔ |

### exam: knowledge the model answers rely on
| Exam point | Beats |
|---|---|
| Short Q1: a program is a set of instructions, in order, that a computer follows **to perform a task** | c1-15 ✔ |
| Short Q1: a programming language is a **formal language**, such as Python, that both humans and computers understand | c2-10…13, c2-16 ✔ |
| Short Q2: an interpreter reads **source code** and executes it **statement by statement**; Python is an **interpreted language** | c4-09…11, c4-17…20 ✔ |
| F1 simple and readable, close to English | c3-05…08 ✔ |
| F2 interpreted, statement by statement, **which makes testing and debugging easy**; internally **bytecode** run by the **Python Virtual Machine** | c4-09…11, c4-19/20; **e1-19** ("That's why an interpreted language is easy to test and debug") ✔ |
| F3 **high-level**, no memory or hardware management | c2-18/19 (ladder), c3-08 (named; the card says memory and hardware) ✔ |
| F4 free and **open source** (use, share, modify) | c3-09 ✔ |
| F5 **portable / cross-platform** (Windows, macOS, Linux) | c3-11 (both words spoken and on the card) ✔ |
| F6 large **standard library** and third-party libraries (NumPy, Pandas, Matplotlib) | c3-10 ("Some come with Python, the standard library. Others you add") ✔ |
| F7 **dynamically typed** | w1-09/10 ✔ |
| F8 **object-oriented programming**; large, active **community** | c3-12 (glucometer), c3-11 ("millions use it, so help is never far") ✔ |
| A1 clinical trial data, cleaning and summarising | c3-15 ✔ |
| A2 pharmacokinetics: **Cmax, Tmax**, concentration–time curves | c3-16 ✔ |
| A3 pharmacovigilance: ADR reports, **safety signals** | c3-17 ✔ |
| A4 CADD and **cheminformatics**: studying molecules, **predicting properties** | c3-14 ("Python predicts how molecules behave"; tags) ✔ |
| A5 automation: labels, reports, dose calculations | c3-18; lived in w1, p2 ✔ |
| A6 machine learning and AI | c3-14 ✔ |

### quiz, tasks, summary
| Item | Beats |
|---|---|
| Q1 Who created Python? | c3-03 |
| Q2 Order of running | c4, w1, r2-09 |
| Q3 Which line shows Hello (lowercase print, quotes) | w1-05/06, e1-11, r2-02/03 |
| Q4 # line is a comment | w1-03/04, r2-11 |
| Q5 `print("Dose:", 2 * 250, "mg")` | w1-08 (spaces), w1-11/12 (calculation first) |
| t1 / t2 / t3 | p1 / p2 / p3 (no solution shown) |
| Summary bullets 1–5 | r2-05…14 |
