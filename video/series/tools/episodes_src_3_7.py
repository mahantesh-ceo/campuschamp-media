# CANONICAL SOURCE for the Line by Line chapter 3.7 script.
# Edit here, never in 3-7/*.md or 3-7/episodes.json: build.py 3-7 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../3-7/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c2.

ORDER = ['c2']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/3-7/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('assay', 'dissolution', 'B101', 'Paracetamol', 'Metformin', '106', 'tablet'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

D = 'batches = [\n    {"id": "G1", "ml": 100, "ph": 6},\n    {"id": "G2", "ml": 94, "ph": 6},\n    {"id": "G3", "ml": 92, "ph": 9},\n]\n\n'
C1 = 'def check(b):\n    bad = []'
C2 = C1 + '\n    if b["ml"] < 97:\n        bad.append("ml")'
C3 = C2 + '\n    if b["ph"] > 7:\n        bad.append("ph")'
C4 = C3 + '\n    return bad'
R1 = C4 + '\n\n' + D + 'for b in batches:\n    bad = check(b)'
R2 = R1 + '\n    if bad:\n        print(b["id"], bad)\n    else:\n        print(b["id"], "PASS")'

EPISODES.append(dict(
    bite='c2', title='The checker: put the rule in a function',
    idea='In a data project, the rule that decides goes into a single function. It returns a list of problems; an empty list means the batch passed. When the rule changes, you change it in a single place.',
    check='MCQ: "What does this print?"',
    covers='explanation: the steps of the project (whole lesson), a check function that returns a list of problems, if bad (c2); uses 2.5, 3.1 and 3.6; exam note.',
    setting='A small plant fills hand gel into bottles. The lab measures the volume and the pH of every batch. Narrator only.',
    beats=[
        dict(part='The job', who='host',
             say='A small plant fills hand gel into bottles. From every batch, the lab measures the volume, and the pH. Which batches can go out to the shops?',
             screen="Indigo sky, small planet. Three gel bottles G1, G2, G3 with ml and pH."),
        dict(part='The job', who='host',
             say='A job like this has four steps. Load the file. Check every batch. Count the results. And write a report. You know every piece of it already. Now we put them together.',
             screen="A line with four stations: load, check, count, report."),
        dict(part='The rule', who='host',
             say='The heart of it is the check. The lab has a rule. A bottle needs at least ninety seven millilitres. And the pH must not be above seven.',
             screen="The station check grows; two rule cards: at least 97 ml, pH not above 7."),
        dict(part='The function', who='host',
             say='We put this rule into a function, and call it check. It gets a single batch, and calls it b. It starts with an empty list, for the problems.',
             screen="def check(b): and bad = [] type in; an empty box bad.",
             code=C1, hl=2),
        dict(part='The function', who='host',
             say='The first test. If there is not enough gel in the bottle, we put the word ml into the list.',
             screen="if b[\"ml\"] < 97: types in; G2 has 94, the lamp turns red, 'ml' drops into the box.",
             code=C2, hl=3),
        dict(part='The function', who='host',
             say='The second test is for the pH. Look, we write if again, and not elif. A batch can fail both tests, and we want to know about both.',
             screen="if b[\"ph\"] > 7: types in; both lamps light up.",
             code=C3, hl=5),
        dict(part='The function', who='host',
             say='At the end, the function returns the list. An empty list means, no problems. This batch is fine.',
             screen="return bad types in; an empty list = fine.",
             code=C4, hl=7),
        dict(part='The loop', who='host',
             say='Now a loop takes every batch, and calls the function. All the thinking is inside check. So the loop stays short.',
             screen="for b in batches: bad = check(b); the three bottles wait.",
             code=R1, hl=16),
        dict(part='The loop', who='host',
             say='Here is a short way to ask if there are problems. We write, if bad. For Python, an empty list is like False. A list with something in it is like True.',
             screen="if bad: types in; [ ] = False, ['ml'] = True.",
             code=R2, hl=17),
        dict(part='Run it', who='host',
             say='Let us run it. Batch G1 has enough gel, and a good pH. The list stays empty. So it can go out.',
             screen="G1: two green lamps, empty box, PASS.",
             code=R2, hl=20, out=['G1 PASS']),
        dict(part='Run it', who='host',
             say='In batch G2, there is not enough gel. So the list has a word in it, and we see the problem.',
             screen="G2: ml is red; the box has 'ml'.",
             code=R2, hl=18, out=["G2 ['ml']"]),
        dict(part='Run it', who='host',
             say='And here is batch G3. Look at its two values, and make a guess. What will be in the list?',
             screen="G3: 92 ml, pH 9; question mark over the box. A held pause.",
             code=R2, hl=16),
        dict(part='Run it', who='host',
             say='Both words. This batch fails both tests. With elif, we would never see the second problem.',
             screen="Both lamps red; the box has 'ml' and 'ph'.",
             code=R2, hl=18, out=["G3 ['ml', 'ph']"]),
        dict(part='A new rule', who='host',
             say='Next year, the rule changes. A bottle now needs ninety eight millilitres. We do not search through the whole project. We change a single number, inside check. And everything else stays the same.',
             screen="Four stations again; only the card 97 in check turns to 98."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Put the rule in a function. Let it return a list of problems. And an empty list means, the batch passed.',
             screen="EXAM NOTE sticky: a function, a list of problems, empty = passed."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a function like this, and a batch. Do every test on paper, and write down the words. What does the function return?',
             screen="A batch with question marks, two lamps, an empty box. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
