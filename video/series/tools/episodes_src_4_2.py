# CANONICAL SOURCE for the Line by Line chapter 4.2 script.
# Edit here, never in 4-2/*.md or 4-2/episodes.json: build.py 4-2 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../4-2/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c1.

ORDER = ['c1']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/4-2/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('3012', '42', 'ORS', 'Zinc', 'Paracetamol', 'tab'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

R = 'import pandas as pd\n\ndf = pd.read_csv("sales.csv")'
M = 'import pandas as pd\n\ndf = pd.read_csv("monday.csv")'
S1 = '\nprint(df["qty"].sum())'

EPISODES.append(dict(
    bite='c1', title='read_csv: the whole file in a single line',
    idea='pandas reads a whole CSV file with a single line: the header becomes the column names, every line becomes a row, and columns with only numbers become numbers. A single strange value keeps the whole column as text.',
    check='MCQ: "What does this print?"',
    covers='explanation: pd.read_csv, header, the default index 0 1 2, types per column, .sum() (c1); a column that stays text; looks back to 3.5 and ahead to 4.4; exam note.',
    setting='The sales file of the second shop, from the film of chapter 3.5. Narrator only.',
    files={'sales.csv': 'item,qty\nSoap,40\nGel,25\nMask,60\n', 'monday.csv': 'item,qty\nSoap,40\nGel,?\nMask,60\n'},
    beats=[
        dict(part='An old friend', who='host',
             say='Do you remember this file? It comes from the second shop. Every line has an item, and how many of them were sold.',
             screen="Indigo sky, small planet. The paper sales.csv from chapter 3.5."),
        dict(part='An old friend', who='host',
             say='Last time, we opened the file, wrote a loop, and turned text into numbers. That was a lot of work, just for a total.',
             screen="The nine-line program of chapter 3.5, small, next to the file."),
        dict(part='A single line', who='host',
             say='With pandas, all of this is a single line. We write p d, dot, read csv, and the name of the file. The result is a DataFrame. Many people call it d f.',
             screen="The old program folds up; df = pd.read_csv(\"sales.csv\") types in.",
             code=R, hl=3),
        dict(part='What it does', who='host',
             say='Let us look inside this line. First, pandas takes the header. These words become the names of the columns.',
             screen="The header line flies out of the paper and becomes the head of a table.",
             code=R, hl=3),
        dict(part='What it does', who='host',
             say='Then it goes on, line by line. It cuts at every comma, and puts the values into a row.',
             screen="Lines fly over, cut at the comma, into rows.",
             code=R, hl=3),
        dict(part='What it does', who='host',
             say='And then comes the clever part. It looks at every column. Are there only numbers in it? Then the column becomes a column of numbers. The names stay text.',
             screen="A lens moves over each column; tags: text, number.",
             code=R, hl=3),
        dict(part='Run it', who='host',
             say='We print the table. Our values are all there. But look at the left side. Who wrote zero, one, two?'.replace('zero, one, two', 'these numbers'),
             screen="Run: the table; the index 0 1 2 lights up.",
             code=R + '\nprint(df)', hl=4,
             out=['   item  qty', '0  Soap   40', '1   Gel   25', '2  Mask   60']),
        dict(part='Run it', who='host',
             say='Pandas did. Our file has no labels for the rows. So pandas counts them, and it starts at zero.',
             screen="The three labels count up.",
             code=R + '\nprint(df)', hl=4),
        dict(part='The total', who='host',
             say='Now the total. We take the column, quantity, and call sum. No loop, and no int. Make a guess. What will we see?',
             screen="print(df[\"qty\"].sum()) types in; question mark. A held pause.",
             code=R + S1, hl=4),
        dict(part='The total', who='host',
             say='A hundred and twenty five. It is the same answer as last time, from a program with far less to write.'.replace('A hundred and twenty five. It is the same answer', 'It is the same answer'),
             screen="Run: 125.",
             code=R + S1, hl=4, out=['125']),
        dict(part='A strange value', who='host',
             say='Now, stay careful. This is the file from Monday. Nobody counted the gel, so somebody typed a question mark.',
             screen="A second paper, monday.csv; the line Gel,? lights up."),
        dict(part='A strange value', who='host',
             say='We run the same program with this file. What do you think? An error message? Or a number?',
             screen="The file name changes to monday.csv; question mark. A held pause.",
             code=M + S1, hl=3),
        dict(part='A strange value', who='host',
             say='Neither. Because of a single question mark, the whole column stays text. And with text, sum just puts the pieces together, side by side.',
             screen="Output 40?60; the column's tag flips from number to text.",
             code=M + S1, hl=4, out=['40?60']),
        dict(part='A strange value', who='host',
             say='No error, just nonsense. So make this your habit. After reading a file, print the table and look at it, before you count anything. How we clean such values, you will learn in chapter four point four.'.replace('chapter four point four', 'a later chapter'),
             screen="A habit card: read, look, then count."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Read csv turns a file into a DataFrame. The first line gives the names of the columns. And a column with only numbers becomes numbers.',
             screen="EXAM NOTE sticky: pd.read_csv, first line, only numbers."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a small file, and a program that reads it. Are there only numbers in the column? Then add them on paper. What will the screen show?',
             screen="A paper with question marks, an arrow, a table. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
