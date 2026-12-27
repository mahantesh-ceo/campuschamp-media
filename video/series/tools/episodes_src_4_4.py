# CANONICAL SOURCE for the Line by Line chapter 4.4 script.
# Edit here, never in 4-4/*.md or 4-4/episodes.json: build.py 4-4 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../4-4/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c5.

ORDER = ['c5']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/4-4/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('B107', '6.3', 'dissolution', 'hardness', '92'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

R = 'import pandas as pd\n\ndf = pd.read_csv("health.csv")\n'

EPISODES.append(dict(
    bite='c5', title='Missing values: drop them or fill them?',
    idea='An empty cell does not mean zero. It means nobody knows. pandas can skip it, drop the row, or fill the gap with an estimate such as the median. In a record, never fill: a filled value is invented.',
    check='MCQ: "What does this print?"',
    covers='explanation: NaN, mean() skips gaps, why zero is wrong, dropna(), subset, fillna() with the median, data integrity (c5); uses the median from 4.3; exam note.',
    setting='A health check at a college: pulse and hours of sleep of five students. Narrator only.',
    files={'health.csv': 'name,pulse,sleep\nAsha,72,7\nRavi,,6\nMeera,80,\nImran,68,8\nDivya,76,5\n'},
    beats=[
        dict(part='Two gaps', who='host',
             say='There is a health check at a college. For five students, the nurse writes down the pulse, and the hours of sleep.',
             screen="Indigo sky, small planet. Five students; a table with pulse and sleep fills up."),
        dict(part='Two gaps', who='host',
             say='But the table has gaps. Ravi came late, so nobody took his pulse. And Meera forgot to say how long she sleeps. Pandas shows such a gap as N a N. It means, not a number.',
             screen="Two cells stay empty; they turn into NaN."),
        dict(part='pandas skips', who='host',
             say='What is the average pulse? We ask for the mean. Pandas simply skips the gap. It adds up four values, and divides by four.'.replace('It adds up four values, and divides by four.', 'It works with the values that are there.'),
             screen="p.mean(): 74.0; the gap is stepped over.",
             code=R + 'p = df["pulse"]\nprint(p.mean())', hl=5, out=['74.0']),
        dict(part='Is it zero?', who='host',
             say='Now somebody says, I do not like gaps. Let us write a zero there. The word for this is fill n a. What happens to the average? Make a guess.',
             screen="fillna(0) types in; the gap becomes 0; question mark. A held pause.",
             code=R + 'p = df["pulse"].fillna(0)\nprint(p.mean())', hl=4),
        dict(part='Is it zero?', who='host',
             say='The average falls far too low. And think about it. A pulse of zero? But Ravi is alive and well. An empty cell does not mean zero. It means, we do not know.',
             screen="59.2 in red; Ravi waves; empty is not zero.",
             code=R + 'p = df["pulse"].fillna(0)\nprint(p.mean())', hl=5, out=['59.2']),
        dict(part='Drop', who='host',
             say='So here are two honest ways. The first is to drop a row that has a gap. We write drop n a. How many rows will stay? Make a guess.'.replace('two honest ways. The first is', 'honest ways to handle a gap. You can choose'),
             screen="df.dropna() types in; question mark. A held pause.",
             code=R + 'd = df.dropna()\nprint(len(d))', hl=4),
        dict(part='Drop', who='host',
             say='Only three. Ravi is gone, and Meera is gone. But wait. Her pulse was fine. We wanted the pulse, and we threw a good value away.',
             screen="Two rows slide out; Meera's 80 glows as it leaves.",
             code=R + 'd = df.dropna()\nprint(len(d))', hl=5, out=['3']),
        dict(part='Drop', who='host',
             say='So tell pandas where to look. With the word subset, it checks only the column pulse. Now Meera stays, and only Ravi leaves.',
             screen="subset=[\"pulse\"]; Meera's row comes back.",
             code=R + 'd = df.dropna(subset=["pulse"])\nprint(len(d))', hl=4, out=['4']),
        dict(part='Fill', who='host',
             say='The other way is to fill the gap with an estimate. A good choice is the median, the value in the middle. A single strange value cannot pull it.',
             screen="The four sleep values in order; the middle glows: 6.5."),
        dict(part='Fill', who='host',
             say='We take the column sleep, and fill the gap with its median. Look at the third value. Meera gets this middle value. And the gap is closed.'.replace('Look at the third value. ', ''),
             screen="fillna(s.median()); the gap becomes 6.5, drawn in another colour.",
             code=R + 's = df["sleep"]\ns = s.fillna(s.median())\nprint(list(s))', hl=5, out=['[7.0, 6.0, 6.5, 8.0, 5.0]']),
        dict(part='Be honest', who='host',
             say='But stop. Nobody measured this value. We made it up. In the record of a patient, or in the record of a lab, that is not allowed. There, a gap stays a gap, until somebody measures again.',
             screen="A patient record with 6.5 stamped: invented; then the gap returns with a note."),
        dict(part='Be honest', who='host',
             say='So fill only a copy, for example for a chart. And write in your report how you filled it.',
             screen="A copy of the table goes to a chart; a note: filled with the median."),
        dict(part='Which way?', who='host',
             say='Before you touch a gap, ask yourself. Which column do I need? Is this a record? And will people know what I did?',
             screen="Three question cards."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. N a N is a missing value, and it is not zero. Drop n a removes rows with a gap. Fill n a puts a value into the gap.',
             screen="EXAM NOTE sticky: NaN, dropna(), fillna()."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a small table with some gaps, and the program calls drop n a. Go row by row. Is there a gap in it? How many rows will stay?',
             screen="A table with question marks and gaps. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
