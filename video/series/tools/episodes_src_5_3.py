# CANONICAL SOURCE for the Line by Line chapter 5.3 script.
# Edit here, never in 5-3/*.md or 5-3/episodes.json: build.py 5-3 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../5-3/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = {('two', 'hundred'), ('one', 'hundred')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/5-3/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('98', 'batch', 'months', 'assay'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

P = 'import matplotlib.pyplot as plt\n\nweeks = [1, 2, 3, 4, 5]\nqty = [200, 202, 203, 205, 206]\nplt.plot(weeks, qty)\n'
Y = P + 'plt.ylim(0, 250)\n'

EPISODES.append(dict(
    bite='c3', title='Honest axes: the chart that made soap look like a rocket',
    idea='Matplotlib zooms the y axis to fit the data, so a small change can look huge. plt.ylim() sets the range yourself. Read the axis first, then look at the line, and say the change as a number.',
    check='MCQ: "Both charts show the same results. Why does the fall look so steep in Chart 1?"',
    covers='explanation: automatic zoom, plt.ylim(), the size of a change in percent, when a zoomed axis is fine, plt.xticks(), plt.grid() with alpha (c3); exam note.',
    setting='A salesman shows Raj a chart at Campus Pharmacy: the soap sales shoot up. Raj reads the axis. Narrator only.',
    beats=[
        dict(part='The salesman', who='host',
             say='A salesman comes to Campus Pharmacy. He shows Raj a chart. Look, he says, everybody is buying my soap! And really, the line shoots up like a rocket.',
             screen="Campus Pharmacy counter: Raj and a salesman with a poster. A line shoots from corner to corner."),
        dict(part='The salesman', who='host',
             say='Raj wants to order twenty boxes. But first he looks at the numbers up the side. They do not begin at zero. They begin near two hundred.',
             screen="The y axis glows: 200 to 206. Raj stops."),
        dict(part='Why it is steep', who='host',
             say='Did the salesman cheat? Not even that. Let us draw his numbers in Python. First the weeks, then the pieces sold. And then we plot them.',
             screen="weeks, qty and plt.plot() type in; the same steep chart appears.",
             code=P + 'plt.show()', hl=5),
        dict(part='Why it is steep', who='host',
             say='Matplotlib makes the axis fit the data. The smallest value goes to the bottom, the largest value to the top. So even a small change fills the whole picture.',
             screen="Smallest value pulled to the bottom, largest to the top."),
        dict(part='Set the range', who='host',
             say='Now we want to see the same numbers, starting from zero. How will the line look then? Make a guess.',
             screen="An empty chart with an axis from 0 to 250. A held pause."),
        dict(part='Set the range', who='host',
             say='The command is called y lim. That means, the limits of the y axis. First the lowest value, then the highest. Here, we begin at zero, and we go a little higher than his best week.',
             screen="plt.ylim(0, 250) types in.",
             code=Y + 'plt.show()', hl=6),
        dict(part='Set the range', who='host',
             say='And the rocket is gone. The line is almost flat. The data is the same. Only the axis is different.',
             screen="The axis stretches; the steep line sinks to an almost flat line."),
        dict(part='Say it as a number', who='host',
             say='How big is the change really? The last value minus the first value. He sold six more pieces of soap. That is an increase of three percent.',
             screen="206 - 200 = 6. Output: 6 and 3.0.",
             code='qty = [200, 202, 203, 205, 206]\nrise = qty[-1] - qty[0]\nprint(rise)\nprint(round(rise / qty[0] * 100, 1))', hl=2,
             out=['6', '3.0']),
        dict(part='Is zooming wrong?', who='host',
             say='Is a zoomed axis always wrong? No. Think of a fever. From zero, a dangerous fever looks flat, too. Zooming is fine, if you say it. The reader must see where the numbers begin.',
             screen="A fever chart from zero looks flat; zoomed, it shows. A label: axis starts at 98."),
        dict(part='Easy to read', who='host',
             say='Two more commands make a chart easy to read. The command x ticks puts a mark at every week. And grid draws light lines, so that you can read the values.',
             screen="plt.xticks(weeks) and plt.grid(True, alpha=0.3) type in; marks and light lines appear.",
             code=Y + 'plt.xticks(weeks)\nplt.grid(True, alpha=0.3)\nplt.show()', hl=7),
        dict(part='Easy to read', who='host',
             say='Alpha says how strong the colour is. Zero is invisible, and at full strength you would see only the grid. Raj smiles. He orders a single box, as always.'.replace('Zero is invisible, and at full strength you would see only the grid.', 'A small alpha means pale lines, and the data stays in front.'),
             screen="alpha=0.3 glows; the grid is pale. Raj with a single box."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Y lim sets the range of the y axis. X ticks sets the marks along the bottom. Grid draws the helping lines. And read the axis, before you read the line.',
             screen="EXAM NOTE sticky: ylim, xticks, grid, read the axis first."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see the same results in two charts. In the first chart, the fall looks steep. In the second chart, it looks small. Look at the numbers up the side. Why does the fall look so steep?',
             screen="Two charts with question marks on the axes. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
