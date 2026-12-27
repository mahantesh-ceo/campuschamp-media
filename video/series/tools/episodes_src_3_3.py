# CANONICAL SOURCE for the Line by Line chapter 3.3 script.
# Edit here, never in 3-3/*.md or 3-3/episodes.json: build.py 3-3 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../3-3/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c5.

ORDER = ['c5']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/3-3/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('ORS', 'Paracetamol', 'Cetirizine', 'Aspirin', 'Ravi', 'queue', 'sold', '165', '200'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

B = 'camp = ["O", "B", "O",\n        "A", "O"]\ncount = {}'
F = B + '\nfor g in camp:\n    old = count.get(g, 0)\n    count[g] = old + 1'
P = F + '\nprint(count)'

EPISODES.append(dict(
    bite='c5', title='Counting with a dictionary',
    idea='To count things, keep a dictionary: the key is the thing, the value is how many. get gives the old count, or zero the first time.',
    check='MCQ: "What does this print?"',
    covers='explanation: an empty dictionary, a for loop, get with a default of 0, add 1 and put it back (c5); uses 2.3 and 3.2; exam note.',
    setting='A blood camp at the college; every bag has a blood group on it. Narrator only.',
    beats=[
        dict(part='The question', who='host',
             say='The college has a blood camp. Every bag has a blood group on it. The doctor asks, how many bags do we have of each group?',
             screen="Indigo sky, small planet. Five blood bags in a row: O, B, O, A, O; the doctor's question."),
        dict(part='The question', who='host',
             say='On paper, you would do this. Write the group, and draw a line. The next time you see it, draw another line next to it.',
             screen="A paper with O, B, A and tally marks that grow with every bag."),
        dict(part='The plan', who='host',
             say='In Python, our paper is a dictionary. The key is the blood group. The value is how many we have seen.',
             screen="The paper turns into a cabinet: key = group, value = how many."),
        dict(part='Write it', who='host',
             say='Here are the bags, in a list. And here is our dictionary. The curly braces are empty, because we have not counted anything yet.',
             screen="camp = [...] and count = {} type in; an empty cabinet.",
             code=B, hl=3),
        dict(part='Write it', who='host',
             say='Now a for loop. It takes the bags, one after the other. In every round, g is the group on the bag.',
             screen="for g in camp: types in; the first bag gets the tag g.",
             code=B + '\nfor g in camp:\n    pass', hl=4),
        dict(part='The first time', who='host',
             say='For every bag, we want the old count, plus one. But look at the first bag. There is no drawer for it. If we ask for its count, we get a key error.',
             screen="count[g] knocks at an empty cabinet: KeyError."),
        dict(part='The first time', who='host',
             say='So we ask in a polite way, with get. Get says, give me the value of this key. And if there is no such key, give me zero.',
             screen="count.get(g, 0): the key g, and 0 if it is not there.",
             code=B + '\nfor g in camp:\n    old = count.get(g, 0)', hl=5),
        dict(part='The first time', who='host',
             say='Then we add one, and put it back in the drawer.',
             screen="count[g] = old + 1 types in, then print(count).",
             code=F, hl=6),
        dict(part='Run it', who='host',
             say='Let us run it. The first bag is group O. There is no drawer yet, so get gives zero. Add one, and a new drawer opens.',
             screen="Round 1: 0 goes to old, 1 goes into the new drawer O.",
             code=P, hl=6),
        dict(part='Run it', who='host',
             say='The next bag is group B. It is also new. So it gets a drawer too.',
             screen="Round 2: a drawer B with 1.",
             code=P, hl=6),
        dict(part='Run it', who='host',
             say='And now, group O again. Make a guess. What will get give us this time?',
             screen="Round 3: g = O; the box old has a question mark. A held pause.",
             code=P, hl=5),
        dict(part='Run it', who='host',
             say='The drawer is there now. So get gives the old count. We add one, and put it back. No new drawer.',
             screen="1 goes to old, 2 goes back into the drawer O.",
             code=P, hl=6),
        dict(part='Run it', who='host',
             say='The last bags go the same way. Group A is new. And group O goes up again.',
             screen="Rounds 4 and 5: a drawer A with 1; O becomes 3.",
             code=P, hl=6),
        dict(part='The answer', who='host',
             say='The loop is over, and Python prints the dictionary. There is the answer for the doctor.',
             screen="Output {'O': 3, 'B': 1, 'A': 1}.",
             code=P, hl=7, out=["{'O': 3, 'B': 1, 'A': 1}"]),
        dict(part='In a single line', who='host',
             say='In books, you will often see both steps in a single line. It looks harder, but it does the same thing. Old count, or zero. Plus one. Put it back.',
             screen="count[g] = count.get(g, 0) + 1, its three parts light up one after the other."),
        dict(part='In a single line', who='host',
             say='This small pattern can count almost anything. Which product sells the most? How many patients come from each village?',
             screen="Three cards: products, villages, blood groups, each with small counts."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Start with an empty dictionary. Get gives the old count, or zero. Then add one, and put it back.',
             screen="EXAM NOTE sticky: empty dictionary, get, add 1, put it back."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a list, and this pattern. Draw the drawers on paper, and go round by round. What is the count at the end?',
             screen="Empty drawers with question marks. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
