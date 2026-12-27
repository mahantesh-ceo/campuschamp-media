# CANONICAL SOURCE for the Line by Line chapter 4.6 script.
# Edit here, never in 4-6/*.md or 4-6/episodes.json: build.py 4-6 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../4-6/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c1.

ORDER = ['c1']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/4-6/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('B201', 'dissolution', 'Metformin', 'Zinc'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

R = 'import pandas as pd\n\ndf = pd.read_csv("wait.csv")\n'
M = R + 'g = df.groupby("counter")\nprint(g["wait"].mean())'

EPISODES.append(dict(
    bite='c1', title='groupby(): split, apply, combine',
    idea='A single average hides the differences between groups. groupby() splits the rows into groups that share a name, applies the same calculation to every group, and combines the answers into one small table.',
    check='MCQ: "What does this print?"',
    covers='explanation: why an overall mean is not enough, groupby(), split, pick a column, apply mean(), combine; count() for the size of a group (c1); exam note.',
    setting='A hospital pharmacy with a red, a blue and a green counter: at which counter do patients wait too long? Narrator only.',
    files={'wait.csv': 'counter,wait\nRed,4\nBlue,10\nRed,6\nGreen,3\nBlue,20\nRed,2\nBlue,12\nGreen,9\n'},
    beats=[
        dict(part='Three counters', who='host',
             say='A hospital pharmacy has a red counter, a blue counter, and a green counter. Patients say, we wait too long. But at which counter?',
             screen="Indigo sky, small planet. Three coloured counters with small queues; question mark."),
        dict(part='Three counters', who='host',
             say='For a morning, somebody writes down every patient. The counter, and the waiting time in minutes. Every slip of paper is a row.',
             screen="Eight coloured slips appear: counter and minutes."),
        dict(part='A single average', who='host',
             say='Let us take the mean of the whole column. A little more than eight minutes. That sounds fine. But it does not tell us which counter is slow.',
             screen="print(df[\"wait\"].mean()): 8.25; question mark over the counters.",
             code=R + 'print(df["wait"].mean())', hl=4, out=['8.25']),
        dict(part='By hand', who='host',
             say='How would you do it by hand? You would make a pile for every colour. Then you would work out the average of every pile. Pandas does the same.',
             screen="The slips slide into a red, a blue and a green pile."),
        dict(part='Split', who='host',
             say='The command is group by. In the brackets, we write the column counter. Rows with the same counter come into the same group. This step is called split.',
             screen="g = df.groupby(\"counter\"); three boxes: Blue, Green, Red. SPLIT.",
             code=R + 'g = df.groupby("counter")', hl=4),
        dict(part='Apply', who='host',
             say='Next, we choose the column to work on. It is wait. And we choose a calculation. It is the mean. Pandas now does it for every group. This step is called apply.',
             screen="g[\"wait\"].mean(); mean() stands under every box. APPLY.",
             code=M, hl=5),
        dict(part='Apply', who='host',
             say='Look at the blue group. Its values are on the screen. What is the mean of this group? Make a guess.',
             screen="The blue box glows, question mark below. A held pause.",
             code=M, hl=5),
        dict(part='Combine', who='host',
             say='Fourteen minutes at the blue counter. Six at the green counter. And only four at the red counter.',
             screen="14.0, 6.0, 4.0 drop out of the boxes; the output appears.",
             code=M, hl=5,
             out=['counter', 'Blue     14.0', 'Green     6.0', 'Red       4.0', 'Name: wait, dtype: float64']),
        dict(part='Combine', who='host',
             say='The answers come together in a new, small table. The names of the groups are its labels, in the order of the alphabet. This last step is called combine.',
             screen="The three answers move together. COMBINE."),
        dict(part='The answer', who='host',
             say='Now the pharmacy knows what to do. The blue counter needs another person. The single average was hiding this.',
             screen="A second person joins the blue counter; 8.25 crossed out."),
        dict(part='Read it', who='host',
             say='You will often see all this in a single line. Read it from left to right. Split by counter. Take the column wait. Work out the mean.',
             screen="df.groupby(\"counter\")[\"wait\"].mean(); three parts light up."),
        dict(part='How many?', who='host',
             say='You can change the last part. With count, you see how many values are in each group. Always look at this too. A mean from very few patients can be pure luck.',
             screen="mean() turns into count(): 3, 2, 3.",
             code=R + 'g = df.groupby("counter")\nprint(g["wait"].count())', hl=5,
             out=['counter', 'Blue     3', 'Green    2', 'Red      3', 'Name: wait, dtype: int64']),
        dict(part='Exam note', who='host',
             say='For the exam, remember these words. Split the rows into groups. Apply a calculation to every group. Combine the answers into a new table.',
             screen="EXAM NOTE sticky: split, apply, combine."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a small table, and a group by. Make the groups on paper. Then take only the group whose name is in the last brackets. What is its answer?',
             screen="Slips with question marks fall into two boxes. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
