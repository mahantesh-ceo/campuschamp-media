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
CODE_INDENT = (
    'print("Drug: Paracetamol")\n'
    '  print("Strength: 500 mg")'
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
EPISODES.append(dict(
    bite='c4', title='How does Python run a program?',
    idea='The interpreter reads your code and runs it one line at a time, from top to bottom, like a pharmacist reading a prescription.',
    check='Fill in the blank: "The ___ reads your code and runs it one line at a time, from top to bottom." Answer: interpreter.',
    covers='learn 3; explanation "How does Python run a program?" + Interpreter callout; glossary Interpreter, Run, Output; exam short Q2 (source code, statement by statement, interpreted language); feature 2 (interpreted; bytecode and Python Virtual Machine).',
    setting='Campus Pharmacy, the evening rush.',
    beats=[
        dict(part='Pickup', who='narrator',
             say="Who reads a line of Python, and in what order? Meera is about to find out at the counter.",
             screen="Dusk outside; the neem tree is dark against an orange sky. The shop lights are on. Meera stands at the end of the counter with her notebook, watching."),
        dict(part='Problem', who='narrator',
             say="The evening rush arrives. And Meera notices something about how Leela ma'am works.",
             screen="The bell rings again and again. Students from the college gate queue with customers. Leela takes a prescription from the first one and lays it flat."),
        dict(part='Picture', who='narrator', pause=1.0,
             say="She reads the first line, and acts on it. Then the next line. Then the next. Never two at once. Never out of order.",
             screen="Close on the prescription: 1. Paracetamol 500 mg  2. Take 1 tablet  3. Three times a day, after food. Leela's fingertip rests on line 1 and a soft amber glow appears under it; she takes a Paracetamol box. Her finger moves to line 2 (amber glow moves); she cuts the strip. Line 3; she writes the instruction on the label. The amber glow steps down one line at a time."),
        dict(part='Picture', who='leela',
             say="Top to bottom. One line at a time. That's how you never miss anything.",
             screen="Leela hands over the medicine and glances up at Meera."),
        dict(part='Code', who='narrator', code=CODE_C4,
             say="Python runs a program in exactly the same way. Here's a small one, on Meera's phone.",
             screen="Meera's phone, held in frame. The simple code screen: a dark code card showing the program (see code), a Run button below, and an empty Output strip (white, like label paper, perforated top edge). Nothing is highlighted yet."),
        dict(part='Code', who='narrator', code=CODE_C4, hl=1, out=['Drug: Paracetamol'],
             say="Meera presses Run. Python reads the first line, and carries it out.",
             screen="Meera taps Run. The same soft amber bar we saw under Leela's finger appears on line 1. The output line types itself onto the Output strip."),
        dict(part='Code', who='narrator', code=CODE_C4, hl=2, out=['Strength: 500 mg'],
             say="Then it moves down to the next line.",
             screen="The amber bar slides down to line 2 with a soft 'tick'. The next output line appears below the first."),
        dict(part='Code', who='narrator', code=CODE_C4, hl=3, out=['Daily dose: 1500 mg'], pause=1.0,
             say="And then the last one. One line at a time, from top to bottom.",
             screen="The amber bar slides to line 3. The last output line appears. Split screen for two seconds: Leela's finger glow on the prescription and the amber bar on the code, stepping down in sync."),
        dict(part='Name', who='narrator', pause=1.2,
             say="The part of Python that does this reading has a name. It's called the interpreter.",
             screen="The amber bar pulses gently. Notebook card: INTERPRETER — the part of Python that reads your code and carries it out, one line at a time."),
        dict(part='Picture', who='narrator',
             say="Remember Raj, standing in the middle, passing each sentence across, one at a time? The interpreter does that for your code. It takes each line, and gets it carried out, one at a time.",
             screen="Two matched pictures (this is the only meaning of the Raj picture in the series): on the left, Raj between the customer and Meera, sentence bubbles passing through him one at a time. On the right, the amber bar between the code card and the computer's switch grid; as each line passes through, a ripple of 0 and 1 lights flickers in the grid."),
        dict(part='Name', who='narrator',
             say="Because Python runs this way, it's called an interpreted language.",
             screen="Meera adds a line under her INTERPRETER card: Python = an interpreted language."),
        dict(part='Name', who='narrator',
             say="Running a program is also called executing it. And whatever it shows on the screen is called the output.",
             screen="The Run button glows; a tag appears beside it: RUN = EXECUTE. The Output strip glows; its title reads OUTPUT. Notebook cards: RUN — make the computer carry out your program (also called execute). OUTPUT — whatever your program shows on the screen."),
        dict(part='Code', who='narrator', code=CODE_C4_SWAP, hl=1, out=['Daily dose: 1500 mg'],
             say="Now Meera tries something. She cuts the last line, pastes it at the top, and presses Run again.",
             screen="Meera selects line 3, taps Cut, puts the cursor at the very start of line 1 and taps Paste (ordinary phone text editing; no line dragging). The lines now read as in the code. Output strip clears. Run. The amber bar starts at the new line 1; the daily dose prints first."),
        dict(part='Code', who='narrator', code=CODE_C4_SWAP, hl=2, out=['Drug: Paracetamol'],
             say="This time, the daily dose comes out first.",
             screen="Amber bar to line 2; the drug name prints."),
        dict(part='Code', who='narrator', code=CODE_C4_SWAP, hl=3, out=['Strength: 500 mg'], pause=1.0,
             say="Python doesn't rearrange anything. It follows your lines in the order you wrote them.",
             screen="Amber bar to line 3; the strength prints. The Output strip now reads in the new order; a soft amber outline links each output line to the code line that made it."),
        dict(part='Payoff', who='leela',
             say="Same as a label. Write it out of order, and it reads out of order.",
             screen="Leela leans over, cuts and pastes the line back to the bottom on Meera's phone, and hands it back."),
        dict(part='Name', who='narrator',
             say="One detail for your exam. The code you write is called source code.",
             screen="Yellow EXAM NOTE sticky pinned to the notice board. The code card gets a small tag: SOURCE CODE."),
        dict(part='Name', who='meera',
             say="Wait, so does it read the whole thing first?",
             screen="Meera looks up from the sticky, frowning a little."),
        dict(part='Name', who='leela', pause=0.8,
             say="It checks the whole thing first. Then it runs it, one line at a time.",
             screen="Leela runs her finger down a whole prescription once, quickly, without acting (checking). Then she goes back to the top and acts line by line, the amber glow under her finger."),
        dict(part='Name', who='narrator', pause=1.0,
             say="Inside, Python packs your program into a compact form called bytecode. A part called the Python Virtual Machine carries it out, one statement at a time. A statement is just one instruction.",
             screen="The code card folds itself into a small, dense card of tiny symbols (labelled BYTECODE), which slides into a small, friendly engine (labelled PYTHON VIRTUAL MACHINE). Inside the engine, the same amber bar steps through it, one statement at a time. Sticky text: Source code → checked → bytecode → Python Virtual Machine. Statement = one instruction."),
        dict(part='Payoff', who='narrator',
             say="For your everyday picture, remember this. The interpreter reads your code, and runs it one line at a time, from top to bottom.",
             screen="Back to the shop. Meera picks up a waiting prescription and reads it, fingertip moving down; the amber glow appears under her finger too. She looks up, delighted."),
        dict(part='Payoff', who='narrator', pause=1.0,
             say="Meera smiles. She's been reading like an interpreter all along.",
             screen="Meera's notebook page: INTERPRETER, with a tiny doodle of the amber bar and an arrow pointing down."),
        dict(part='Hook', who='leela', hold=5, pause=1.5,
             say="Tomorrow, a longer program. You'll watch every line run. And one line, Python won't even look at.",
             screen="Leela taps a five-line program on her own phone, then pockets it before Meera can see. Shutter coming down; Goli trots off under the neem. End card: Next · Watch it run."),
    ]))

# ---------------------------------------------------------------- w1
EPISODES.append(dict(
    bite='w1', title='Watch it run',
    idea='Watching a real program run: Python carries out the lines in order, top to bottom, so the output comes out in the order the lines are written (with #, print, strings, commas and * explained on the way).',
    check='Parsons: put the four print lines in order so the label shows the welcome, then the drug, the strength and the daily dose.',
    covers='walkthrough (all steps, keyTerms Comment, print(), String, *); glossary print(), String, Comment; exam feature 7 (dynamically typed); quiz 4 and 5; daily dose = strength x times a day.',
    setting='Campus Pharmacy, a quiet Saturday morning.',
    beats=[
        dict(part='Pickup', who='narrator', code=CODE_FIRST,
             say="Leela ma'am promised a longer program. Here it is, on Meera's phone.",
             screen="Saturday morning, quiet shop, sunlight through the neem leaves onto the counter. Meera's phone, held in frame. File name at the top of the code card: first_program.py. The program appears, dimmed (see code). Empty Output strip; Run button."),
        dict(part='Problem', who='leela', code=CODE_FIRST,
             say="Before you print a single label for a patient, you learn to read a program like a prescription. Run it, and watch every line.",
             screen="Leela sets down her tea, lifts her glasses onto her nose and stands beside Meera."),
        dict(part='Code', who='narrator', code=CODE_FIRST,
             say="Meera presses Run. The first line begins with a hash sign. Watch the amber bar. It doesn't even stop.",
             screen="Meera taps Run. The amber bar appears just above line 1 and glides straight past it with NO tick and NO pause (do not let it rest on line 1). The hash sign glows while the bar passes; the line greys slightly. The bar comes to rest just above line 2 and waits there. The Output strip stays empty."),
        dict(part='Name', who='narrator', code=CODE_FIRST, pause=1.0,
             say="That line is a note for humans, like a pencil note in the margin of a prescription. Python skips it completely. A line like this is called a comment.",
             screen="Inset: a prescription with a small pencil note in its margin, \"check stock\"; Leela's dispensing glow passes straight over it. Notebook card: COMMENT (#) — a note for humans. Python skips it."),
        dict(part='Code', who='narrator', code=CODE_FIRST, hl=2, out=['Welcome to Campus Champ!'],
             say="Next line. And there it is, on the screen. That's what print does. It shows something on the screen.",
             screen="Amber bar lands on line 2 (the first tick of the run). The output line types itself onto the Output strip. Then the word print on line 2 glows. Notebook card: print() — shows text or numbers on the screen."),
        dict(part='Name', who='narrator', code=CODE_FIRST, hl=2, pause=1.0,
             say="The words inside the quotes come out exactly as written. Every letter, every space, even the exclamation mark. Text inside quotes is called a string.",
             screen="The two quote marks on line 2 glow. The text between them lifts out, letter by letter, and lands on the Output strip, matching it exactly; the exclamation mark lands last with a tiny bounce. Notebook card: STRING — text inside quotes, shown exactly as written."),
        dict(part='Code', who='narrator', code=CODE_FIRST, hl=3, out=['Drug: Paracetamol'],
             say="Next, the drug name. Notice: every print starts on a new line.",
             screen="Amber bar to line 3. The drug name prints on the next line of the Output strip. A small arrow points to the line break."),
        dict(part='Code', who='narrator', code=CODE_FIRST, hl=4, out=['Strength: 500 mg'],
             say="This line has three items, separated by commas. Python shows them one after another, with a space between each.",
             screen="Amber bar to line 4. The three items inside the brackets pop apart like three tablets on a tray (the text before, the number, the unit), each with a small outline; the commas glow. They slide to the Output strip and settle in a row with a visible small gap between each, forming the output line."),
        dict(part='Picture', who='narrator', code=CODE_FIRST, hl=4, pause=1.0,
             say="Look closely. The five hundred has no quotes. It's a number, not text. And Python works out which is which, all by itself.",
             screen="The number on line 4 glows teal with a small tag: number. The two quoted items glow cream with a small tag: text."),
        dict(part='Name', who='narrator', code=CODE_FIRST, hl=4,
             say="For your exam, that has a name. Python is dynamically typed. You don't have to tell it whether something is a number or text.",
             screen="Yellow EXAM NOTE sticky on the notice board: Dynamically typed — Python works out by itself whether a value is a number or text."),
        dict(part='Code', who='narrator', code=CODE_FIRST, hl=5,
             say="The last line has a small sum. The star sign means multiply.",
             screen="Amber bar to line 5. The star between the two numbers glows and briefly turns into a × sign, then back. Notebook card: * — multiply."),
        dict(part='Code', who='narrator', code=CODE_FIRST, hl=5, out=['Daily dose: 1500 mg'], pause=1.0,
             say="One tablet's strength. Three times a day. Python works out the total first, and only then prints it.",
             screen="The prescription line \"Three times a day\" from Episode 4 ghosts in beside the 3 on line 5, then fades. The sum lifts out, spins once like a calculator wheel and collapses into 1500; only then does the output line print on the strip. Small tag: daily dose = strength × times a day."),
        dict(part='Payoff', who='narrator', code=CODE_FIRST, pause=1.0,
             say="Four instructions, carried out in order, top to bottom. And a comment, quietly skipped.",
             screen="The amber bar fades. The full program and the full Output strip sit side by side; thin amber lines connect each print line to the output line it made. The comment line has no line to Output."),
        dict(part='Payoff', who='meera',
             say="It's a label. I can read every line.",
             screen="Leela tears a real printed label for the same Paracetamol prescription off the pharmacy's label printer and holds it next to Meera's Output strip. From the Drug line down, they match line for line. The welcome line has no partner; Leela gives it a small smile. She lowers her glasses onto their chain (satisfied) and nods at Meera, once."),
        dict(part='Code', who='narrator',
             say="And if the lines were shuffled? The label would come out shuffled too. The order you write is the order you get.",
             screen="The four print lines (not the comment) shuffle on the code card like cards. Meera puts them back into order: the welcome, the drug, the strength, the daily dose. The amber bar runs once more, fast; the Output strip rebuilds in the same order."),
        dict(part='Hook', who='narrator', hold=5, pause=1.5,
             say="Then Meera's phone buzzes. It's Kabir. His program did not go so well.",
             screen="A message slides down over Meera's code screen: KABIR: \"I BROKE PYTHON. IT'S ALL RED.\" Meera and Leela exchange a look. End card: Next · When Python gets stuck."),
    ]))

# ---------------------------------------------------------------- e1
EPISODES.append(dict(
    bite='e1', title='When Python gets stuck',
    idea='When Python gets stuck it shows an error that says where and why: a name error stops at that line, a syntax error stops everything before it starts. Reading it, line by line, is debugging.',
    check='No check of its own (new bite; suggested check in WRITER-REPORT). It prepares p1-p3 and the r2 check option about syntax errors.',
    covers='errors (intro, NameError example, SyntaxError example, Syntax callout); mistakes 4 (missing quotes); glossary Error, Syntax, Syntax error, Bug (stop or wrong result), Debugging; exam feature 2 (interpreted, so easy to test and debug); summary bullet 5.',
    setting='Campus Pharmacy, Saturday, a little later. Kabir visits.',
    beats=[
        dict(part='Pickup', who='narrator',
             say="Meera's first run went perfectly. Kabir's did not.",
             screen="Close on Kabir's message: \"I BROKE PYTHON. IT'S ALL RED.\""),
        dict(part='Problem', who='narrator',
             say="Ten minutes later, Kabir is at the counter, out of breath.",
             screen="The bell rings hard. Kabir (tall, curly hair, college backpack on one strap, headphones round his neck) hurries in from the college gate and holds his phone out at arm's length, like it might bite."),
        dict(part='Problem', who='leela', pause=1.0,
             say="Nothing is broken. Let's read it. Like a prescription.",
             screen="Leela takes Kabir's phone calmly and puts on her glasses."),
        dict(part='Picture', who='narrator',
             say="Think of a pharmacist with a prescription. Line one is clear, so she acts on it. Line two is smudged. She doesn't guess. She stops, right there, and asks.",
             screen="Inset prescription: line 1 sharp, line 2 a coffee smudge over the word, line 3 sharp. The amber glow acts on line 1; at line 2 it stops and blinks, unmoving (no red: red is only for Python output). Leela picks up the shop phone to call the doctor. Line 3 stays untouched, greyed."),
        dict(part='Code', who='narrator', code=CODE_NAMEERR, hl=1, out=['Patient: Ravi'],
             say="Python does the same. Here's Kabir's program. The first line runs, and prints the patient's name.",
             screen="Kabir's phone, enlarged. His three-line program (see code). Run. Amber bar on line 1; the output line appears."),
        dict(part='Code', who='narrator', code=CODE_NAMEERR, hl=2,
             out=['Traceback (most recent call last):', '  File "program.py", line 2, in <module>', '    print("Weight:", weight)', '                     ^^^^^^', "NameError: name 'weight' is not defined"],
             say="On the next line, Python meets the word weight. Nobody ever told Python what weight means. So it stops, and the message turns red. Red means Python stopped.",
             screen="Amber bar to line 2; it turns red on the word weight. The red message prints below the first output line (see output). This is the series' first red output: let it land calmly, with the soft low tone."),
        dict(part='Code', who='narrator', code=CODE_NAMEERR, hl=3, pause=1.0,
             say="And the last line? It never runs at all.",
             screen="Line 3 greys out; a small grey tag beside it: never ran. Nothing more is added to the output."),
        dict(part='Name', who='narrator', code=CODE_NAMEERR,
             say="This red message is called an error. It isn't Python being angry. It's Python pointing. Where? Look for the line number.",
             screen="On the red message, the words line 2 glow amber with a label WHERE. The other lines dim. Notebook card: ERROR — a message from Python: where it got stuck, and why."),
        dict(part='Name', who='meera', code=CODE_NAMEERR, pause=1.0,
             say="And why... weight is not defined. Python doesn't know that word.",
             screen="Meera reads the last line aloud to Kabir, her finger under it. The last line glows amber with a label WHY."),
        dict(part='Name', who='narrator',
             say="A name error means Python found a word it doesn't know. So look at the word it names, and compare it, letter by letter, with a word you know works.",
             screen="A small chip lifts off the last line: NameError = a word Python doesn't know. The word weight is placed beside a magnifying glass."),
        dict(part='Code', who='narrator', code=CODE_NOQUOTES, hl=1,
             out=['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    print(Paracetamol)', '          ^^^^^^^^^^^', "NameError: name 'Paracetamol' is not defined"],
             say="You get the same error if you forget the quotes around text. Without quotes, Python thinks Paracetamol is a name it should already know.",
             screen="Quick inset card: a one-line program with no quotes around the drug name (see code); it runs and shows the output (see output). Two ghost quote marks drift in around the word and glow green, then the inset closes."),
        dict(part='Code', who='narrator', code=CODE_SYNTAX,
             say="Now a different mistake. Kabir's second program is missing a closing bracket.",
             screen="Kabir swipes to his second program (see code). Line 2's empty spot where the closing bracket should be pulses softly."),
        dict(part='Code', who='narrator', code=CODE_SYNTAX,
             out=['  File "program.py", line 2', '    print("Line 2"', '         ^', "SyntaxError: '(' was never closed"],
             pause=1.0,
             say="He presses Run. And this time, nothing prints. Not even the first line.",
             screen="Run. The amber bar never appears. The Output strip shows only the red message (see output). A small grey tag over line 1: never ran."),
        dict(part='Picture', who='narrator',
             say="Remember what Leela ma'am said? Python checks the whole program first, top to bottom. A broken bracket means it can't even begin.",
             screen="Inset: Leela glances down a whole prescription before starting; it is torn through the middle of a word. She sets it aside without dispensing anything. Silent callback: the bytecode fold from Episode 4 starts on Kabir's program, hits the missing bracket, and stops with a soft thud. (No narration about bytecode here.)"),
        dict(part='Name', who='narrator', pause=1.0,
             say="The grammar rules of a programming language are called its syntax. Breaking them is a syntax error. Python won't start until you fix it.",
             screen="Notebook cards: SYNTAX — the grammar rules of a programming language: where brackets, quotes and commas go. SYNTAX ERROR — a writing mistake that breaks those rules; Python won't start until you fix it."),
        dict(part='Payoff', who='narrator', code=CODE_SYNTAX_FIXED, out=['Line 1', 'Line 2', 'Line 3'],
             say="Kabir adds the bracket. Every line runs.",
             screen="Kabir types the closing bracket on line 2 (see code). Run. The amber bar steps down all three lines; all three outputs print. Kabir exhales and slumps onto the counter. Goli, at the door, looks unimpressed."),
        dict(part='Name', who='narrator',
             say="A mistake in code is called a bug. Finding and fixing it is called debugging. You read line by line, the way a pharmacist checks a prescription.",
             screen="A tiny cartoon beetle scuttles out of the gap where the bracket was missing and off the edge of the phone. Leela with a magnifying glass, moving down a prescription line by line. Notebook cards: BUG — a mistake in your code that makes it stop or give a wrong result. DEBUGGING — finding and fixing bugs."),
        dict(part='Picture', who='narrator',
             say="Sometimes a bug doesn't stop the program at all. It just gives a wrong answer, like the chalk computer's ten tablets.",
             screen="Quick callback: Leela's chalk slate from Episode 1, the chalk computer cheerfully printing \"Take 10 tablets\"; the beetle sits on the 10."),
        dict(part='Name', who='narrator', pause=1.0,
             say="But when Python does stop, it points at the exact line. That's why an interpreted language is easy to test and debug.",
             screen="Back to Kabir's first red message; the WHERE label glows again on line 2, and the amber bar sits on that line in the code. Meera adds a line under her INTERPRETER card: so: easy to test and debug."),
        dict(part='Payoff', who='leela', pause=1.0,
             say="Mistakes are normal. Read the message. It tells you exactly where to look.",
             screen="Leela lowers her glasses onto their chain and hands Kabir's phone back. Raj, behind them, glances at a crossed-out entry on today's page of his register, sighs, and quietly turns his NO ERRORS SINCE 1998 card face down."),
        dict(part='Hook', who='narrator', hold=5, pause=1.5,
             say="Then Leela ma'am tears a pink slip from her old receipt book. Meera's first task. This time, she writes the program herself.",
             screen="Leela tears a pink slip from an old carbon receipt book and holds it out between two fingers. End card: Next · Your turn."),
    ]))

# ---------------------------------------------------------------- p1
EPISODES.append(dict(
    bite='p1', title='Say hello',
    idea='Practice setup: Leela hands Meera her first writing task. (No solution shown.)',
    check='Write: a program that prints exactly "Hello, I am a future pharmacist!"',
    covers='task t1; mistakes 2 (curly quotes).',
    setting='Campus Pharmacy, right after Episode 6.',
    beats=[
        dict(part='Pickup', who='narrator',
             say="The pink slip says just one thing.",
             screen="Close on the pink slip in Meera's hand, handwritten: TASK 1 · Make the screen show exactly:  " + HELLO_TARGET),
        dict(part='Task', who='leela',
             say="Make the computer introduce you. Exactly as written. The comma, the capital I, the exclamation mark.",
             screen="As each is named, it glows on the slip: the comma, the capital I, the exclamation mark."),
        dict(part='Warning', who='narrator', code=CODE_CURLY,
             out=['  File "program.py", line 1', '    print(“Good morning”)', '          ^', "SyntaxError: invalid character '“' (U+201C)"],
             say="Kabir has already tried. He copied a line from the class group chat, and got a red message. Python stopped again.",
             screen="At the end of the counter, Kabir wordlessly turns his phone round to Meera: a screenshot of his code screen, with \"AGAIN??\" typed across the top in capitals; his one line (see code) and the red output (see output). " + DIM_LAST),
        dict(part='Warning', who='leela',
             say="Curly quotes. Chats and documents make them. Python only accepts straight ones. Type your quotes yourself.",
             screen="Zoom into the screenshot: a curly opening quote and a straight double quote, side by side and large. The curly one gets a soft grey cross; the straight one a green tick."),
        dict(part='Hand-over', who='narrator', hold=4, pause=1.5,
             say="Your turn, alongside Meera. Write it, run it, and check every character.",
             screen="Meera's empty code screen: the starter line \"# Write your code below\" and a blinking cursor. A small PRACTICE badge appears in the corner. Hold."),
    ]))

# ---------------------------------------------------------------- p2
EPISODES.append(dict(
    bite='p2', title='Make a medicine label',
    idea='Practice setup: Leela hands Meera a real prescription and the label to print, with Python calculating the daily dose. (No solution shown.)',
    check='Write: print the seven-line label exactly, with the daily dose calculated by Python (the code must contain 250 * 3).',
    covers='task t2; mistakes 3 (spaces at the start of a line, "for now").',
    setting='Campus Pharmacy, the same morning.',
    beats=[
        dict(part='Pickup', who='narrator',
             say="Meera's hello works. Then a father walks in with his daughter's prescription.",
             screen="Meera's phone on the counter shows her hello in the Output strip with a green tick. The bell rings; a father holds out a prescription for ANANYA. A small girl in a school uniform peeks over the counter."),
        dict(part='Task', who='narrator',
             say="Amoxicillin, two hundred and fifty milligrams. Three times a day.",
             screen="Close on the prescription: Patient: Ananya / Amoxicillin 250 mg / 3 times a day."),
        dict(part='Task', who='leela',
             say="Print this label. And let Python work out the daily dose. No sums in your head.",
             screen="Leela hands over the second pink slip. It shows the target label in a monospaced box, exactly:\n" + LABEL_TARGET + "\nThe Daily dose line pulses gently."),
        dict(part='Task', who='meera',
             say="No sums in my head. Got it.",
             screen="Meera taps the slip against the counter, determined."),
        dict(part='Warning', who='narrator', code=CODE_INDENT,
             out=['  File "program.py", line 2', '    print("Strength: 500 mg")', 'IndentationError: unexpected indent'],
             say="One warning. Spaces inside quotes are part of the label. Spaces before a line make Python stop.",
             screen="Faint dots show the spaces inside the label's quotes on the slip, with a green tick. Then a separate tiny code card (see code) where line 2 starts with spaces, shown as two orange dots before it; it runs and shows the output (see output). " + DIM_LAST),
        dict(part='Hand-over', who='narrator', hold=3, pause=1.0,
             say="For now, start every line at the left edge. Over to you.",
             screen="The orange dots slide away; the line snaps to the left edge. Cut to Meera's empty code screen with the starter line \"# Prescription label\" and a blinking cursor. PRACTICE badge. Hold."),
    ]))

# ---------------------------------------------------------------- p3
EPISODES.append(dict(
    bite='p3', title='Find the bug',
    idea='Practice setup: Leela hands over a program with one bug. (No solution shown.)',
    check='Fix the bug: Print("Drug: Amoxicillin") must print Drug: Amoxicillin.',
    covers='task t3 (mistakes 1 is named in r2, after the task).',
    setting='Campus Pharmacy, late morning.',
    beats=[
        dict(part='Pickup', who='narrator',
             say="Meera's label printed perfectly. So Leela ma'am tears off the third slip. A program with one bug.",
             screen="Meera's Output strip shows her finished label with a green tick. Leela tears the third pink slip from the receipt book: TASK 3 · Fix it so it prints: Drug: Amoxicillin. Below the words, the starter program (see code). Do NOT run it on screen.",
             code=CODE_P3_STARTER),
        dict(part='Task', who='leela',
             say="It should print the drug name. It doesn't. Run it, read what Python tells you, and fix it.",
             screen="Leela passes the slip to Meera, then, after a beat, a second copy to Kabir, who is still at the counter."),
        dict(part='Task', who='meera',
             say="Read the message first. Like a prescription.",
             screen="Meera pulls the pencil from behind her ear. Kabir nods, a little too hard."),
        dict(part='Hand-over', who='narrator', hold=4, pause=1.5, code=CODE_P3_STARTER,
             say="Your turn. Find the bug.",
             screen="Meera's code screen with the starter program loaded (see code), cursor blinking, Output strip empty. PRACTICE badge. Hold."),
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
