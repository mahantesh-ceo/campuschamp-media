# CANONICAL SOURCE for the Line by Line chapter 5.5 script.
# Edit here, never in 5-5/*.md or 5-5/episodes.json: build.py 5-5 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../5-5/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = {('three', 'thousand'), ('three', 'hundred'), ('thirty', 'three', 'thousand'), ('thousand', 'ten'), ('twelve', 'three', 'hundred')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/5-5/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('90 reports', '5,000', '30,000'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

D = 'names = ["Big", "Small"]\ncomplaints = [30, 12]\n'
R = D + 'meals = [3000, 300]\nrates = []\nfor i in range(2):\n    r = complaints[i]/meals[i]\n    rates.append(r * 1000)\n'

EPISODES.append(dict(
    bite='c3', title='Counts or rates? The canteen with the most complaints',
    idea='A bigger place collects more complaints even if it is not worse. To compare fairly, divide by how often something was used: the rate. Medicines are compared in the same way: reports per 1000 prescriptions.',
    check='MCQ: "Drug X has 90 reports from 30,000 prescriptions. Drug Y has 40 reports from 5,000. Which one should be looked at first?"',
    covers='explanation: bar chart of counts, why counts mislead, the reporting rate, why times 1000, the loop, plt.bar() for both, a rate is a hint and not a proof (c3); exam note.',
    setting='A college with two canteens. The big one has more complaints. Is it really worse? Then the same idea for medicines. Narrator only.',
    beats=[
        dict(part='Two canteens', who='host',
             say='A college has a big canteen and a small canteen. Students can write a complaint about the food. The big canteen has thirty complaints. The small canteen has only twelve.',
             screen="Two canteens, a big and a small house; complaint slips fly into their boxes: 30 and 12."),
        dict(part='Two canteens', who='host',
             say='We draw this as a bar chart. For every name you get a bar. And the height of the bar is the value.',
             screen="names, complaints and plt.bar() type in; two bars, 30 and 12.",
             code='import matplotlib.pyplot as plt\n\n' + D + 'plt.bar(names, complaints)\nplt.show()', hl=5),
        dict(part='Two canteens', who='host',
             say='The next day it is in the college newspaper. Worst food in the big canteen! Is that fair? Make a guess.',
             screen="A newspaper: Worst food in the big canteen! A held pause."),
        dict(part='A question is missing', who='host',
             say='A question is missing. How many meals were sold? The big canteen sold three thousand. The small canteen sold only three hundred.',
             screen="Plates pile up: a huge pile, 3000, and a small one, 300."),
        dict(part='A question is missing', who='host',
             say='Where many people eat, many people write a complaint. Even if the food is good. So the count alone tells you mostly how big the canteen is.',
             screen="A crowd in front of the big house, a few people in front of the small one."),
        dict(part='The rate', who='host',
             say='To compare fairly, we share the complaints out over the meals. Complaints divided by meals. That is called a rate.',
             screen="NEW WORD: rate. complaints / meals."),
        dict(part='The rate', who='host',
             say='Thirty divided by three thousand. That is a tiny number, and hard to read. So we multiply by a thousand. Now it says, out of a thousand meals, ten had a complaint.',
             screen="30 / 3000 = 0.01; x 1000 = 10 per 1000 meals. A tray of plates, a few marked red."),
        dict(part='The rate', who='host',
             say='Now the small canteen. Twelve complaints from three hundred meals. How many is that, out of a thousand? Make a guess.',
             screen="12 / 300 x 1000 = ? A held pause."),
        dict(part='The rate', who='host',
             say='It is forty. The small canteen is worse. And not just a little. Four times worse.',
             screen="A thousand dots for each canteen: 10 red ones against 40 red ones."),
        dict(part='In Python', who='host',
             say='In Python, we add the list of meals, and an empty list for the rates. In the loop, we divide, then multiply by a thousand, and append.',
             screen="meals, rates = [] and the loop type in.",
             code=R, hl=7),
        dict(part='In Python', who='host',
             say='And here are both rates. Draw them as bars, too. Look at both charts side by side. The same canteens, and the opposite story.',
             screen="Output [10.0, 40.0]. Two charts: complaints 30 and 12; rates 10 and 40.",
             code=R + 'print(rates)', hl=8,
             out=['[10.0, 40.0]']),
        dict(part='Medicines', who='host',
             say='With medicines it is the same. A medicine that many people take will collect many reports of side effects. So we divide the reports by the prescriptions. Then we see which medicine to look at first.',
             screen="Two medicine boxes with report slips; reports / prescriptions x 1000."),
        dict(part='Medicines', who='host',
             say='But be careful. Not everybody who feels sick writes a report. So a high rate is not a proof. It is a sign. Look here first.',
             screen="Only a few of many patients hold a report slip. A magnifying glass: look here first."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The count tells you how many. The rate tells you how many, out of the same number. To compare fairly, compare the rates.',
             screen="EXAM NOTE sticky: count, rate, compare."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see two drugs, with their reports and their prescriptions. Work out the rate for both. Which drug should be looked at first?',
             screen="Drug X and drug Y with question marks. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
