# CANONICAL SOURCE for the Line by Line chapter 3.6 script.
# Edit here, never in 3-6/*.md or 3-6/episodes.json: build.py 3-6 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../3-6/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c4.

ORDER = ['c4']
SINGLE_QUANTITIES = {('two', 'hundred')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/3-6/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('ages', '540', 'P05', 'senior', '39', 'sugar'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

K0 = 'kg = [58, 62, None, 640, 60]'
V1 = K0 + '\n\nprint(sum(kg) / len(kg))'
V2 = 'kg = [58, 62, 640, 60]\n\nprint(sum(kg) / len(kg))'
G1 = K0 + '\ngood = []\nfor w in kg:\n    if w is None:\n        print("missing")'
G2 = G1 + '\n    elif 20 < w < 200:\n        good.append(w)\n    else:\n        print("check", w)'
G3 = G2 + '\nprint(sum(good) / len(good))'

EPISODES.append(dict(
    bite='c4', title='Check the data before you count',
    idea='A missing value stops the program. An impossible value does not: it gives a wrong answer without a word. So send every value through two questions first: is it there, and can it be true?',
    check='MCQ: "What does this print?"',
    covers='explanation: missing values and None, impossible values, is None, a range in one go, data cleaning (c4); uses 2.6 and 3.3; exam note.',
    setting='A health camp in a village, run by the students. Five people stand on a scale. Narrator only.',
    beats=[
        dict(part='The camp', who='host',
             say='Your college runs a health camp in a village. The people stand on a scale, and a student writes down their weight, in kilos.',
             screen="Indigo sky, small planet. Five people; a scale; five cards with 58, 62, an empty card, 640, 60."),
        dict(part='The camp', who='host',
             say='In the evening, you type the weights into a list. But this card is empty. For an empty place, Python has the word None.',
             screen="The cards become the list; the empty card gets None.",
             code=K0, hl=1),
        dict(part='The first problem', who='host',
             say='The doctor wants the average weight. So we add up the list, and divide by its length. What will happen? Make a guess.',
             screen="print(sum(kg) / len(kg)) types in. A held pause.",
             code=V1, hl=3),
        dict(part='The first problem', who='host',
             say='We get a type error. You cannot add nothing to a number. That is annoying, but it is honest. Python tells us that something is wrong.',
             screen="TypeError; the scale shows a red sign.",
             code=V1, hl=3),
        dict(part='The second problem', who='host',
             say='So we take the None out, and run it again. Now we get an answer. But look at it. Can this be the average weight in a village?',
             screen="None is gone; the scale shows 205.0 kg.",
             code=V2, hl=3, out=['205.0']),
        dict(part='The second problem', who='host',
             say='It cannot. Here is the reason. This person is sixty four kilos. Somebody forgot the point. And look, there is no error message. Python does not know how heavy people are.',
             screen="64.0 loses its point and becomes 640; no error; the wrong answer stays."),
        dict(part='Two questions', who='host',
             say='So we check the values before we count. We build a gate with two questions. The first question is, is there a value at all? We write, if w is None.',
             screen="A gate appears; if w is None: print(\"missing\") types in.",
             code=G1, hl=4),
        dict(part='Two questions', who='host',
             say='The second question is, can this be true? A grown person has more than twenty kilos. And less than two hundred. In Python, we can write it in a single line, like in maths.',
             screen="elif 20 < w < 200 types in; a ruler from 20 to 200.",
             code=G2, hl=6),
        dict(part='Two questions', who='host',
             say='Only a value that passes goes into the good list. For everything else, we print a note.',
             screen="good.append(w), else: print(\"check\", w); two trays: good, and ask again.",
             code=G3, hl=7),
        dict(part='Run it', who='host',
             say='Watch the gate. The first two pass. Here is the empty place. It is missing. And this is more than two hundred kilos, so we must check it. The last value passes.',
             screen="58 and 62 pass; None and 640 go to the other tray; 60 passes.",
             code=G3, hl=9, out=['missing', 'check 640']),
        dict(part='Run it', who='host',
             say='Now the average comes from the good values only. Sixty kilos. That can be true.',
             screen="Output 60.0; the scale shows 60.0 kg in green.",
             code=G3, hl=10, out=['60.0']),
        dict(part='And the others?', who='host',
             say='But what do we do with the others? Do not make up a number. Take out the paper card, or ask the person again.',
             screen="Three cards: make up a number (cross), look at the paper card (tick), ask again (tick)."),
        dict(part='New word', who='host',
             say='This work is called data cleaning. It is not exciting. But in real projects, it often takes more time than the counting.',
             screen="New word: DATA CLEANING; two bars, cleaning longer than counting."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. For a missing value, ask, is None. For an impossible value, check the range. And clean the data before you calculate.',
             screen="EXAM NOTE sticky: is None, 20 < w < 200, clean first."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a list with some bad values, and a check. Send every value through the gate. How many of them pass?',
             screen="Cards with question marks in front of the gate. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
