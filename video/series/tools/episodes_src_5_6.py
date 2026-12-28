# CANONICAL SOURCE for the Line by Line chapter 5.6 script.
# Edit here, never in 5-6/*.md or 5-6/episodes.json: build.py 5-6 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../5-6/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = {('forty', 'five'), ('eighty', 'six'), ('seventy', 'five'), ('seventy', 'eight'), ('one', 'six', 'five'), ('two', 'twelve')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/5-6/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('V3 is', 'R-22'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

V = 'done = [86, 91, 84, 78, 88, 90]\nQ = 75\n'
L = V + 'below = 0\nfor v in done:\n    if v < Q + 5:\n        below = below + 1\n'

EPISODES.append(dict(
    bite='c3', title='Does the batch pass? Every tablet counts',
    idea='The specification Q is the share of the dose that should be dissolved at a set time. At stage S1, six tablets are tested and each one must reach Q + 5; the mean does not help. If one is below, the batch is not rejected: it goes to stage S2.',
    check='MCQ: "Q = 80% at 30 min. What happens to this batch at stage S1?"',
    covers='explanation: why tablets are tested, the dissolution test, Q, stage S1 with Q + 5 for each tablet, why not the mean, the loop and if, plt.axhline(), stage S2 (c3); exam note.',
    setting='A factory tests six tablets of a batch in six glasses. The mean looks fine, but one tablet is slow. Narrator only.',
    beats=[
        dict(part='A stone or a tablet?', who='host',
             say='A tablet helps only when it dissolves. If it stays hard like a stone, the medicine never gets into the blood. So the factory tests every batch, before it goes to the shops.',
             screen="Two glasses: in one the tablet dissolves into dots, in the other it lies like a stone."),
        dict(part='The test', who='host',
             say='From the batch, we take six tablets. Each of them goes into its own glass of warm water. A little paddle stirs, slowly and evenly.',
             screen="Six vessels V1 to V6 with turning paddles; 37 °C; six tablets drop in."),
        dict(part='The test', who='host',
             say='After forty-five minutes, we take a sample. How much of the medicine is out of the tablet, and in the water? The first tablet gives eighty-six percent.',
             screen="Clock at 45 min; the vessels colour; 86 % under V1, then 91, 84, 78, 88, 90."),
        dict(part='The rule', who='host',
             say='Is that enough? The rule book has a number for every tablet. It is called Q. Q is the share that should be dissolved by then. For our tablet, Q is seventy-five percent.',
             screen="Rule book. NEW WORD: Q. Q = 75 % at 45 min."),
        dict(part='The rule', who='host',
             say='Here are all six results. The mean is about eighty-six. That is far above Q. So, does the batch pass? Make a guess.',
             screen="Six numbers; mean about 86; Q 75. A held pause."),
        dict(part='Stage S1', who='host',
             say='Not yet. The first stage is strict. Every single tablet must reach Q plus five. For us, that is eighty.',
             screen="STAGE S1: each tablet, at least Q + 5 = 80."),
        dict(part='Stage S1', who='host',
             say='Now look at glass number four. It has only seventy-eight. That is above Q, but below eighty. And the good mean does not help it.',
             screen="V4 glows red: 78. The line at 80 passes above it."),
        dict(part='Stage S1', who='host',
             say='Why so strict? Because a patient never swallows the mean. A patient swallows a single tablet. And it may be the slow one.'.replace('And it may be the slow one.', 'And that may be the slow tablet.'),
             screen="A patient with one tablet in the hand: the slow one."),
        dict(part='In Python', who='host',
             say='In Python, we put the results into a list, and we set Q. The loop takes every tablet, and asks. Is it less than Q plus five? If so, we count it.',
             screen="done, Q, below = 0, for and if type in.",
             code=L, hl=5),
        dict(part='In Python', who='host',
             say='Below is the number of slow tablets. If it is zero, the stage is passed. If not, we must test more. Here, the screen shows a single slow tablet.',
             screen="if below == 0 / else; output: 1, S1 not passed: test 6 more.",
             code=L + 'print(below)\nif below == 0:\n    print("S1: pass")\nelse:\n    print("S1: test 6 more")', hl=7,
             out=['1', 'S1: test 6 more']),
        dict(part='The chart', who='host',
             say='A chart shows it even faster. Bar draws the six results. And the command axhline draws a line across the whole picture. At the height you want.',
             screen="Six bars; a red line at Q = 75 and an orange line at 80; bar V4 ends between them.",
             code='import matplotlib.pyplot as plt\n\n' + V + 'glass = ["V1", "V2", "V3",\n         "V4", "V5", "V6"]\nplt.bar(glass, done)\nplt.axhline(Q, color="red")\nplt.axhline(Q + 5,\n            color="orange")\nplt.show()', hl=8),
        dict(part='Stage S2', who='host',
             say='Does the factory throw the batch away now? No. It goes on to the second stage. We test six more tablets.',
             screen="Not rejected. STAGE S2: six more glasses roll in."),
        dict(part='Stage S2', who='host',
             say='Now the mean of all twelve must reach Q. And no tablet may be far too low. That is fair. A bit of difference is normal, but a really bad tablet still stops the batch.',
             screen="12 tablets: mean at least Q, and none below Q - 15."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Q is the share that should be dissolved at the set time. In stage S one, each of the six tablets must reach Q plus five. In stage S two, there are twelve tablets, and the mean must reach Q.',
             screen="EXAM NOTE sticky: Q, S1, S2."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see six results, and a different Q. First work out the limit for the first stage. Then look at every single tablet. What happens to this batch at stage S one?',
             screen="Six glasses with question marks and a limit line with a question mark. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
