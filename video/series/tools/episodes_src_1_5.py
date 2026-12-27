# CANONICAL SOURCE for the Line by Line chapter 1.5 script (Input and output).
# Edit here, never in 1-5/*.md or 1-5/episodes.json: build.py 1-5 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1), plus typed=[...]: the answers given to input().
# Film map: ../1-5/beats.md. Narrator only, same planet, art kit and conventions as chapters 1.1 to 1.4.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c2.

ORDER = ['c2']

# One quantity said in words counts as one number.
SINGLE_QUANTITIES = {('eight', 'five'), ('one', 'hundred', 'twenty')}  # 8.5 and 120


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/1-5/en.json,
    and the film must never show that check's number or a practice task's sum."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('20', '* 15', '* 2'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('typed', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, a number the student must work out")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c2
CODE_ASK = 'weight = input("Weight (kg): ")'
CODE_TEXT = 'weight = input("Weight (kg): ")\ndose = weight * 10\nprint("Dose:", dose, "mg")'
CODE_FLOAT = 'weight = float(input("Weight (kg): "))\ndose = weight * 10\nprint("Dose:", dose, "mg")'

EPISODES.append(dict(
    bite='c2', title='input() always gives text',
    idea='input() shows a question, waits, and gives the answer back as text, even when it looks like a number. Convert it straight away: float(input(...)) or int(input(...)).',
    check='MCQ: "x = input("Number: ") and the user types 20. What does print(x * 2) show?"',
    covers='explanation: input() and the prompt (c1), text from input() and converting it (c2); animation input; glossary Function, input(), User, Prompt; exam note.',
    setting='The same small planet; the Campus Pharmacy counter with a prescription for a child, a code panel, its output panel and a labelled box. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say="A mother brings her child's prescription to Campus Pharmacy. The doctor wrote ten milligrams for every kilogram.",
             screen="Indigo sky, small planet. A prescription slip: Paracetamol syrup, '10 mg for each kg'; the Raj, Campus Pharmacy pill."),
        dict(part='The problem', who='host',
             say="So Raj needs the child's weight. But every child has a different weight. How will the program know it?",
             screen="Three weighing scales pop in, each with a '? kg' display; a computer looks at them, puzzled."),
        dict(part='Asking', who='host',
             say='It can ask. The input function shows a question on the screen. That question is called the prompt.',
             screen="Code: weight = input(\"Weight (kg): \"). New word: PROMPT. The prompt text glows and appears in the output panel.",
             code=CODE_ASK, hl=1),
        dict(part='Asking', who='host',
             say='Then Python waits. Nothing moves until somebody types an answer and presses Enter.',
             screen="Output: 'Weight (kg): ' with a blinking cursor. The amber bar stands still on line 1; a pause sign.",
             code=CODE_ASK, hl=1),
        dict(part='Asking', who='host',
             say='Raj types twelve, and presses Enter. The answer goes into the box called weight.',
             screen="The 12 is typed after the prompt, the Enter key presses, and the answer flies into the box 'weight'.",
             code=CODE_ASK, hl=1, typed=['12'], out=['Weight (kg): 12']),
        dict(part='The strange dose', who='host',
             say='Now work out the dose. Multiply the weight by ten, and print it.',
             screen="Two more lines type in: dose = weight * 10 and print(\"Dose:\", dose, \"mg\").",
             code=CODE_TEXT, hl=2, typed=['12']),
        dict(part='The strange dose', who='host',
             say='Before you look, make a guess. What dose will the screen show?',
             screen="The output waits after 'Weight (kg): 12'. A held pause.",
             code=CODE_TEXT, hl=3, typed=['12'], out=['Weight (kg): 12']),
        dict(part='The strange dose', who='host',
             say='Look at that! It is not a dose at all. Python wrote the same digits again and again.',
             screen="Output: Dose: 12121212121212121212 mg. The copies of 12 light up one after another.",
             code=CODE_TEXT, hl=3, typed=['12'], out=['Dose: 12121212121212121212 mg']),
        dict(part='The strange dose', who='host',
             say='And Python showed no error. It did exactly what the code said. So always read the answer, and ask if it makes sense.',
             screen="The output stays; a 'no error' tag; then a magnifier card: 'Does this dose make sense?'",
             code=CODE_TEXT, hl=3, typed=['12']),
        dict(part='Why', who='host',
             say='Open the box, and you will see why. The answer is in quotes. It is text, not a number.',
             screen="The box lid opens: \"12\" with glowing quotes and a str tag."),
        dict(part='Why', who='host',
             say='This is the rule. Input always gives text, even when somebody types a number.',
             screen="Big rule card: input() always gives text. Three answers go in (Ravi, 12, 8.5) and come out in quotes."),
        dict(part='Why', who='host',
             say='Why? Because Python cannot guess what you mean. A name, a phone number and a weight all come from the same keys.',
             screen="A keyboard; three typed answers rise from it: Ravi, 98450 01234, 12. All three get the same str tag."),
        dict(part='Why', who='host',
             say='And when the star meets text, it does not multiply. It repeats the text.',
             screen="\"12\" * 10 makes ten copies of 12 in a row."),
        dict(part='The fix', who='host',
             say='So convert the answer straight away. Put float around input, and the text becomes a number.',
             screen="float( ) wraps input( ) on line 1.",
             code=CODE_FLOAT, hl=1, typed=['12']),
        dict(part='The fix', who='host',
             say='Read it from the inside. First, input gives the text. Then float turns that text into a number.',
             screen="A small machine line: the answer goes through input( ) and comes out as \"12\", then through float( ) and comes out as 12.0."),
        dict(part='The fix', who='host',
             say='Run it again, with the same answer. Now the dose is one hundred and twenty milligrams.',
             screen="Output: Weight (kg): 12, then Dose: 120.0 mg, with a tick.",
             code=CODE_FLOAT, hl=3, typed=['12'], out=['Weight (kg): 12', 'Dose: 120.0 mg']),
        dict(part='Float or int', who='host',
             say='Why float? Because a weight can have a decimal point. For things you count, like tablets, use int.',
             screen="Two cards: float( ) with a weighing scale showing 8.5 kg; int( ) with a row of tablets."),
        dict(part='The next child', who='host',
             say='Now the next child, who weighs eight point five kilograms. The program stays the same. Only the answer changes.',
             screen="The same code runs again: Weight (kg): 8.5, then Dose: 85.0 mg.",
             code=CODE_FLOAT, hl=3, typed=['8.5'], out=['Weight (kg): 8.5', 'Dose: 85.0 mg']),
        dict(part='A good question', who='host',
             say='One more tip. Write the unit inside your question. Then people type only the number, and nothing else.',
             screen="\"Weight (kg): \" with (kg) glowing; the answer 12 gets a tick, the answer '12 kg' gets a cross."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Input always gives a string. For whole numbers, use the int function. For decimal numbers, use the float function.',
             screen="EXAM NOTE sticky: input( ) gives str, int(input( )) gives int, float(input( )) gives float."),
        dict(part='Your turn', who='host',
             say='Your turn. A program asks for a number, but nobody converts the answer. What will the star do with it?',
             screen="A number with a question mark, input( ), a star, and three question marks. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
