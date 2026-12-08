# Line by Line: story bible

**Series:** *Line by Line*, BP101T Python as one continuous illustrated story.
**Hero:** Meera, a first-year B.Pharm student, in her year of placements.
**Format:** each lesson is a chapter, and each bite is an episode. Episodes are 2–4 minutes. Practice setups are 30–45 seconds. Each chapter closes with a summary episode. Exam Corner has no video.

The binding rules are in `PILOT-BRIEF.md`. This file covers what the brief leaves open: who, where, how it looks and sounds, and where the story goes. The scripts are generated from `tools/episodes_src.py` (see `tools/README.md`).

---

## 1. Premise

Meera has never written a line of code. She is in her first year of B.Pharm. She spends her evenings, weekends and college holidays helping at **Campus Pharmacy**, a small pharmacy right at the gate of her college campus. A big old neem tree at the gate shades its steps. Python is on her syllabus, and she doesn't see why.

The pharmacy shows her. A program is a prescription for a computer. Python reads it the way a pharmacist does: one line at a time, top to bottom. Each lesson is a small real problem at the counter, then on a hospital ward, then in a QC lab, and finally in a PK study. Each time, Meera finds that the pharmacy idea she already knows is the Python idea she's learning.

The viewer learns alongside her. Meera practises on the same Campus Champ app the student is holding, so her tasks are the student's tasks.

**The promise of every episode:** a small real problem, then a picture you can see, then the name, then a few lines of code that run in front of you. Every episode ends with a small win.

---

## 2. Cast

At most five recurring characters, and only three speak in Unit I: the Narrator, Meera and Leela ma'am. Kabir and Raj act, react and send messages. In later chapters they can get short spoken lines once their voices are cast.

### Meera (speaker id `meera`). The hero
- **Who:** 18, first-year B.Pharm student and trainee at Campus Pharmacy. She is curious, quick, a little impatient, and honest when she's lost. She writes everything down. She is never shown as a genius: she gets things wrong, then gets them right.
- **How she speaks:** short, real sentences. She asks "Wait, so...?" questions (c4). She has small bursts of delight ("Wait. I can read that." c2; "I can read every line." w1). She says the obvious-but-brave thing out loud ("Six lines. Or one." c3). She reads error messages aloud in plain words (e1). She never uses jargon before she has earned it. In summary episodes she recaps in her own words, from her notebook.
- **Voice rule:** Meera speaks in *every* concept, walkthrough and errors episode, at least once, at the moment a first-timer would be confused or delighted. The narrator never does her reactions for her.
- **Arc:** in Unit I she copies. By Unit V she argues with a chart. Her confidence grows one chapter at a time, and so does her handwriting in the notebook.
- **Look (keep identical in every frame):** medium height, warm brown skin, dark hair in a **single long plait**, small gold studs. She wears a **white apron/lab coat** over a plain kurta in muted colours, with a **mustard-yellow dupatta** (her signature colour) and a teal lanyard: `MEERA · B.PHARM TRAINEE`. She always carries a **green clothbound notebook**, and a pencil sits behind her right ear. Her phone is mid-range with a clear case and a tiny neem-leaf sticker. **She has no laptop until the end of chapter 1.1** (Leela gives her one in r2). Expressions: wide eyes when surprised, lips pressed together when concentrating.

### Leela ma'am (speaker id `leela`). The mentor
- **Who:** Leela D'Souza, early sixties. She is the registered pharmacist who has run Campus Pharmacy for thirty years and has watched generations of students pass through the gate. She is calm, exact and warm, and never in a hurry. She teaches by asking, and she lets Meera make small safe mistakes. She is dryly funny.
- **Her Python:** she is not a professional programmer. Two summers ago she taught herself enough Python to run the pharmacy's stock sheet (said in c1). That's why she can read an error message and spot curly quotes, and why she trusts Python: it behaves like a careful pharmacist. She never shows off; she explains through the counter.
- **How she speaks:** short, calm sentences, often three beats ("Top to bottom. One line at a time. That's how you never miss anything."). She uses analogies from the dispensing counter, never jargon. She calls Meera by name and never says "beta" or "child". Her recurring lines: *"Never make them guess."* (c1) and *"Read it like a prescription."* (said as "Let's read it. Like a prescription." in e1, and echoed by Meera in p3).
- **Signature gesture:** when something matters, she **lifts her reading glasses onto her nose**. When she is satisfied, she lowers them back onto their chain. Animators use this as the "this is important" cue. Never invert it: she never takes her glasses *off* to make a point.
- **Look:** silver hair in a low bun with a **pencil pushed through it**. **Reading glasses on a beaded chain**. A cotton saree in soft blues and greens under a white coat. A **steel tumbler of ginger tea** is always nearby (never a cup). Badge: `L. D'SOUZA · PHARMACIST` (a job title, never a certificate).

### Raj. The sceptic (non-speaking in Unit I)
- **Who:** late forties. The senior assistant who handles billing, stock and the paper register. He knows every shelf by heart. He speaks several languages: in c2 he translates for a customer, one sentence at a time. That scene is **planted** in c2 and **becomes the picture of the interpreter in c4**; it means nothing else. He is sceptical of computers, and his slow conversion to Python is a running thread of the series.
- **Running gag:** his thick paper register has a hand-lettered card taped to the cover: **NO ERRORS SINCE 1998**. He taps it smugly whenever a computer goes wrong. In e1, after glancing at a crossed-out entry on his own register page, he quietly turns the card face down. It stays face down through r2. In Unit IV his register becomes a DataFrame, and the card goes on the laptop.
- **Look:** stocky, neatly trimmed beard, rimless glasses, a half-sleeve checked shirt, a pen in his shirt pocket, a calculator in his hand.

### Kabir. The classmate (non-speaking in Unit I; speaks by text)
- **Who:** Meera's classmate, the same age. He is fun, overconfident, and takes shortcuts. He makes the mistakes the viewer is about to make: he pastes code from the class group chat with curly quotes, he panics at red text, he forgets a bracket. He is never mocked. He is the student's stand-in for "it's fine to get this wrong".
- **How he "speaks" in Unit I:** phone messages in CAPITALS ("I BROKE PYTHON. IT'S ALL RED."), plus big physical reactions: he holds his phone at arm's length when it shows red, and nods a little too hard. **Exception:** when he is deflated or grudgingly convinced, he writes in small letters ("ok fine", c3). That is his rare quiet mode and is funnier for it.
- **Look:** tall and lanky with curly hair. He wears a hoodie over a college T-shirt, a backpack with one strap, and headphones round his neck. His phone has a cracked screen protector.

### Goli. The pharmacy cat (non-human)
- A ginger street cat who sleeps on the pharmacy's front steps under the neem and never comes inside, because this is a pharmacy. Goli means "pill". In the monsoon Goli bats fallen neem fruits along the step. It is a quiet comic beat: yawning at the climax, sneezing at a dusty laptop, unimpressed by working code. It is never the joke of a scene, only a grace note.

### The Narrator (speaker id `narrator`)
- An unseen, warm voice that speaks to the student as "you". Calm and conversational, like a favourite senior explaining something over tea. Indian English, natural and unforced. The narrator is never sarcastic, never says "guys", and never shouts ("Super!", "Awesome!" are out).
- **Rules of the voice:** short sentences. A real pause after every new name. At most one number per sentence. Never read code symbol by symbol: say what the line *does* while it highlights. The narrator may gently tease Meera, but never the student.
- If the founder wants continuity with the earlier lesson videos, the same voice talent (previously "Anu") can narrate. The narrator never appears on screen.

### Chapter guests (one per later unit; not recurring across units)
- Unit II: a **clinical pharmacist on the medicine ward** (calm, fast, precise).
- Unit III: the **hospital pharmacy store-in-charge** (keeps the CSV exports).
- Unit IV: the **QC lab analyst** (meticulous, proud of her instruments).
- Unit V: the **PK study coordinator** (organised, kind to volunteers).
Leela ma'am stays Meera's mentor throughout: by phone, on Sunday visits, and at the tea that closes every chapter.

---

## 3. Places

All names are fictional. The town and the college are never named. No real hospital, company, chain or place appears, in narration or on signage.

### Campus Pharmacy (Unit I home base; returns in the finale)
- **The name (founder's choice):** "Campus Pharmacy" is plain, natural and believable for a shop at a college gate. It is generic, and in the story it is simply the pharmacy at Meera's college gate; it is not a chain. It also matches the practice label in task t2 (`======== CAMPUS PHARMACY ========`), so story and exercise agree.
- **Exterior:** a small pharmacy right beside the college gate (an iron arch, students passing). A **big old neem tree** at the gate shades the pharmacy's **two stone steps**. Rolling shutter, a glass door with a **small brass bell**, a green-cross sign reading `CAMPUS PHARMACY`. Goli sleeps on the steps; the **four o'clock tea** happens there.
- **Why neem:** neem is a medicinal tree, a quiet nod to pharmacy. We never make a medical claim about it on screen; it is simply there, every day, like a good mentor.
- **Interior (keep the layout fixed):** an L-shaped wooden counter. Behind it, glass-fronted wooden cabinets with strips and bottles in neat rows (generic packs, no real brands). On the left, Raj's **billing desk**: an **old cream-grey desktop** with tape on the monitor reading `DO NOT SWITCH OFF`, a dog-eared **STOCK SHEET** printout pinned beside it (Leela's Python project), his **paper register** with its card, and a small **label printer**. On the right, Leela's dispensing corner: her **chalk slate**, a roll of blank labels, and an old **pink carbon receipt book** (now the source of practice slips). On the back wall, a **cork notice board** where the yellow EXAM NOTE stickies go. Through a curtain, a small storeroom.
- **Light:** morning gold, the flat bright light of afternoon, an amber evening glow, neem-leaf dapples on the counter. The rush hour always happens at dusk, when classes end and students pour out of the gate.

### Later settings
- **The ward (Unit II):** the medicine ward of a district hospital. Long rows of beds, a nurses' station, the ward pharmacist's trolley, a whiteboard of bed numbers. Light is cool white with one warm window.
- **The records room and hospital pharmacy store (Unit III):** steel racks, files, the store-in-charge's desktop with an Export button. It is a bridge between the ward and the lab.
- **The QC lab (Unit IV):** at a tablet factory on the edge of town. Glass partitions, a dissolution apparatus with six vessels, an HPLC bench, a balance room, and a printer full of reports. The look is cleanroom-white with blue accents. Signage is generic only: "QC LAB", "BALANCE ROOM".
- **The PK study (Unit V):** a clinical pharmacology unit at the hospital. Volunteers in recliners, sample tubes in racks, a wall clock that matters, a nurse with a timer. Its centre is the concentration-time curve, the same curve Meera glimpsed in chapter 1.1, episode c3, riding with the little molecule glyph.

---

## 4. Recurring objects and visual language (one meaning each, never reused for anything else)

| Object / motif | What it means | Rules |
|---|---|---|
| **The amber bar** | The interpreter: the line Python is running right now | It is a soft amber glow behind exactly one line of code, and it steps down with a quiet "tick". The same glow appears under Leela's (and later Meera's) fingertip on a prescription. This is the series' core visual rhyme. It **never rests on a comment**: it glides past with no tick (w1). It never appears at all when there is a syntax error (e1). In Unit II the bar skips lines for the first time (`if`) and jumps back up (loops). Treat those as big moments. |
| **The Output strip** | Program output | A white strip like label paper, with a perforated top edge and monospaced ink. Lines type on one at a time, only when the amber bar runs the line that makes them. Text is exact. |
| **Red output** | An error: Python stopped | The same strip with red text. Introduced properly in e1 ("Red means Python stopped"). The WHERE (line number) and WHY (last line) glow amber when explained. In practice setups, dim every line except the last and enlarge it. **Red is never used anywhere else**: not on chalk, not on labels, not on tags. |
| **Raj in the middle** | The interpreter (passing one sentence at a time) | Planted in c2 with no bridge or glow; its meaning is given in c4. It never stands for a programming language. |
| **The bridge of code planks** | A programming language | c2. Its planks are short lines of code. Raj is never on it. |
| **The doctor's shorthand (sun · sun · moon)** | A formal language: strict, one meaning, no guessing | c2. Icons first (sun, midday sun, moon over three slots); the doctor's digits 0-0-1 write in small, in ink, only on the paper prescription, after the icons. The digits never appear near the code line, the ladder or any binary shot (0 and 1 mean switches only). Callbacks (c2-16, r2-06) use the icons only. |
| **Meera's green notebook / notebook cards** | A term has just been named | Every new term appears as a card in Meera's handwriting: **TERM**, a dash, a one-line meaning. A term must be shown *before* its card appears. |
| **Pink slip** | A practice task | Torn from Leela's old carbon receipt book. It shows the task, never the solution, and never contains the word "Print" with a capital P. Never use pink slips as a simile for anything else. |
| **Yellow EXAM NOTE sticky** | A fact the exam needs that the story doesn't (bytecode, dynamically typed, object-oriented) | Use at most one per episode, pinned to the notice board, with one or two calm sentences. Never use it for core ideas, and never build later reasoning on it (e1 uses only "Python checks the whole program first", which Leela says plainly in c4). |
| **Leela's chalk slate** | A "let's imagine" diagram | Chalk drawings are thought experiments, not real computers. The chalk "10 tablets" (c1) is the series' picture of a bug that gives a wrong answer (called back in e1). |
| **The ladder** | Where a language sits between "your words" and "0 and 1" | First seen in c2 and reused in c3. Python sits near the top. |
| **Python's medicine label** | Python's identity card | Created by, first released, and five ticks on the back. It returns in summaries. |
| **The molecule glyph** | One medicine's life (c3) | Three linked teal rings. It travels design → trial → body → reports → label. Reuse it in Unit V. |
| **The glucometer** | A thing with its own details and actions (object-oriented programming, c3) | Introduced in c1 as "a program around you". **Labelled drawers are reserved for variables in 1.3**: never use drawers for anything else. |
| **The switch grid** | Inside the computer: off/on, 0/1 | Calm ripples of light, never a "Matrix" rain. |
| **Raj's register card** | Old ways vs code | NO ERRORS SINCE 1998. He taps it, turns it face down (e1), and finally moves it to the laptop (Unit IV). |
| **The brass bell** | A new customer, which means a new problem | Its sound starts most Problem beats. |
| **Leela's glasses** | "This matters" | Lifted onto her nose means important. Lowered means satisfied. |
| **Four o'clock tea on the steps under the neem** | Chapter close (Summary) | The whole cast is on the steps with steel tumblers, Goli, and Meera's notebook read back from page one. |
| **The neem tree** | Time passing (the season clock) | Monsoon: ripe yellow neem fruits on the steps (chapter 1.1 opens here). Winter: dense, dark green. Late winter: a brief leaf fall, copper-red new leaves. Spring into summer: tiny white, honey-scented blossoms. The finale (5.7) is under the neem in blossom. A single leaf drifts down at moments of quiet pride. |

### Running jokes (light and rare, never at the student's expense)
- Raj's NO ERRORS card versus every working program (and his own crossed-out register entry).
- Kabir's capital-letter messages, his rare small-letter surrender, and his reflex of holding his phone at arm's length when it shows red.
- Goli's total indifference to Python.
- Leela's glasses, which are always on the chain and never lost. The joke is that Meera starts doing the same gesture.

---

## 5. Episode grammar

Every concept, walkthrough or errors episode follows the same spine. The order matters.

1. **Pickup** (one line, every episode except c1): what just happened.
2. **Problem:** a real, small pharmacy moment Meera can't solve yet. The bell rings, a patient is confused, a label is wrong, Raj scoffs.
3. **Picture:** the idea working, visibly and concretely, before any jargon. Usually a pharmacy action rhymes with a computer action.
4. **Name:** the term, said once, with a pause and its notebook card.
5. **Code** (if any): a few lines on Meera's phone. The amber bar runs them and the output appears line by line. The narrator says what each line *does*, never the symbols. Edits are ordinary phone text editing (cut, paste, type), never dragging lines.
6. **Payoff:** a small, satisfying visual win, such as a label that matches, a bubble that pops, Meera's "I can read that", or Raj's nod.
7. **Hook:** a small open question or a gesture that leads into the next bite.

**Errors come before practice.** In each chapter that has an errors bite, it sits before the first practice setup, so no student meets an unexplained red message.

**Practice setups** (30–45 s): pickup, then the pink slip (the task, in the app's wording). Then at most one warning about a common mistake, using a *different* example, never the solution. Then "Your turn." and a hold on the empty code screen with a PRACTICE badge. The student does the task before the next episode, so the task itself is the hook.

**Summary** (2–3 min): four o'clock tea on the steps under the neem. Meera reads her notebook back, with Leela prompting by question. It recaps through the pictures, not bullet points. It ends with a tease of the next chapter's problem, with no dates and no "coming soon".

**Code on screen:** Python 3, exactly as it runs in the Campus Champ app (Python 3.14, file `program.py`). Output is shown exactly as the app prints it, tracebacks and "Did you mean" hints included (checked by `tools/build.py`). Code is never read aloud symbol by symbol.

---

## 6. Tone and look

> **Superseded by `video/series/style/` (art director). The text below is kept only for reference until that lands.**

- **Premium, calm, warm, illustrated.** Think of a well-loved illustrated storybook that moves: flat-shaded characters with soft texture, gentle parallax, and slow, motivated camera moves. No stock 3D, no neon, no busy backgrounds.
- **Palette:**
  - warm paper cream `#F6EFE3` (base)
  - deep pharmacy teal `#1F5C5A`
  - vermilion `#E2552D` (accents, petals; never for errors)
  - amber `#F2B544` (the interpreter bar only)
  - ink navy `#1D2B3A` (text)
  - error red `#C62F3A` (errors only)
  - Meera's mustard `#D9A033`
- **Code card:** a dark slate background (`#18232C`) with warm, high-contrast syntax colours: strings in cream, numbers in teal, comments in muted grey-green, and `print` in soft amber-white. The font is a monospace at a minimum of 28 px at 1080p, with line numbers. At most 8 lines are visible at once.
- **Typography:** a humanist sans for titles and tags. Meera's handwriting (one consistent hand font) for notebook cards only.
- **One thing moves at a time.** If the amber bar is moving, nothing else animates. Hold every finished output for at least a beat. Leave space around everything, and never put more than three text elements on screen besides the code.
- **The computer and Python are made visible but stay intuitive.** We show switches, the bridge, the amber bar and the bytecode fold. We never show circuit diagrams, memory addresses or technical clutter.
- **Captions:** on by default, in sentence case, never covering code.
- **Sound:** a soft room tone for the pharmacy (distant traffic, the bell, a ceiling fan). A tiny "tick" for each amber step. A two-note chime for each notebook card. A soft low tone for errors, never a buzzer.

---

## 7. The course arc: every BP101T lesson as a chapter of Meera's year

### Unit I: Introduction to Python programming · *The Counter* (Campus Pharmacy, monsoon into winter)
- **1.1 What Python is and how a program runs:** Meera's first two days. She learns that a program is a prescription for a computer and that Python reads it line by line. She watches Kabir's first errors, prints her first label and finds her first bug (the pilot).
- **1.2 Installing Python and IDEs:** the dusty laptop from the storeroom. Meera installs Python, checks that it works, and chooses a real workbench (Jupyter Notebook, PyCharm or VS Code). An IDE beats a plain editor the way a dispensing counter beats a kitchen table.
- **1.3 Variables and data types:** Leela's labelled drawers (the drawer picture is reserved for this chapter). Meera stores a patient's name, weight and dose in labelled boxes and learns why a number, a decimal, text and yes/no are different kinds of value.
- **1.4 Type casting and operators:** "How many strips does this patient need?" Meera uses whole-number division and remainders so nobody leaves a tablet short. Comparisons answer True or False.
- **1.5 Input and output:** her counter tool starts asking questions (name? weight?). She learns that typed answers arrive as text, and she prints a tidy label with f-strings.
- **1.6 String operations:** Raj's messy stock entries. Meera trims, slices and searches text until the register reads cleanly, and Raj starts to soften.
- **1.7 Libraries and pip:** "Don't make every tablet from scratch." Meera brings ready-made code onto Python's shelf. Leela recommends her for a placement on the hospital ward.

### Unit II: Control Structures & Functions · *The Ward* (District hospital medicine ward, winter)
- **2.1 if, if-else and if-elif-else:** "Is 38.6 °C a fever?" For the first time, the amber bar skips lines.
- **2.2 Nested conditions:** child or adult first, then weight. One question lives inside another.
- **2.3 for loops:** a 30-day dosing chart without 30 print lines. The amber bar loops back up for the first time.
- **2.4 while loops, break and continue:** "How long until the drug is gone?" Halving by half-life until it is below a limit, and making sure every loop ends.
- **2.5 Functions:** write the dose formula once and use it everywhere, as Meera's "recipe card" for the ward.
- **2.6 Project: Dosage and BMI calculators:** Meera builds two small tools the ward uses (BMI categories, and Young's and Clark's rules) with safety checks for every patient.

### Unit III: Data Structures & File Handling · *The Records* (hospital pharmacy store and records, then a first visit to the QC lab)
- **3.1 Lists, indexing and slicing:** a week of blood-pressure readings in one list, counted from zero.
- **3.2 Tuples and dictionaries:** the formulary looked up by drug name, not by position.
- **3.3 Operations on lists and dictionaries:** the store counter's queue, the cart, and the closing-time reorder list.
- **3.4 NumPy arrays:** a trial's doses converted in a single line instead of a loop.
- **3.5 Reading and writing CSV files:** the Export button behind every billing system, and what's really inside `stock.csv`.
- **3.6 Structured healthcare datasets:** every OPD visit is a row. Meera finds group averages, catches impossible values, and removes identifiers to protect patients.
- **3.7 Working with a pharmaceutical dataset:** "Release or reject?" Meera checks batch results against a specification. The QC lab invites her over.

### Unit IV: Data Handling with Pandas · *The QC Lab* (tablet factory QC lab, late winter, the neem's copper new leaves)
- **4.1 Series and DataFrames:** the register that knows its own medicines. Raj's register is reborn as a table, and his card moves to the laptop.
- **4.2 Reading CSV and Excel files:** nobody types the data in. The instruments export it.
- **4.3 Inspecting data:** look before you calculate, as a pharmacist reads the label before counting.
- **4.4 Cleaning data and missing values:** the file arrives dirty: duplicates, bad spellings, blanks.
- **4.5 Filtering and selecting data:** "Which batches can we release?" Conditions become masks.
- **4.6 Grouping and aggregation:** one number per drug for the monthly QA meeting.

### Unit V: Data Visualization with Matplotlib · *The Study* (clinical pharmacology unit, with returns to every place; spring into summer, the neem in blossom)
- **5.1 Line plots:** a stability study in the QC lab. *First show what a graph is*: points become a line you can read as a trend.
- **5.2 Histograms, scatter and box plots:** twenty tablet weights with no timeline. Spread, togetherness and outliers.
- **5.3 Labels, titles and legends:** a chart for a ward doctor must stand on its own: units, legend, honest axes.
- **5.4 Concentration–time curves:** the PK study. A volunteer takes a dose, the samples come in, and the c3 curve (with its molecule glyph) comes true: Cmax, Tmax, AUC, half-life.
- **5.5 ADR reporting rates:** the hospital's ADR monitoring centre. Counts versus rates, and why fairness needs a denominator.
- **5.6 Dissolution profiles:** back in the QC lab with six vessels, means, standard deviations and the Q rule.
- **5.7 Interpreting plots scientifically:** the finale. A chart can be true and still mislead. Meera presents her year's charts to Leela at four o'clock tea on the steps under the neem in blossom. Raj hands her his old NO ERRORS card.

---

## 8. Naming and fact rules

- **The story world is fictional:** no real towns, colleges, hospitals, companies, chains, people or brands of medicine. Patients have first names only (Ravi, Ananya). Doctors are never named. "Campus Pharmacy" is the pharmacy at Meera's (unnamed) college gate.
- **Retired names, never to appear in any script, card, sign or note:** the earlier pharmacy name and its tree, and the earlier name of the character now called Raj. `tools/build.py` blocks them.
- **Syllabus facts are stated as facts,** not as story elements: Guido van Rossum and 1991; C, Java, JavaScript; NumPy, Pandas, Matplotlib; Windows, macOS, Linux. Chat apps and word processors are *never* named ("the class group chat", "documents").
- **Campus Champ exists in the story** as the app Meera practises on. Its name appears only where the lesson content requires it (the welcome line of `first_program.py`).
- **Drug facts must be correct** and doses realistic. No PCI or university approval claims. "Pharmacist" is used only as Leela's job, never as a certificate title. Never say "coming soon" or make timing promises.

---

## 9. Continuity log (update after every chapter)

- **1.1:** Story time is day 1 (a college holiday: c1–c4, morning to evening rush) and day 2 (Saturday: w1, e1, p1–p3, ending with four o'clock tea in r2).
  - Meera's notebook holds PROGRAM, PROGRAMMING LANGUAGE, CODE, HIGH-LEVEL, OPEN SOURCE, LIBRARY, PORTABLE (cross-platform), INTERPRETER (+ interpreted language; so: easy to test and debug), RUN, OUTPUT, COMMENT, print(), STRING, *, ERROR, SYNTAX, SYNTAX ERROR, BUG, DEBUGGING and CASE-SENSITIVE.
  - Three pink slips have been used. EXAM NOTE stickies on the board: object-oriented programming (the glucometer), source code → bytecode → Python Virtual Machine, dynamically typed.
  - Raj's card is face down (since e1). Kabir has seen three red messages (name error, syntax error, curly quotes).
  - Leela has given Meera the old laptop (the setup for 1.2). Leela's STOCK SHEET printout hangs by the billing computer.
  - Season: early monsoon; ripe yellow neem fruits on the steps.
