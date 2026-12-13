# CANONICAL SOURCE for the Line by Line chapter 1.1 scripts.
# Edit here, never in 1-1/*.md or 1-1/episodes.json: build.py regenerates both from this file,
# runs every code block through runner_copy.py (a copy of the Campus Champ runner's error
# formatting), and fails if any on-screen output differs from what Python prints.
#
# Beat fields: who, say, screen, [code], [hl] (1-based line), [out] (list of lines revealed
# at this beat), [hold] (minimum seconds on screen), [pause] (silence after the line),
# [part] (Pickup / Problem / Picture / Name / Code / Payoff / Hook ...).

CODE_FIRST = (
    '# My first Python program\n'
    'print("Welcome to Campus Champ!")\n'
    'print("Drug: Paracetamol")\n'
    'print("Strength:", 500, "mg")\n'
    'print("Daily dose:", 500 * 3, "mg")'
)
CODE_C4 = (
    'print("Drug: Paracetamol")\n'
    'print("Strength:", 500, "mg")\n'
    'print("Daily dose:", 500 * 3, "mg")'
)
CODE_C4_SWAP = (
    'print("Daily dose:", 500 * 3, "mg")\n'
    'print("Drug: Paracetamol")\n'
    'print("Strength:", 500, "mg")'
)
CODE_NAMEERR = (
    'print("Patient: Ravi")\n'
    'print("Weight:", weight)\n'
    'print("Dose calculated")'
)
CODE_SYNTAX = (
    'print("Line 1")\n'
    'print("Line 2"\n'
    'print("Line 3")'
)
CODE_SYNTAX_FIXED = (
    'print("Line 1")\n'
    'print("Line 2")\n'
    'print("Line 3")'
)
CODE_NOQUOTES = 'print(Paracetamol)'
CODE_CURLY = 'print(“Good morning”)'
CODE_STRAIGHT = 'print("Good morning")'
CODE_INDENT = (
    'print("Drug: Paracetamol")\n'
    '  print("Strength: 500 mg")'
)
CODE_INDENT_FIXED = (
    'print("Drug: Paracetamol")\n'
    'print("Strength: 500 mg")'
)
CODE_ONELINE = 'print("Drug: Paracetamol")'
CODE_P3_STARTER = 'Print("Drug: Amoxicillin")'      # must equal tasks[t3].starterCode
CODE_P3_FIXED = 'print("Drug: Amoxicillin")'
HELLO_TARGET = 'Hello, I am a future pharmacist!'  # must equal tasks[t1].expectedOutput
LABEL_TARGET = (                                     # must equal tasks[t2].expectedOutput
    '======== CAMPUS PHARMACY ========\n'
    'Patient   : Ananya\n'
    'Drug      : Amoxicillin\n'
    'Strength  : 250 mg\n'
    'Frequency : 3 times a day\n'
    'Daily dose: 750 mg\n'
    '================================='
)

C_PROGRAM = (
    '#include <stdio.h>\n'
    '\n'
    'int main(void) {\n'
    '    printf("Drug: Paracetamol\\n");\n'
    '    return 0;\n'
    '}'
)

BITS = ('01000100 01110010 01110101 01100111 00111010 00100000 01010000 01100001 '
        '01110010 01100001 01100011 01100101 01110100 01100001 01101101 01101111 01101100')

DIM_LAST = ("Errors in practice setups: show the red strip, dim every line except the last, "
            "and enlarge the last line.")

EPISODES = []

# ---------------------------------------------------------------- c1
# Narrator-led, Kurzgesagt-like style approved 2026-12-09 (engine: ../engine/episodes/1-1/c1.js).
EPISODES.append(dict(
    bite='c1', title='What is a program?',
    idea='A program is a list of clear instructions, written in order, that a computer follows exactly: a prescription written for a computer.',
    check='MCQ: "A program is most like which of these?"',
    covers='learn 1 (program); glossary Program; exam short Q1; groundwork for bug = wrong result (10 tablets) and for video 2 (computers cannot read English).',
    setting='A small planet in a deep indigo sky; a friendly computer. Narrator only.',
    beats=[
        dict(part='Episode 1', who='host',
             say='Right now, all around you, machines are following instructions.',
             screen='Deep indigo sky over a small purple planet. Rows of coloured instruction bars stream across the sky.'),
        dict(part='Episode 1', who='host',
             say='The billing screen at the pharmacy counter. The glucometer that reads your blood sugar. The phone in your hand.',
             screen='On each phrase a machine pops onto the planet: a Campus Pharmacy billing screen (bill total Rs 105), a pink glucometer reading 112 mg/dL, a phone with a reminder.'),
        dict(part='Episode 1', who='host',
             say='Every one of them has a computer inside. And every computer works the same way.',
             screen="A glowing mint computer chip appears inside each machine; on the second sentence the three chips pulse together and the camera dives into the glucometer's chip."),
        dict(part='Episode 1', who='host',
             say='This is a computer.',
             screen='The friendly computer (purple monitor with a face) pops up on the planet.'),
        dict(part='Episode 1', who='host',
             say='It can do a million sums before you blink. It never gets tired. It never gets bored.',
             screen='Numbers burst out of its screen; a counter runs to 1,000,000 sums. A tired person walks in, yawns and walks off; the computer stays bright.'),
        dict(part='Episode 1', who='host',
             say='But it has one big weakness. It cannot guess.',
             screen='The computer looks worried; a big amber question mark pops above it.'),
        dict(part='Episode 1', who='host',
             say='Tell it, make a label, and it just freezes. Which drug? How much? How often? It has no idea.',
             screen="A 'Make a label.' bubble flies in and hits the screen; the computer freezes with frost on its corners. Amber bubbles pop on each question: Which drug? How much? How often?"),
        dict(part='Episode 1', who='host',
             say='Now give it clear steps. Write the drug name. Write the dose. Work out how often. Print the label.',
             screen='Four coloured step blocks pop in, one per step, each sending a pulse into the computer.'),
        dict(part='Episode 1', who='host',
             say='And it does it perfectly. Every single time.',
             screen='A Campus Pharmacy label slides out; three more pile up on it. Sparkles.'),
        dict(part='Episode 1', who='host',
             say='But here is the catch. It does exactly what you write. Nothing more. Nothing less.',
             screen="The four steps again, step 2 reading 'Write the dose: 1 tablet'. Pulses run into the happy computer. 'Nothing more.' and 'Nothing less.' appear at the top."),
        dict(part='Episode 1', who='host',
             say='Smudge one step, so the dose says ten tablets instead of one. The computer does not stop. It does not ask. It just prints it.',
             screen="An ink drop splats on step 2, which now reads 10 tablets (in red). The computer keeps smiling; a question mark is crossed out; the label prints 'Take 10 tablets'."),
        dict(part='Episode 1', who='host',
             say='A pharmacist would catch that mistake. A computer never will. So every step must be clear, and every step must be right.',
             screen="A pharmacist in a white coat walks in, frowns, a red '!' pops; the wrong dose is boxed in red. A music note bobs over the oblivious computer. On 'every step must be right' the dose returns to 1 and every step gets a mint tick."),
        dict(part='Episode 1', who='host',
             say='That list has a name. A program. A list of clear instructions, written in order, that a computer follows exactly.',
             screen="The four steps with a bracket; PROGRAM pops in letter by letter with a 'New word' tag; the definition lights up keyword by keyword (clear instructions, in order, exactly)."),
        dict(part='Episode 1', who='host',
             say='Sound familiar? You have seen one at every pharmacy counter. A prescription.',
             screen="Pharmacy shelves; a Campus Pharmacy prescription card rises, its three lines lighting up; an amber 'A prescription' pill."),
        dict(part='Episode 1', who='host',
             say='Clear steps. In order. Followed exactly.',
             screen='Three ticked pills pop beside the card: Clear steps, In order, Followed exactly.'),
        dict(part='Episode 1', who='host',
             say='A prescription is written for a patient. A program is written for a computer.',
             screen="Split screen: prescription to patient ('written for a patient'), steps to computer ('written for a computer')."),
        dict(part='Episode 1', who='host',
             say='But there is one problem. We wrote our steps in English, and a computer cannot read English. So how do we talk to it?',
             screen='The English steps (tagged English) turn into symbol noise as they reach the worried computer; an amber pill at the top: How do we talk to it? Fade out.'),
    ]))

# ---------------------------------------------------------------- c2
# Narrator-led, same style as Episode 1 (engine: ../engine/episodes/1-1/c2.js). Picks up c1's closing question.
EPISODES.append(dict(
    bite='c2', title='What is a programming language?',
    idea='Inside, a computer only works with switches, off and on, written as zeros and ones. People cannot write in those, and computers cannot read English, so we use a programming language: a strict language people can write and a computer can carry out. Instructions written in one are called code.',
    check='MCQ: "Why do we write programs in a programming language and not in plain English?" Answer: computers do not understand English.',
    covers='learn 1 (programming language); explanation "What is a programming language?" (C, Java, JavaScript, Python); glossary Code, Programming language; exam short Q1 groundwork (strict rules); hands over to video 3 (why Python) and video 4 (how the words get across).',
    setting='The same small planet in a deep indigo sky; the friendly computer. Narrator only.',
    beats=[
        dict(part='Episode 2', who='host',
             say="Here are our steps, in plain English. Let's send them to the computer.",
             screen='The four coloured English step blocks from Episode 1 sit on the left of the planet; the friendly computer waits on the right. The blocks lift off and fly towards it.'),
        dict(part='Episode 2', who='host',
             say='Nothing. Every word bounces right off.',
             screen='Each block hits the screen with a boing and bounces back as a spray of amber question marks. The computer blinks, confused.'),
        dict(part='Episode 2', who='host',
             say='Because deep inside, a computer does not understand any language we speak. Not English. Not Hindi. Not Kannada.',
             screen='The camera dives into the computer screen. Three white language tags pop up and are crossed out one by one: English, Hindi, Kannada.'),
        dict(part='Episode 2', who='host',
             say='Inside, there are only tiny switches. Billions of them. Each one is either off, or on.',
             screen='A glowing grid of tiny switches stretches into the distance, rippling off and on. One big switch in front flips: off (dark), on (lit).'),
        dict(part='Episode 2', who='host',
             say="Off is written as zero. On is written as one. That's the computer's whole alphabet.",
             screen="A 0 lands on the dark switch, a 1 on the lit one; every switch in the grid gets its 0 or 1. A mint pill: the whole alphabet, 0 1."),
        dict(part='Episode 2', who='host',
             say='Even a single word, like Paracetamol, becomes a long row of zeros and ones.',
             screen='The word Paracetamol rises above the grid; each letter flips into its real eight-digit code (ASCII), one row per letter.'),
        dict(part='Episode 2', who='host',
             say='Now imagine writing a whole label like this. Every switch, by hand. Nobody can work like that.',
             screen='The digits multiply into a wall that fills the sky. A small person with a pencil stands at its foot, sweating, then drops the pencil.'),
        dict(part='Episode 2', who='host',
             say='So here is the problem. We cannot write in zeros and ones. And the computer cannot read English.',
             screen='Two cliffs with a deep gap between. Left: a person with an English bubble (Print the label). Right: the computer, its screen full of 0 and 1. A red-free, dark gap; small rocks fall into it.'),
        dict(part='Episode 2', who='host',
             say='We need a bridge.',
             screen='A dashed outline of a bridge sketches itself across the gap.'),
        dict(part='Episode 2', who='host',
             say='That bridge is a programming language. A language with strict rules, that people can write, and a computer can carry out.',
             screen="The bridge builds itself plank by plank, each plank a short code-like word. A 'New word' tag, then PROGRAMMING LANGUAGE and its simple meaning: a language with strict rules, for writing instructions a computer can carry out."),
        dict(part='Episode 2', who='host',
             say='Strict, like a prescription. Every word, every mark, has exactly one meaning. No guessing.',
             screen="The Campus Prescription card from Episode 1 floats beside the bridge; its lines and the bridge's planks click into exact slots. A mint pill: No guessing."),
        dict(part='Episode 2', who='host', code=CODE_ONELINE, hl=1,
             say='Here is one line, written in a programming language.',
             screen='One line of Python types itself onto a dark code tile in the middle of the bridge (see code). It is not run.'),
        dict(part='Episode 2', who='host', code=CODE_ONELINE, hl=1,
             say='Look closely. You can almost read it. Print. Drug, Paracetamol.',
             screen="A glow sweeps along the line: print lights up, then the words Drug: Paracetamol."),
        dict(part='Episode 2', who='host', code=CODE_ONELINE, hl=1,
             say='Instructions written in a programming language are called code. When people say writing code, this is what they mean.',
             screen="A 'New word' tag, then CODE and its simple meaning: instructions written in a programming language. A small hand types a second line beneath, which fades again."),
        dict(part='Episode 2', who='host',
             say="And there isn't just one bridge. There's C. Java. JavaScript. And Python.",
             screen='Pull back wide: four bridges in four colours stretch across the same gap at different heights, each with its name: C, Java, JavaScript, Python.'),
        dict(part='Episode 2', who='host',
             say='Different bridges, same job. Each one carries our instructions across, to the zeros and ones.',
             screen='Little coloured instruction pulses travel across every bridge into the computer, which turns each into a burst of 0 and 1 sparks.'),
        dict(part='Episode 2', who='host',
             say='In fact, there are hundreds of programming languages. So why is Python the one in your syllabus?',
             screen='Dozens of small language names rise like lanterns into the sky. Python glows and rises to the front; an amber pill at the top: Why Python? Fade out.'),
    ]))

# ---------------------------------------------------------------- c3
# Narrator-led, same style as Episodes 1 and 2 (engine: ../engine/episodes/1-1/c3.js). Picks up c2's closing question.
EPISODES.append(dict(
    bite='c3', title='Why Python?',
    idea='Python, created by Guido van Rossum and first released in 1991, is on the syllabus because it is simple and readable, high-level, free and open source, full of ready-made libraries, portable, and used across pharmacy: drug design, clinical trials, pharmacokinetics, pharmacovigilance and automation.',
    check='MCQ: "Which of these is a reason Python is in your syllabus?" Answer: it reads almost like English, and it is free to use.',
    covers='learn 2; explanation "Why Python?" (Guido van Rossum, 1991, popular, English-like, free, libraries, pharmacy uses); glossary Library; exam long Q features 1, 3, 4, 5, 6, 8 and applications 1-6 (feature 2, interpreted, is Episode 4).',
    setting='The same small planet in a deep indigo sky. Narrator only.',
    beats=[
        dict(part='Episode 3', who='host',
             say="Hundreds of programming languages. Your syllabus picked one. Let's find out why.",
             screen='The language lanterns from Episode 2 drift in the sky; they part, and Python glows in the middle under the amber pill: Why Python?'),
        dict(part='Episode 3', who='host',
             say='First, a quick test. Show one drug name on the screen.',
             screen='A small task card drops in: Show this on the screen, and below it the target: Drug: Paracetamol.'),
        dict(part='Episode 3', who='host',
             say='Here is how C does it. All this, for one line of output.',
             screen='A dark code tile titled C types the full C program (valid C; show exactly):\n' + C_PROGRAM + '\nA lilac bracket wraps all six lines.'),
        dict(part='Episode 3', who='host', code=CODE_ONELINE, hl=1, out=['Drug: Paracetamol'],
             say='And here is Python. One line, that reads almost like English.',
             screen='A second tile titled Python, beside the C tile: the single line types itself (see code), and its output appears beneath it. Pills: C, 6 lines; Python, 1 line.'),
        dict(part='Episode 3', who='host',
             say='That is reason one. Python is simple and readable. Easy to learn, and easy to fix.',
             screen='A tall checklist panel slides in on the right, headed WHY PYTHON. First tick: Simple and readable.'),
        dict(part='Episode 3', who='host',
             say="Python was created by Guido van Rossum, and first released in 1991. Today, it's one of the most popular languages in the world.",
             screen='A white name card fills in like a drug label: PYTHON / Created by: Guido van Rossum / First released: 1991. A bar of language popularity rises; Python reaches the top.'),
        dict(part='Episode 3', who='host',
             say="Fun fact. It's named after a comedy show, not the snake.",
             screen='A cartoon snake slides onto the card; a small comedy mask floats in and politely nudges it off.'),
        dict(part='Episode 3', who='host',
             say="Reason two. It's high-level. You think about medicines and doses, not about the machine's memory.",
             screen='A tall tower: the switches and 0 and 1 at the bottom (the machine), the person at the top with a medicine box and a dose card; Python sits high, next to the person. Tag: HIGH-LEVEL. Second tick: High-level.'),
        dict(part='Episode 3', who='host',
             say="Reason three. It's free, and open source. Anyone can use it, share it, and even improve it.",
             screen='A price tag swings in: ₹0. Three small arrows pop around the Python card: use, share, improve. Third tick: Free and open source.'),
        dict(part='Episode 3', who='host',
             say="Reason four. Libraries. Ready-made toolkits, so you don't build everything yourself.",
             screen="A shelf slides in. 'New word' tag, then LIBRARY and its simple meaning: ready-made code you can use in your own programs. Fourth tick: Libraries."),
        dict(part='Episode 3', who='host',
             say='NumPy for calculations. Pandas for tables of data. Matplotlib for graphs.',
             screen='Three boxes land on the shelf one by one as each is named: NumPy (a grid of numbers), Pandas (a small table), Matplotlib (a little line graph).'),
        dict(part='Episode 3', who='host',
             say="Reason five. It's portable. The same program runs on Windows, Mac, and Linux.",
             screen='Three computers in a row, tagged Windows, macOS and Linux. The one-line Python tile hops onto each in turn, and each prints Drug: Paracetamol. Fifth tick: Portable.'),
        dict(part='Episode 3', who='host',
             say='For your exam, add two more. It supports object-oriented programming. And it has a huge community, so help is always close.',
             screen='A yellow EXAM NOTE sticky lands on the checklist, adding two rows: Object-oriented, Large community. Tiny figures pass help bubbles across the planet.'),
        dict(part='Episode 3', who='host',
             say='But the biggest reason? Pharmacy uses Python. Every single day.',
             screen='The checklist slides away. One small teal molecule glyph (three linked rings) appears in the middle; it will travel through every scene that follows.'),
        dict(part='Episode 3', who='host',
             say='Follow one new medicine. Python and machine learning help design it on the computer.',
             screen='The glyph spins on a big screen among other molecules; most fade, ours glows. Tag: Drug design and AI.'),
        dict(part='Episode 3', who='host',
             say="In the clinical trial, Python cleans and sums up every patient's data.",
             screen='A messy pile of patient cards straightens into a tidy table with the glyph at its head. Tag: Clinical trials.'),
        dict(part='Episode 3', who='host',
             say='In the body, it plots the drug level rising and falling, to find C max and T max.',
             screen='The glyph rides a concentration and time curve as it draws itself. A dot pulses at the peak: Cmax. A dashed line drops to the time axis: Tmax. Tag: Pharmacokinetics.'),
        dict(part='Episode 3', who='host',
             say='After launch, it spots safety signals in side-effect reports.',
             screen='Small report cards stack up; a cluster lights up with a bright white outline and links into a pattern (not red: red is only for Python errors). Tag: Pharmacovigilance.'),
        dict(part='Episode 3', who='host',
             say='And at the counter, it prints the label.',
             screen='A label printer slides a Campus Pharmacy label out; the glyph lands on it. Tag: Automation.'),
        dict(part='Episode 3', who='host',
             say='Not just a computer subject. A pharmacy skill.',
             screen='All five scene tags gather around the label; big words: A pharmacy skill.'),
        dict(part='Episode 3', who='host',
             say='So we write one line of Python. But who actually reads it, and in what order?',
             screen='The one-line Python tile slides towards the friendly computer; a small glowing reader dot hovers at the start of the line, waiting. Amber pill: How does Python run a program? Fade out.'),
    ]))

# ---------------------------------------------------------------- c4
# Narrator-led, same style as Episodes 1-3 (engine: ../engine/episodes/1-1/c4.js). Picks up c3's closing question.
EPISODES.append(dict(
    bite='c4', title='How does Python run a program?',
    idea='The interpreter reads your code and runs it one line at a time, from top to bottom, like a pharmacist reading a prescription.',
    check='Fill in the blank: "The ___ reads your code and runs it one line at a time, from top to bottom." Answer: interpreter.',
    covers='learn 3; explanation "How does Python run a program?" + Interpreter callout; glossary Interpreter, Run, Output; exam short Q2 (source code, statement by statement, interpreted language); feature 2 (interpreted; bytecode and Python Virtual Machine).',
    setting='The same small planet in a deep indigo sky. Narrator only.',
    beats=[
        dict(part='Episode 4', who='host',
             say='We write a line of Python. But who reads it, and in what order?',
             screen='The one-line Python tile and the amber reader dot from the end of Episode 3; the dot waits at the start of the line. Amber pill: How does Python run a program?'),
        dict(part='Episode 4', who='host',
             say='Start with something you already read every day. A prescription.',
             screen='A paper prescription slides in and lies flat: Rx / 1. Paracetamol 500 mg / 2. Take 1 tablet / 3. 3 times a day, after food.'),
        dict(part='Episode 4', who='host',
             say='A pharmacist reads the first line, and acts on it. Then the next. Then the next.',
             screen='An amber glow sits under line 1; a Paracetamol box pops up beside it. The glow steps to line 2; a strip with one tablet cut off. Line 3; a label writes itself: 3 times a day, after food.'),
        dict(part='Episode 4', who='host',
             say='Never two lines at once. Never out of order.',
             screen='Lines 1 and 3 try to glow together: a soft shake, and only line 1 keeps the glow. Line 3 tries to jump above line 1 and slides back into place.'),
        dict(part='Episode 4', who='host', code=CODE_C4,
             say='Python runs a program the same way. Here is a small one.',
             screen='A dark code tile with the program (see code), a Run button, and an empty Output strip below. The amber reader dot waits above line 1.'),
        dict(part='Episode 4', who='host', code=CODE_C4, hl=1, out=['Drug: Paracetamol'],
             say='Press Run. Python reads the first line, and carries it out.',
             screen='Run is pressed. The dot becomes an amber bar on line 1 (the same amber as the prescription glow). The first output line types itself onto the strip.'),
        dict(part='Episode 4', who='host', code=CODE_C4, hl=2, out=['Strength: 500 mg'],
             say='Then it moves down to the next line.',
             screen="The amber bar slides to line 2 with a soft 'tick'. The next output line appears."),
        dict(part='Episode 4', who='host', code=CODE_C4, hl=3, out=['Daily dose: 1500 mg'], pause=1.0,
             say='Then the last. One line at a time, from top to bottom.',
             screen='The bar slides to line 3; the last output line appears. The prescription slides back in beside the code: its glow and the amber bar step down together.'),
        dict(part='Episode 4', who='host', pause=1.2,
             say='The part of Python that does this reading has a name. The interpreter.',
             screen="'New word' tag, then INTERPRETER and its meaning: the part of Python that reads your code and carries it out, one line at a time."),
        dict(part='Episode 4', who='host',
             say='Remember the bridge to the zeros and ones? The interpreter walks each line across it, one at a time.',
             screen="The bridge from Episode 2: code on one side, the computer's switch grid on the other. The amber bar carries one line across; a ripple of 0 and 1 lights runs through the grid. Then the next line."),
        dict(part='Episode 4', who='host',
             say="Because Python works this way, it's called an interpreted language.",
             screen='A tag hangs under the INTERPRETER card: Python = an interpreted language.'),
        dict(part='Episode 4', who='host',
             say='Running a program is also called executing it.',
             screen='The Run button glows; a tag appears beside it: RUN = EXECUTE.'),
        dict(part='Episode 4', who='host',
             say='And whatever it shows on the screen is called the output.',
             screen='The Output strip glows; its title reads OUTPUT.'),
        dict(part='Episode 4', who='host', code=CODE_C4_SWAP, hl=1, out=['Daily dose: 1500 mg'],
             say='Now, a small experiment. Move the last line to the top, and run it again.',
             screen='The last code line lifts out and slides up to the top; the other two move down (see code). The output strip clears. Run. The amber bar starts at the new top line; the daily dose prints first.'),
        dict(part='Episode 4', who='host', code=CODE_C4_SWAP, hl=2, out=['Drug: Paracetamol'],
             say='This time, the daily dose comes out first.',
             screen='The bar moves to line 2; the drug name prints.'),
        dict(part='Episode 4', who='host', code=CODE_C4_SWAP, hl=3, out=['Strength: 500 mg'], pause=1.0,
             say="Python never rearranges your lines. It follows them in the order you wrote them.",
             screen='The bar moves to line 3; the strength prints. Thin amber threads link each output line to the code line that made it.'),
        dict(part='Episode 4', who='host',
             say='Just like a label. Write it out of order, and it reads out of order.',
             screen='A Campus Pharmacy label beside the strip, printed in the same jumbled order; a small lilac question mark over it. The lines slide back to the right order and the question mark fades.'),
        dict(part='Episode 4', who='host',
             say='For your exam, a few more words. The code you write is called source code.',
             screen='A yellow EXAM NOTE sticky lands. The code tile gets a small tag: SOURCE CODE.'),
        dict(part='Episode 4', who='host', pause=0.8,
             say='Python checks the whole program first. Then it runs it, statement by statement. A statement is just one instruction.',
             screen='A quick light sweeps down the whole code tile without stopping (CHECK). Then the amber bar steps line by line again. Sticky row: Statement = one instruction.'),
        dict(part='Episode 4', who='host', pause=1.0,
             say='Inside, Python turns your code into a compact form called bytecode. The Python Virtual Machine then carries it out.',
             screen='The code tile folds into a small dense card of tiny symbols, labelled BYTECODE, which slides into a small friendly engine labelled PYTHON VIRTUAL MACHINE; inside it, the amber bar steps through. Sticky row: Source code → bytecode → Python Virtual Machine.'),
        dict(part='Episode 4', who='host',
             say='So remember this. The interpreter reads your code, and runs it one line at a time, from top to bottom.',
             screen='The prescription and the code tile side by side again, both glows stepping down in sync. Big words: One line at a time. Top to bottom.'),
        dict(part='Episode 4', who='host', hold=4, pause=1.5,
             say="Next, a longer program. You'll watch every line run, and meet a line that Python skips completely.",
             screen='A five-line program tile appears dimmed; the amber bar glides straight past its first line without stopping. Amber pill: Watch it run. Fade out.'),
    ]))

# ---------------------------------------------------------------- w1
# Narrator-led, same style as Episodes 1-4 (engine: ../engine/episodes/1-1/w1.js). Picks up c4's closing promise.
EPISODES.append(dict(
    bite='w1', title='Watch it run',
    idea='Watching a real program run: Python carries out the lines in order, top to bottom, so the output comes out in the order the lines are written (with #, print, strings, commas and * explained on the way).',
    check='Parsons: put the four print lines in order so the label shows the welcome, then the drug, the strength and the daily dose.',
    covers='walkthrough (all steps, keyTerms Comment, print(), String, *); glossary print(), String, Comment; exam feature 7 (dynamically typed); quiz 4 and 5; daily dose = strength x times a day.',
    setting='The same small planet in a deep indigo sky. Narrator only.',
    beats=[
        dict(part='Episode 5', who='host', code=CODE_FIRST,
             say="Here's the longer program we promised. Let's run it, and watch every line.",
             screen='The five-line code tile from the end of Episode 4, dimmed (see code), with its file name at the top: first_program.py. A Run button and an empty Output panel below. Amber pill: Watch it run.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST,
             say="Press Run. The first line starts with a hash sign. Watch the amber bar. It doesn't even stop.",
             screen='Run is pressed. The amber bar appears just above line 1 and glides straight past it with no tick and no pause; the hash sign glows while it passes and the line greys. The bar comes to rest on line 2. The Output panel stays empty.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, pause=1.0,
             say="That line is a note for people, like a pencil note in the margin of a prescription. Python skips it completely. A line like this is called a comment.",
             screen="Inset: the Campus Pharmacy prescription with a small pencil note in its margin, 'check stock'; the reading glow passes straight over it. 'New word' tag, then COMMENT (#): a note for people. Python skips it."),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=2, out=['Welcome to Campus Champ!'],
             say="Next line. And there it is, on the screen. That's what print does. It shows something on the screen.",
             screen='The amber bar lands on line 2 with a tick. The output line types itself onto the Output panel. The word print glows. Card: print(): shows text or numbers on the screen.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=2, pause=1.0,
             say='The words inside the quotes come out exactly as written. Every letter, every space, even the exclamation mark. Text inside quotes is called a string.',
             screen='The two quote marks on line 2 glow. The text between them lifts out and lands on the output line, matching it exactly; the exclamation mark lands last with a tiny bounce. Card: STRING: text inside quotes, shown exactly as written.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=3, out=['Drug: Paracetamol'],
             say='Next, the drug name. Notice, every print starts on a new line.',
             screen='The bar moves to line 3. The drug name prints on the next row of the Output panel; a small amber arrow points to the new row.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=4, out=['Strength: 500 mg'],
             say='This line has three items, separated by commas. Python shows them one after another, with a space between each.',
             screen='The bar moves to line 4. The three items inside the brackets pop apart like tablets on a tray, each outlined; the commas glow. They slide down and settle in a row on the Output panel with a small visible gap between each.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=4, pause=1.0,
             say="Look closely. The five hundred has no quotes. It's a number, not text. And Python works out which is which, all by itself.",
             screen='The number on line 4 glows pink with a small tag: number. The two quoted items glow orange with a small tag: text.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=4,
             say="For your exam, that has a name. Python is dynamically typed. You don't have to tell it what kind of value something is.",
             screen='A yellow EXAM NOTE sticky lands: Dynamically typed: Python works out by itself whether a value is a number or text.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=5,
             say='The last line has a small sum. The star sign means multiply.',
             screen='The bar moves to line 5. The star between the two numbers glows and briefly turns into a × sign, then back. Card: * means multiply.'),
        dict(part='Episode 5', who='host', code=CODE_FIRST, hl=5, out=['Daily dose: 1500 mg'], pause=1.0,
             say="The strength of a tablet, times three a day. Python works out the total first, and only then prints it.",
             screen="The prescription line '3 times a day, after food' ghosts in beside the 3, then fades. The sum lifts out, spins like a calculator wheel and becomes 1500; only then does the output line print. Tag: daily dose = strength × times a day."),
        dict(part='Episode 5', who='host', code=CODE_FIRST, pause=1.0,
             say='Four instructions, carried out in order, top to bottom. And a comment, quietly skipped.',
             screen='The bar fades. Thin amber threads link each print line to the output row it made; the comment line has no thread.'),
        dict(part='Episode 5', who='host',
             say='Now hold the output next to a real label. Line for line, they match.',
             screen='A Campus Pharmacy label slides in beside the Output panel. From the drug line down, the rows line up with the label, one by one, each with a small tick. The welcome row has no partner, and gets a small wink.'),
        dict(part='Episode 5', who='host',
             say='And if the lines were shuffled? The label would come out shuffled too. The order you write is the order you get.',
             screen='The four print lines (not the comment) shuffle on the code tile like cards, and the Output panel rebuilds in the shuffled order. Then they slide back into order and the output rebuilds the right way.'),
        dict(part='Episode 5', who='host', hold=4, pause=1.5,
             say='But what if one line has a mistake? Next time, Python gets stuck, and we learn to read what it tells us.',
             screen='One line of the program turns red and a red strip slides under the code tile; the friendly computer looks worried. Amber pill: When Python gets stuck. Fade out.'),
    ]))

# ---------------------------------------------------------------- e1
EPISODES.append(dict(
    bite='e1', title='When Python gets stuck',
    idea='When Python gets stuck it shows an error that says where and why: a name error stops at that line, a syntax error stops everything before it starts. Reading it, line by line, is debugging.',
    check='MCQ: a syntax error on line 2 of a three-line program; what happens to line 1? (It never runs.) It also prepares p1-p3 and the r2 check option about syntax errors.',
    covers='errors (intro, NameError example, SyntaxError example, Syntax callout); mistakes 4 (missing quotes); glossary Error, Syntax, Syntax error, Bug (stop or wrong result), Debugging; exam feature 2 (interpreted, so easy to test and debug); summary bullet 5.',
    setting='The same small planet in a deep indigo sky. Narrator only.',
    beats=[
        dict(part='Episode 6', who='host',
             say="So far, every program has run perfectly. Sooner or later, yours won't. And that's completely normal.",
             screen="The worried computer and the red strip from the end of Episode 5. Amber pill: When Python gets stuck. On 'normal' the computer's face relaxes."),
        dict(part='Episode 6', who='host',
             say="Think of a pharmacist with a prescription. Line one is clear, so she acts on it. Line two is smudged. She doesn't guess. She stops, right there, and asks.",
             screen="The Campus Pharmacy prescription: line 1 sharp, line 2 under a coffee smudge, line 3 sharp. The amber glow acts on line 1; at line 2 it stops and blinks, unmoving (no red: red is only for Python output). A small phone icon: call the doctor. Line 3 stays untouched, greyed."),
        dict(part='Episode 6', who='host', code=CODE_NAMEERR, hl=1, out=['Patient: Ravi'],
             say="Python does the same. Here's a program for a patient record. Press Run. The first line runs, and prints the patient's name.",
             screen="A three-line code tile (see code) with an Output panel below. Run. Amber bar on line 1; the output line appears."),
        dict(part='Episode 6', who='host', code=CODE_NAMEERR, hl=2,
             out=['Traceback (most recent call last):', '  File "program.py", line 2, in <module>', '    print("Weight:", weight)', '                     ^^^^^^', "NameError: name 'weight' is not defined"],
             say="On the next line, Python meets the word weight. Nobody ever told Python what weight means. So it stops, and the message turns red.",
             screen="Amber bar to line 2; it turns red on the word weight. The red message prints below the first output line (see output). The series' first red output: it lands calmly, with a soft low tone. The computer looks worried."),
        dict(part='Episode 6', who='host', code=CODE_NAMEERR, hl=3, pause=1.0,
             say="And the last line? It never runs at all.",
             screen="Line 3 greys out; a small grey tag beside it: never ran. Nothing more is added to the output."),
        dict(part='Episode 6', who='host', code=CODE_NAMEERR,
             say="This red message is called an error. It isn't Python being angry. It's Python pointing. Where? Look for the line number.",
             screen="'New word' tag, then ERROR: a message from Python: where it got stuck, and why. On the red message, the words line 2 glow amber with a label WHERE; the other lines dim."),
        dict(part='Episode 6', who='host', code=CODE_NAMEERR, pause=1.0,
             say="And why? Read the last line. Weight is not defined. Python doesn't know that word.",
             screen="The last line of the red message glows amber with a label WHY."),
        dict(part='Episode 6', who='host',
             say="A name error means Python found a word it doesn't know. So check that word, letter by letter.",
             screen="A chip lifts off the last line: NameError = a word Python doesn't know. The word weight slides under a magnifying glass, letter by letter."),
        dict(part='Episode 6', who='host', code=CODE_NOQUOTES, hl=1,
             out=['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    print(Paracetamol)', '          ^^^^^^^^^^^', "NameError: name 'Paracetamol' is not defined"],
             say="You get the same error if you forget the quotes around text. Without quotes, Python thinks Paracetamol is a name it should already know.",
             screen="Quick inset: a one-line program with no quotes around the drug name (see code); it runs and shows the output (see output). Two ghost quote marks drift in around the word and glow green, then the inset closes."),
        dict(part='Episode 6', who='host', code=CODE_SYNTAX,
             say="Now a different mistake. This program is missing a closing bracket.",
             screen="A new code tile (see code). Line 2's empty spot where the closing bracket should be pulses softly."),
        dict(part='Episode 6', who='host', code=CODE_SYNTAX,
             out=['  File "program.py", line 2', '    print("Line 2"', '         ^', "SyntaxError: '(' was never closed"],
             pause=1.0,
             say="Press Run. This time, nothing prints. Not even the first line.",
             screen="Run. The amber bar never appears. The Output panel shows only the red message (see output). A small grey tag over line 1: never ran."),
        dict(part='Episode 6', who='host',
             say="Remember? Python checks the whole program first, before it runs anything. A broken bracket means it can't even begin.",
             screen="Callback to Episode 4: a sweep runs down the whole code tile, checking; it catches on the missing bracket and stops with a soft thud. The CHECKED tag does not appear."),
        dict(part='Episode 6', who='host', pause=1.0,
             say="The grammar rules of a programming language are called its syntax. Breaking them is a syntax error. Python won't start until you fix it.",
             screen="'New word' tag, then SYNTAX: the grammar rules of a programming language: where brackets, quotes and commas go. Then SYNTAX ERROR: a writing mistake that breaks those rules; Python won't start until you fix it."),
        dict(part='Episode 6', who='host', code=CODE_SYNTAX_FIXED, out=['Line 1', 'Line 2', 'Line 3'],
             say="Put the bracket back, press Run, and every line runs.",
             screen="The closing bracket types itself onto line 2 (see code). Run. The amber bar steps down all three lines; all three outputs print. The computer smiles."),
        dict(part='Episode 6', who='host',
             say="A mistake in code is called a bug. Finding and fixing it is called debugging. You read line by line, the way a pharmacist checks a prescription.",
             screen="A tiny cartoon beetle scuttles out of the gap where the bracket was missing and off the edge of the tile. Cards: BUG: a mistake in your code that makes it stop or give a wrong result. DEBUGGING: finding and fixing bugs. A magnifying glass moves down the code line by line."),
        dict(part='Episode 6', who='host',
             say="Sometimes a bug doesn't stop the program at all. It just gives a wrong answer, like the label that said ten tablets.",
             screen="Callback to Episode 1: the cheerful computer printing the label 'Take 10 tablets'; the beetle sits on the 10."),
        dict(part='Episode 6', who='host', code=CODE_NAMEERR, pause=1.0,
             say="But when Python does stop, it points at the exact line. That's why an interpreted language is easy to test and debug.",
             screen="Back to the first red message; the WHERE label glows again on line 2, and the amber bar sits on that line in the code. EXAM NOTE sticky: Interpreted, so easy to test and debug: Python stops at the exact line."),
        dict(part='Episode 6', who='host', pause=1.0,
             say="So mistakes are normal. Read the message. It tells you exactly where to look.",
             screen="The red message, calm, with WHERE and WHY glowing. The computer gives a small nod."),
        dict(part='Episode 6', who='host', hold=5, pause=1.5,
             say="Next, it's your turn. You'll write a program yourself, from the very first line.",
             screen="An empty code tile with a blinking cursor on line 1. Amber pill: Your turn. Fade out."),
    ]))

# ---------------------------------------------------------------- p1
EPISODES.append(dict(
    bite='p1', title='Say hello',
    idea='Practice setup: the first program the learner writes alone, a one-line hello, checked character by character; one warning first (curly quotes). (No solution shown.)',
    check='Write: a program that prints exactly "Hello, I am a future pharmacist!"',
    covers='task t1; mistakes 2 (curly quotes); reading an error (where and why) from Episode 6.',
    setting='The same small planet in a deep indigo sky. Narrator only.',
    beats=[
        dict(part='Episode 7', who='host',
             say="Now it's your turn to write a program, from the very first line. Your task is to make the screen say this.",
             screen="Picks up from the end of Episode 6: the empty code tile and the amber pill Your turn. A task card slides in beside it: TASK 1 · Make the screen show exactly: " + HELLO_TARGET),
        dict(part='Episode 7', who='host',
             say="Exactly as written. The comma, the capital I, and the exclamation mark at the end all count.",
             screen="As each is named, it glows amber on the task card: the comma, the capital I, the exclamation mark."),
        dict(part='Episode 7', who='host',
             say="Why so strict? A label with one wrong letter is a wrong label. Your output gets checked the same way, character by character.",
             screen="A Campus Pharmacy label reading Paracetmol 500 mg: the missing letter is circled. Then the target sentence, with a small tick appearing under each character in turn."),
        dict(part='Episode 7', who='host', code=CODE_CURLY,
             out=['  File "program.py", line 1', '    print(“Good morning”)', '          ^', "SyntaxError: invalid character '“' (U+201C)"],
             say="One warning before you start. Here's a line copied from a chat message. Press Run, and it turns red.",
             screen="A chat bubble holding the line; it drops into the code tile (see code). Run. The red message prints (see output), with the soft low tone. The computer looks worried."),
        dict(part='Episode 7', who='host',
             say="Read the message. The little arrow points at the opening quote, and the last line says why: an invalid character.",
             screen="WHERE glows on the caret under the opening quote; WHY glows on the last line. The other lines dim."),
        dict(part='Episode 7', who='host',
             say="Chats and documents make curly quotes. Python only accepts straight ones, so type your quotes yourself.",
             screen="Zoom: a curly opening quote and a straight double quote, side by side and large. The curly one gets a soft grey cross; the straight one a green tick."),
        dict(part='Episode 7', who='host', code=CODE_STRAIGHT, out=['Good morning'],
             say="Straight quotes, press Run, and it works.",
             screen="The curly quotes in the tile swap for straight ones (see code). Run. The output prints (see output). The computer smiles."),
        dict(part='Episode 7', who='host', pause=1.0,
             say="You already know everything you need. And if it turns red, read where, and why.",
             screen="Three chips line up: print(), brackets, quotes around text. Then two small amber labels: WHERE, WHY."),
        dict(part='Episode 7', who='host', hold=4, pause=1.5,
             say="Your turn. Write it, run it, and check every character.",
             screen="The empty code tile: the starter line \"# Write your code below\" and a blinking cursor. A small PRACTICE badge appears in the corner, beside the task card. Hold."),
    ]))

# ---------------------------------------------------------------- p2
EPISODES.append(dict(
    bite='p2', title='Make a medicine label',
    idea='Practice setup: a real prescription and the seven-line label to print, with Python calculating the daily dose; spaces inside quotes count, spaces before a line stop Python. (No solution shown.)',
    check='Write: print the seven-line label exactly, with the daily dose calculated by Python (the code must contain 250 * 3).',
    covers='task t2; mistakes 3 (spaces at the start of a line, "for now"); reading an error (where and why) from Episode 6; multiply from Episode 5.',
    setting='The same small planet in a deep indigo sky. Narrator only.',
    beats=[
        dict(part='Episode 8', who='host',
             say="Your hello works. Now a real prescription comes in, for a little girl called Ananya.",
             screen="The Episode 7 tile: the hello in the Output panel with a green tick. It slides aside as a Campus Pharmacy prescription arrives: Patient: Ananya."),
        dict(part='Episode 8', who='host',
             say="Amoxicillin, two hundred and fifty milligrams. Three times a day.",
             screen="Close on the prescription: Patient: Ananya / Amoxicillin 250 mg / 3 times a day. Each line glows as it is read."),
        dict(part='Episode 8', who='host',
             say="Your task is to print her label, exactly as written. All seven lines.",
             screen="A task card: TASK 2 · Print this label exactly, with the label in a monospaced box:\n" + LABEL_TARGET + "\nThe seven lines tick in, one by one."),
        dict(part='Episode 8', who='host',
             say="Look at the daily dose. Don't work it out in your head. Let Python multiply, the way it did in Episode 5.",
             screen="The Daily dose line pulses; its number is hidden under a small amber box with a question mark. Beside it, a callback chip from Episode 5: 500 * 3 becomes 1500. The new sum itself is not shown."),
        dict(part='Episode 8', who='host',
             say="Now notice the spaces that line up the colons. Inside the quotes, spaces are part of the label, so copy them exactly.",
             screen="Faint dots appear in the spaces before each colon on the label; the colons line up in an amber column. A green tick."),
        dict(part='Episode 8', who='host', code=CODE_INDENT,
             out=['  File "program.py", line 2', '    print("Strength: 500 mg")', 'IndentationError: unexpected indent'],
             say="But spaces before a line are different. Press Run, and Python stops.",
             screen="A small code tile (see code): line 2 starts with two spaces, shown as two orange dots. Run. The red message prints (see output), with the soft low tone. The computer looks worried."),
        dict(part='Episode 8', who='host',
             say="Read the message. Line two starts with spaces, and the last line says why: unexpected indent.",
             screen="WHERE glows on line 2 in the message; WHY glows on the last line. The other lines dim."),
        dict(part='Episode 8', who='host', code=CODE_INDENT_FIXED, out=['Drug: Paracetamol', 'Strength: 500 mg'],
             say="So for now, start every line at the left edge. Then it runs.",
             screen="The orange dots slide away; line 2 snaps to the left edge (see code). Run. Both lines print (see output). The computer smiles."),
        dict(part='Episode 8', who='host', hold=4, pause=1.5,
             say="Your turn. Print the label, let Python do the sum, and check every character.",
             screen="The empty code tile with the starter line \"# Prescription label\" and a blinking cursor; the task card beside it; a PRACTICE badge. Hold."),
    ]))

# ---------------------------------------------------------------- p3
EPISODES.append(dict(
    bite='p3', title='Find the bug',
    idea='Practice setup: a one-line program with one bug; the learner debugs it with the method from Episode 6 (run, read where and why, check letter by letter). (No solution shown; the program is never run on screen.)',
    check='Fix the bug: Print("Drug: Amoxicillin") must print Drug: Amoxicillin.',
    covers='task t3 (mistakes 1 is named in r2, after the task); debugging method from Episode 6.',
    setting='The same small planet in a deep indigo sky. Narrator only.',
    beats=[
        dict(part='Episode 9', who='host',
             say="Your label printed perfectly. Now, a program with a bug in it.",
             screen="The Episode 8 label in an Output panel with a green tick; it slides aside. A task card arrives: TASK 3 · Fix it so it prints: Drug: Amoxicillin. Below it, a code tile with the starter program (see code). Do NOT run it on screen."),
        dict(part='Episode 9', who='host', code=CODE_P3_STARTER,
             say="It should print the drug name. It doesn't. Your job is to find out why, and fix it.",
             screen="Between the code tile and the goal output (Drug: Amoxicillin, drawn as a dashed ghost in an Output panel), a small amber question mark pulses."),
        dict(part='Episode 9', who='host',
             say="You already know how. Run it, read where and why, and check the line letter by letter.",
             screen="Three step chips appear in turn: Run · Read WHERE and WHY · Check letter by letter. On the last, the magnifying glass from Episode 6 glides evenly along the whole line without stopping anywhere."),
        dict(part='Episode 9', who='host',
             say="It's one small mistake. Fix it, press Run, and the drug name prints.",
             screen="The ghost output Drug: Amoxicillin glows softly as the goal. The bug itself is never pointed at."),
        dict(part='Episode 9', who='host', hold=4, pause=1.5, code=CODE_P3_STARTER,
             say="Your turn. Find the bug.",
             screen="The code tile with the starter program loaded (see code), cursor blinking, Output panel empty; the task card beside it; a PRACTICE badge. Hold."),
    ]))

# ---------------------------------------------------------------- r2
EPISODES.append(dict(
    bite='r2', title='Summary',
    idea='The chapter closes: Meera reads her notebook back over tea, naming case-sensitivity from the bug she found, and the next chapter is teased.',
    check='MCQ: "Which of these is true about Python?" Answer: the interpreter runs your code one line at a time, from top to bottom.',
    covers='summary bullets 1-5; mistakes 1 (Print, case-sensitive); glossary Case-sensitive; quiz 3; recap of everything above.',
    setting='Campus Pharmacy, then four o\'clock tea on the steps under the neem tree.',
    beats=[
        dict(part='Pickup', who='narrator',
             say="Meera found it. One capital letter. Print, with a capital P.",
             screen="Close on Meera's phone: the starter line from the last slip, with the capital P highlighted in amber."),
        dict(part='Code', who='narrator', code=CODE_P3_STARTER, hl=1,
             out=['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    Print("Drug: Amoxicillin")', '    ^^^^^', "NameError: name 'Print' is not defined. Did you mean: 'print'?"],
             say="To Python, a capital letter and a small letter are different letters. So Print, with a capital, is a word it doesn't know. Python even suggests the fix.",
             screen="Run the starter program as it was. The red message prints (see output); the word Print in the last line glows, then the suggestion at the end of the last line glows amber."),
        dict(part='Name', who='narrator', code=CODE_P3_FIXED, hl=1, out=['Drug: Amoxicillin'], pause=1.0,
             say="Python is case-sensitive. Small letters for print. Always.",
             screen="Meera changes the capital P to a small p (see code). Run. The output prints with a green tick. Notebook card: CASE-SENSITIVE — capital and small letters count as different. print works; Print doesn't."),
        dict(part='Setting', who='narrator',
             say="At four o'clock, there's tea on the steps under the neem tree. And Meera reads her notebook back, from the very first page.",
             screen="The pharmacy's front steps at the college gate. Late-afternoon light through the neem's small leaves; a few yellow neem fruits on the step. Leela, Meera, Raj and Kabir sit on the steps with steel tumblers of tea. Goli curls up beside the notebook. Meera opens her green notebook at page one."),
        dict(part='Recap', who='meera',
             say="A program is a list of clear instructions, in order, that a computer follows exactly. Like a prescription.",
             screen="Notebook page with Meera's doodle of the prescription and the PROGRAM card. The 'clear', 'in order', 'followed exactly' tags reappear, small."),
        dict(part='Recap', who='meera',
             say="Computers don't understand English. So we write in a programming language, one that both of us can understand.",
             screen="Page turn: the doodle of the bridge of code planks and the doctor's shorthand drawn as icons only (sun, sun, moon, with a tick under the moon; no digits); the PROGRAMMING LANGUAGE and CODE cards."),
        dict(part='Recap', who='meera',
             say="And Python reads almost like English. It's free, it has libraries, and pharmacy uses it more and more.",
             screen="Page turn: the doodle of Python's medicine label, with its five ticks, and the little molecule glyph."),
        dict(part='Recap', who='leela',
             say="And how does it run?",
             screen="Leela blows on her tea and raises an eyebrow."),
        dict(part='Recap', who='meera', pause=1.0,
             say="The interpreter runs my code one line at a time, from top to bottom.",
             screen="Page turn: the amber bar doodle stepping down a column of lines, with a tiny Raj passing a speech bubble in the margin; the INTERPRETER card glows warmly. Hold a beat on it."),
        dict(part='Recap', who='leela',
             say="And a line that starts with a hash?",
             screen="Leela draws a hash sign in the air with her tumbler."),
        dict(part='Recap', who='meera',
             say="A comment. Python skips it. It never shows on the screen.",
             screen="The COMMENT card, with the Episode 5 code card beside it; the comment line is greyed and has no line to the Output strip."),
        dict(part='Recap', who='meera',
             say="And print shows text and numbers on the screen. Text goes inside quotes. The star means multiply.",
             screen="The print(), STRING and * cards fan out in Meera's hand like a hand of playing cards."),
        dict(part='Recap', who='leela',
             say="And when Python gets stuck?",
             screen="Kabir, mid-sip, looks up."),
        dict(part='Recap', who='meera', pause=1.0,
             say="It tells me where, and why. A name error stops at that line. But a syntax error stops everything, before a single line runs.",
             screen="Two small doodles side by side: Kabir's first program with lines 2 and 3 stopped; Kabir's second program with every line greyed. Kabir nods, a little too hard."),
        dict(part='Payoff', who='narrator', pause=1.0,
             say="Only yesterday morning, Meera couldn't read a single line of code. Today she wrote a medicine label, and found her first bug.",
             screen="Montage of three images: Meera's blank English line on the billing computer from Episode 1; her finished label on the Output strip; the corrected print line with its green tick."),
        dict(part='Payoff', who='narrator',
             say="Even Raj looks impressed. Almost.",
             screen="Raj looks at the notebook, then back through the glass door at his register, its card still face down. He sighs, and gives Meera one slow, approving nod."),
        dict(part='Teaser', who='narrator',
             say="Then Leela ma'am brings something out from the storeroom. A dusty old laptop. Phones are fine for practice. But Meera is about to set up a real workbench of her own.",
             screen="Leela returns with an old laptop and blows dust off its lid; Goli sneezes. The chapter card fades in over the steps: Next chapter · 1.2 · Installing Python and IDEs."),
        dict(part='Teaser', who='leela', hold=4, pause=2.0,
             say="Bring your notebook.",
             screen="Leela hands Meera the laptop. Meera tucks her green notebook on top of it. A single neem leaf drifts down onto the cover. Fade out."),
    ]))
