# CANONICAL SOURCE for the Line by Line chapter 5.2 script.
# Edit here, never in 5-2/*.md or 5-2/episodes.json: build.py 5-2 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../5-2/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c1.

ORDER = ['c1']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/5-2/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('tablet', '248', 'mg', '244'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

R = 'import matplotlib.pyplot as plt\n\nmarks = [22, 35, 28, 30, 47,\n         33, 26, 38, 31, 29,\n         12, 36]\n'
H = R + 'edges = [10, 20, 30, 40, 50]\nplt.hist(marks, bins=edges,\n         edgecolor="black")\n'

EPISODES.append(dict(
    bite='c1', title='Histogram: let the values fall into bins',
    idea='A histogram cuts the range of values into equal pieces, the bins, and counts how many values fall into each. The height of a bar is a count. The shape shows where most values are and what is unusual.',
    check='MCQ: "How tall is the middle bar?"',
    covers='explanation: why a mean is not enough, bins, the count is the height, a value on the edge, plt.hist() with bins= and edgecolor=, how to read the shape, not a bar chart, too few or too many bins (c1); exam note.',
    setting='A teacher has the marks of twelve students. How did the class do? Narrator only.',
    beats=[
        dict(part='The marks', who='host',
             say='A teacher has checked a test. Here are the marks of her students, out of fifty. How did the class do?',
             screen="Indigo sky, small planet. A teacher; twelve answer sheets with marks."),
        dict(part='The marks', who='host',
             say='The mean is about thirty. But that hides a lot. Are most students near thirty? Or is half of the class very strong, and the other half very weak?'.replace('half of the class very strong, and the other half very weak', 'the class split into very strong and very weak'),
             screen="Mean about 30; two possible shapes: a hill in the middle, or two hills at the ends."),
        dict(part='Bins', who='host',
             say='So we make boxes. From ten up to twenty. From twenty up to thirty. And so on. All boxes are equally wide. Such a box is called a bin.'.replace('From ten up to twenty. From twenty up to thirty. And so on.', 'Each box takes a part of the marks.'),
             screen="Four boxes stand on a number line from 10 to 50. NEW WORD: bin."),
        dict(part='Bins', who='host',
             say='Now every mark falls into its bin. Look, how the marks pile up.',
             screen="Twelve marks fall and pile up in the four bins."),
        dict(part='On the edge', who='host',
             say='But what about thirty? It is exactly on the edge. Does it go to the left, or to the right? Make a guess.',
             screen="The 30 hangs above the edge between two bins. A held pause."),
        dict(part='On the edge', who='host',
             say='It goes to the right. A bin begins with its left edge, and stops before its right edge. Only the last bin also keeps its right edge.',
             screen="30 falls into the bin 30 to 40."),
        dict(part='The bars', who='host',
             say='Now count the marks in every bin. That is the height of the bar. This picture is called a histogram.',
             screen="Each pile becomes a bar: 1, 4, 6, 1. NEW WORD: histogram."),
        dict(part='The code', who='host',
             say='In Python, we give the marks to hist. With bins, we say where the edges are. Five edges make a row of four bins.'.replace('Five edges make a row of four bins.', 'The edges are a list, too.'),
             screen="marks, edges and plt.hist() type in.",
             code=H, hl=8),
        dict(part='The code', who='host',
             say='With edge color, every bar gets a thin black line around it. Without it, the bars run together. Then show, and here is the histogram.',
             screen="edgecolor=\"black\"; plt.show(): the chart appears.",
             code=H + 'plt.show()', hl=9),
        dict(part='Read it', who='host',
             say='How do you read it? Along the bottom are the marks. Up the side is not a mark. It is a count. How many students are in this bin?',
             screen="The x axis glows: marks. The y axis glows: number of students."),
        dict(part='Read it', who='host',
             say='Then look at the shape. There is a hill in the middle, so most students are close together. A single student is far below. Now the teacher knows whom to help first.',
             screen="A curve follows the hill; the lonely bar on the left glows."),
        dict(part='How many bins?', who='host',
             say='The number of bins changes the picture. With too few bins, you see almost nothing. With too many, you see only little teeth. Try some, and choose the picture that shows the shape.',
             screen="The same marks with 2 bins, with 4, and with 20."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A histogram shows how values are spread. The bins cut the range into equal parts. And the height of a bar is a count.',
             screen="EXAM NOTE sticky: histogram, bins, height."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see some weights, and a list of edges. Draw the bins on paper. Let every value fall into its bin. How tall is the middle bar?',
             screen="Empty bins with question marks; the middle bin glows. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
