# CANONICAL SOURCE for the Line by Line chapter 5.7 script.
# Edit here, never in 5-7/*.md or 5-7/episodes.json: build.py 5-7 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../5-7/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = {('zero', 'one')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/5-7/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('age could',):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

D = 'umbrellas = [2, 6, 11, 15, 20]\nsyrups = [12, 17, 30, 31, 43]\n'

EPISODES.append(dict(
    bite='c3', title='Correlation is not causation: do umbrellas make you cough?',
    idea='Two things can rise together without the first causing the second. The number r says how closely they move together, never why. A hidden third thing, a confounder, can move both.',
    check='MCQ: "Each dot is a hospital ward. What does this chart show?"',
    covers='explanation: scatter plot, correlation, the number r from minus 1 to plus 1, np.corrcoef()[0, 1], why a strong r is not a cause, the confounder, why trials let chance decide (c3); exam note.',
    setting='Raj sees that he sells many cough syrups in the weeks when he sells many umbrellas. Is the umbrella to blame? Then coffee and smoking, and a fair trial. Narrator only.',
    beats=[
        dict(part='Five weeks', who='host',
             say='Raj looks at the sales of five weeks. In the weeks when he sold many umbrellas, he also sold many cough syrups. Is that a coincidence?',
             screen="Raj at the counter; five week cards with umbrellas and syrup bottles, both growing."),
        dict(part='Five weeks', who='host',
             say='Let us draw it. Every dot is a week. The umbrellas go along the bottom. The cough syrups go up the side.',
             screen="A chart; a dot flies from every week card to its place."),
        dict(part='Five weeks', who='host',
             say='In Python, the command is scatter. It draws only the dots, with no line between them. And look. The dots climb, from left to right.',
             screen="Code with plt.scatter(); the chart; an arrow follows the climbing dots.",
             code='import matplotlib.pyplot as plt\n\n' + D + 'plt.scatter(umbrellas, syrups)\nplt.xlabel("Umbrellas")\nplt.ylabel("Cough syrups")\nplt.show()', hl=5),
        dict(part='The number r', who='host',
             say='When two things move together, we call it a correlation. How strongly they move together is told by a single number. Its name is r.',
             screen="NEW WORD: correlation. r = ?"),
        dict(part='The number r', who='host',
             say='If r is plus one, the dots lie on a rising line. If r is minus one, the line falls. And if r is near zero, there is no line to see.',
             screen="Three small charts: r = +1, r = -1, r near 0."),
        dict(part='The number r', who='host',
             say='NumPy works it out for us, with corrcoef. It gives back a small table. The number we need stands in row zero, column one.',
             screen="np.corrcoef() types in; a 2 x 2 table, the top right cell glows.",
             code='import numpy as np\n\n' + D + 't = np.corrcoef(umbrellas,\n                syrups)\nr = t[0, 1]\n', hl=7),
        dict(part='The number r', who='host',
             say='The answer is almost plus one. That is a very strong correlation.',
             screen="Output 0.98; the needle on the scale from -1 to +1 moves to the right end.",
             code='import numpy as np\n\n' + D + 't = np.corrcoef(umbrellas,\n                syrups)\nr = t[0, 1]\nprint(round(r, 2))', hl=8,
             out=['0.98']),
        dict(part='What is the cause?', who='host',
             say='So, does the umbrella make people cough? Should Raj stop selling umbrellas? Make a guess.',
             screen="An umbrella, an arrow with a question mark, a cough syrup. A held pause."),
        dict(part='What is the cause?', who='host',
             say='The umbrella is not to blame. There is something else. The rain! When it rains, people buy umbrellas. And in the rainy season, many people catch a cold.',
             screen="The arrow is crossed out. A rain cloud appears above; two arrows go down, to the umbrella and to the syrup."),
        dict(part='What is the cause?', who='host',
             say='A hidden thing that moves both is called a confounder. Python cannot warn you about it. Python knows only the numbers in your lists.',
             screen="NEW WORD: confounder. The two lists; no rain in them."),
        dict(part='What is the cause?', who='host',
             say='So when you see a strong r, stop and ask. Does A cause B? Or does B cause A? Or is there something else, behind both?',
             screen="Three small arrow pictures: A to B, B to A, ? to both."),
        dict(part='In medicine', who='host',
             say='This happened in medicine, too. Coffee drinkers had more lung cancer. Was the coffee to blame? No. Many coffee drinkers also smoked. The smoke was the cause.',
             screen="A coffee cup and a pair of lungs; then a cigarette appears above, with arrows."),
        dict(part='In medicine', who='host',
             say='That is why a new medicine is tested in a trial. Chance decides who gets it, like tossing a coin. So smokers and old people land in both groups. Then the comparison is fair.',
             screen="A coin; people of all kinds walk into two groups; both groups look alike."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A correlation says that two things move together. The number r says how strongly. And a strong r does not prove a cause.',
             screen="EXAM NOTE sticky: correlation, r, cause."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a chart from a hospital. Each dot is a hospital ward. Read both axes, and look at the dots. What does this chart show?',
             screen="A chart with question marks on the axes. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
