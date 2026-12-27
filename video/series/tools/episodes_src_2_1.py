# CANONICAL SOURCE for the Line by Line chapter 2.1 script (if, if-else and if-elif-else).
# Edit here, never in 2-1/*.md or 2-1/episodes.json: build.py 2-1 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../2-1/beats.md.
# Narrator only, same planet, art kit and conventions as Unit I.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c4.

ORDER = ['c4']
SINGLE_QUANTITIES = {('two', 'eight'), ('twenty', 'five')}  # the range 2 to 8, and 25 said in words


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/2-1/en.json,
    and the film must never show the numbers of that check or of the practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('systolic', '118', '40.1', '39.5', 'marks', '1200', 'stock'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c4
IF = 'temp = {}\nif temp > 8:\n    print("Too warm")'
ELSE = IF + '\nelse:\n    print("Safe")'
ELIF = IF + '\nelif temp < 2:\n    print("Too cold")\nelse:\n    print("Safe")'
WRONG = IF + '\nelif temp > 25:\n    print("Do not use")\nelse:\n    print("Safe")'
RIGHT = 'temp = {}\nif temp > 25:\n    print("Do not use")\nelif temp > 8:\n    print("Too warm")\nelse:\n    print("Safe")'

EPISODES.append(dict(
    bite='c4', title='if-elif-else: one of many paths',
    idea='Python checks the conditions from top to bottom, runs the first block whose condition is True, and skips the rest. So the order of the conditions matters.',
    check='MCQ: "The conditions are in the wrong order. What does this print?"',
    covers='explanation: condition and if (c1), colon and indentation (c2), else (c3), elif and order (c4); animation branch; glossary Condition, if statement, else, elif, Block, Indentation; exam note.',
    setting='The same small planet; the vaccine fridge at Campus Pharmacy with a thermometer; the reading travels as a ball past the questions; a code panel and its output panel. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='The vaccines at Campus Pharmacy live in a fridge. If the fridge gets too warm, they can spoil. If they freeze, many of them spoil too.',
             screen="Indigo sky, small planet. A glass fridge with vaccine vials; the display turns red and warm, then blue and icy."),
        dict(part='The problem', who='host',
             say='The temperature must stay between two and eight degrees. Raj checks it every morning. Can a program check it for him?',
             screen="A thermometer beside the fridge with a green band from 2 to 8. The Raj, Campus Pharmacy pill."),
        dict(part='if', who='host',
             say='Yes. A program can ask a question, and then choose what to do. The answer must be True or False. Such a question is called a condition.',
             screen="New word: CONDITION. A question card with two exits, True and False."),
        dict(part='if', who='host',
             say='Here is the first question. If the temperature is above eight, print, too warm.',
             screen="Code types in: temp = 11, if temp > 8:, print(\"Too warm\").",
             code=IF.format(11), hl=2),
        dict(part='if', who='host',
             say='Look at two small things. There is a colon at the end of the if line. And the next line starts with four spaces.',
             screen="The colon is ringed; the four spaces light up as four small squares.",
             code=IF.format(11), hl=2),
        dict(part='if', who='host',
             say='Those spaces are called indentation. They tell Python that this line belongs to the if.',
             screen="A bracket joins the indented line to the if line; the word 'indentation' beside it.",
             code=IF.format(11), hl=3),
        dict(part='if', who='host',
             say='Run it. The reading is eleven, so the condition is True. Python goes in, and prints, too warm.',
             screen="The ball with 11 rolls to the question, turns off at True; output Too warm.",
             code=IF.format(11), hl=3, out=['Too warm']),
        dict(part='if', who='host',
             say='The next morning, the reading is five. Make a guess. What will the screen show?',
             screen="temp = 5. The output panel waits. A held pause.",
             code=IF.format(5), hl=1),
        dict(part='if', who='host',
             say='Nothing at all! The condition is False, so Python skips the line.',
             screen="The ball with 5 rolls past the question and off the end; the output stays empty.",
             code=IF.format(5), hl=2),
        dict(part='else', who='host',
             say='But Raj wants an answer every day. So add else. It means, in every other case.',
             screen="Two lines join the code: else:, print(\"Safe\"). A second card appears below the first. Output Safe.",
             code=ELSE.format(5), hl=4, out=['Safe']),
        dict(part='else', who='host',
             say='Then, on a cold morning, the fridge is at minus three. The vaccines are freezing. And the program says, safe!',
             screen="Frost covers the fridge; temp = -3; output Safe with a red cross.",
             code=ELSE.format(-3), hl=5, out=['Safe']),
        dict(part='elif', who='host',
             say='The program needs another question. Between if and else, write elif. It is short for else if.',
             screen="New word: ELIF. A third card slides in between the two.",
             code=ELIF.format(-3), hl=4),
        dict(part='elif', who='host',
             say='Python starts at the top. Is it above eight? False. Is it below two? True! So it prints, too cold.',
             screen="The ball rolls past the first card, turns off at the second; output Too cold.",
             code=ELIF.format(-3), hl=5, out=['Too cold']),
        dict(part='elif', who='host',
             say='And there it stops. Python does not even look at the lines below. The first True wins.',
             screen="The cards below go dim; 'The first True wins' on a banner.",
             code=ELIF.format(-3), hl=5),
        dict(part='The order matters', who='host',
             say='Now be careful with the order. Here is a smaller program, with one more rule. Above twenty-five degrees, do not use the vaccine. Raj adds it below the first question.',
             screen="Code: elif temp > 25:, print(\"Do not use\") under if temp > 8.",
             code=WRONG.format(5), hl=4),
        dict(part='The order matters', who='host',
             say='At night the power fails, and the reading is thirty. Read the code from the top. What will it print?',
             screen="temp = 30; the fridge goes dark and red. The ball waits at the top. A held pause.",
             code=WRONG.format(30), hl=1),
        dict(part='The order matters', who='host',
             say='It prints only, too warm. The first question was already True. So Python never reached the rule that matters.',
             screen="The ball turns off at the first card; the second card stays dim; output Too warm with a red cross.",
             code=WRONG.format(30), hl=3, out=['Too warm']),
        dict(part='The order matters', who='host',
             say='So ask the strictest question first. Change the order, and run it again. Now the program is right.',
             screen="The two cards swap places; output Do not use with a tick.",
             code=RIGHT.format(30), hl=3, out=['Do not use']),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Python checks from top to bottom. It runs the first True block, and skips the rest. Else runs only when nothing above it was True.',
             screen="EXAM NOTE sticky: top to bottom; first True runs, the rest are skipped; else: nothing above was True."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see some conditions in the wrong order. Start at the top, and find the first True. What will the program print?',
             screen="Three question cards with blank conditions, a waiting ball, an empty output. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
