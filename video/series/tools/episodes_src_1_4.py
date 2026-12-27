# CANONICAL SOURCE for the Line by Line chapter 1.4 script (Type casting and operators).
# Edit here, never in 1-4/*.md or 1-4/episodes.json: build.py 1-4 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../1-4/beats.md.
# Narrator only, same planet, art kit and conventions as chapters 1.1 to 1.3.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']

# One quantity said in words counts as one number.
SINGLE_QUANTITIES = {('twenty', 'five'), ('two', 'five'), ('three', 'zero')}  # 25, 2.5 and 3.0


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/1-4/en.json,
    and the film must never show that check's sum or a practice task's numbers."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('17', '45'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, a number the student must work out")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c3
CODE_TEXT = 'tablets = "25"'
CODE_INT = 'tablets = int("25")'
CODE_DIV = 'tablets = int("25")\nprint(tablets / 10)'
CODE_FLOOR = 'tablets = int("25")\nprint(tablets // 10)'
CODE_BOTH = 'tablets = int("25")\nprint(tablets // 10)\nprint(tablets % 10)'
CODE_30 = 'tablets = int("30")\nprint(tablets // 10)\nprint(tablets % 10)'
CODE_30DIV = 'tablets = int("30")\nprint(tablets / 10)'
CODE_POW = 'print(2 ** 3)'

EPISODES.append(dict(
    bite='c3', title='Arithmetic operators',
    idea='An operator is a symbol that does something with values. / divides and always gives a float, // keeps only the whole number (full strips), % gives the remainder (loose tablets).',
    check='MCQ: "There are 17 tablets. What does print(17 % 5) show?"',
    covers='explanation: converting with int(), arithmetic operators; animation strips; glossary Operator, Arithmetic operator, Floor division, Modulus; exam note.',
    setting='The same small planet; a Campus Pharmacy counter with twenty five tablets, strips of ten, a code panel and its output panel. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='At Campus Pharmacy, Raj has to pack twenty five tablets. Each strip holds ten.',
             screen="Indigo sky, small planet. A prescription slip '25 tablets'; 25 white tablets drop onto the counter; an empty strip with ten pockets."),
        dict(part='The problem', who='host',
             say='How many full strips can he fill? And how many loose tablets will be left?',
             screen="Two question cards: 'Full strips ?' and 'Loose tablets ?'."),
        dict(part='The problem', who='host',
             say='He could count them by hand, for every prescription. Or he could write a small program.',
             screen="More prescription slips slide in behind the first; then a code panel replaces them."),
        dict(part='Text to number', who='host',
             say='The number comes from a label, so it is text, in quotes. Python cannot divide text.',
             screen="Code: tablets = \"25\". The quotes glow; a str tag hangs under the box; a divide sign bounces off it.",
             code=CODE_TEXT, hl=1),
        dict(part='Text to number', who='host',
             say='So first, convert it. The int function turns the text into a whole number.',
             screen="int( ) wraps the text; the box value changes from \"25\" to 25; its tag flips from str to int.",
             code=CODE_INT, hl=1),
        dict(part='Operators', who='host',
             say='Now Python can calculate. A symbol that does something with values is called an operator.',
             screen="New word: OPERATOR, 'a symbol that does something with values'; seven symbols orbit in."),
        dict(part='Operators', who='host',
             say='Some you know from school. Plus adds. Minus subtracts. The star multiplies.',
             screen="Three cards: 500 + 250 = 750, 30 - 12 = 18, 500 * 3 = 1500."),
        dict(part='Divide', who='host',
             say='And the slash divides. Divide the tablets by ten.',
             screen="Code gains print(tablets / 10); the slash glows.",
             code=CODE_DIV, hl=2),
        dict(part='Divide', who='host',
             say='Python shows two point five. That is correct, but it does not answer the question.',
             screen="Output 2.5. On the counter, two full strips and a half-filled one; both question cards still show '?'.",
             code=CODE_DIV, hl=2, out=['2.5']),
        dict(part='Full strips', who='host',
             say='For full strips, write the slash twice. Python divides, and keeps only the whole number.',
             screen="The / becomes //; the .5 falls off 2.5.",
             code=CODE_FLOOR, hl=2),
        dict(part='Full strips', who='host',
             say='The answer is two. Watch the tablets fill the strips.',
             screen="Output 2. Twenty tablets fly into two strips; 'Full strips' card turns to 2 with a tick.",
             code=CODE_FLOOR, hl=2, out=['2']),
        dict(part='Loose tablets', who='host',
             say='Now the tablets left over. Use the percentage sign. Here, it has nothing to do with exam marks.',
             screen="A third line types in: print(tablets % 10); the % glows; a '50 % marks' card is crossed out.",
             code=CODE_BOTH, hl=3),
        dict(part='Loose tablets', who='host',
             say='Before you look, make a guess. What will Python show this time?',
             screen="The loose tablets sit under a question mark; the output waits. A held pause.",
             code=CODE_BOTH, hl=3),
        dict(part='Loose tablets', who='host',
             say='It gives the remainder, which is what is left after dividing. Five tablets are left.',
             screen="Output 2, then 5. The five loose tablets glow in a tray; 'Loose tablets' card turns to 5 with a tick.",
             code=CODE_BOTH, hl=3, out=['2', '5']),
        dict(part='Loose tablets', who='host',
             say='So remember it like this. The double slash counts the full strips. The percentage sign counts the loose tablets.',
             screen="Two big cards: // with a full strip, % with loose tablets."),
        dict(part='Check it', who='host',
             say='You can check your answer too. Put the strips and the loose tablets back together, and you get the same total.',
             screen="2 strips x 10, plus 5 loose, equals 25, with a tick."),
        dict(part='Check it', who='host',
             say='This matters at the counter. If Raj forgets the loose tablets, the patient goes home without enough medicine.',
             screen="A Campus Pharmacy bag with only the two strips and a red 'not enough' tag; then the loose tablets hop in and it turns mint."),
        dict(part='Another prescription', who='host',
             say='Now a new prescription, for thirty tablets. Change the number, and run the same program again. What will you see?',
             screen="The 25 in the code becomes 30; thirty tablets on the counter.",
             code=CODE_30, hl=1),
        dict(part='Another prescription', who='host',
             say='Every strip is full. Nothing is left over, so the remainder is zero.',
             screen="Output 3, then 0. Three full strips; the loose tray is empty.",
             code=CODE_30, hl=3, out=['3', '0']),
        dict(part='Watch out', who='host',
             say='Be careful with the single slash. Even now, it shows three point zero. The single slash always gives a float.',
             screen="Code with print(tablets / 10); output 3.0; the .0 glows with a float tag.",
             code=CODE_30DIV, hl=2, out=['3.0']),
        dict(part='One more', who='host',
             say='The last operator is the double star. It means power, like the small raised number you write in maths.',
             screen="2 with a small raised 3 becomes print(2 ** 3); then 2 x 2 x 2; output 8.",
             code=CODE_POW, hl=1, out=['8']),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The single slash gives a float. The double slash is called floor division, and keeps the whole number. The percentage sign is called modulus, and gives the remainder.',
             screen="EXAM NOTE sticky: a small table, 25 / 10 is 2.5, 25 // 10 is 2, 25 % 10 is 5."),
        dict(part='Your turn', who='host',
             say='Your turn. A new number of tablets, and a smaller strip. Which operator tells you how many are left over?',
             screen="A small strip with five pockets, a few tablets and three operator chips /, //, % with a question mark. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
