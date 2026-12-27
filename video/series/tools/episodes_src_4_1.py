# CANONICAL SOURCE for the Line by Line chapter 4.1 script.
# Edit here, never in 4-1/*.md or 4-1/episodes.json: build.py 4-1 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../4-1/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/4-1/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('Paracetamol', 'ORS', 'Zinc', 'B103', 'assay', '45', 'Ibuprofen'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

D = 'import pandas as pd\n\nbox = pd.DataFrame({\n    "qty": [12, 5, 40],\n    "price": [20, 30, 8]},\n    index=["Bandage", "Cotton",\n           "Gloves"])\n'
T1 = ['         qty  price', 'Bandage   12     20', 'Cotton     5     30', 'Gloves    40      8']

EPISODES.append(dict(
    bite='c3', title='DataFrame: a table that stays together',
    idea='Separate lists can fall apart: sort a single list and the values no longer belong together. A DataFrame is a table. Every row has a label, every column has a name, and a row always stays together.',
    check='MCQ: "What does this print?"',
    covers='explanation: why separate lists are risky, DataFrame from a dictionary, index, a single column is a Series (c1, c3, c4), a value by column and label (c2, c3); looks ahead to sorting; exam note.',
    setting='The first-aid box of a college hostel: bandages, cotton and gloves. Narrator only.',
    beats=[
        dict(part='The first-aid box', who='host',
             say='This is the first-aid box of a hostel. It has bandages, cotton, and gloves. For every item, we write down the quantity, and the price.',
             screen="Indigo sky, small planet. An open first-aid box; bandage, cotton, gloves with quantity and price tags."),
        dict(part='Three lists', who='host',
             say='So far, we would make three lists. The first price belongs to the first name. The position holds everything together.',
             screen="Three strips: names, quantity, price; lines join the positions."),
        dict(part='Three lists', who='host',
             say='But now, somebody sorts the price list. Look at the bandages. Their price is wrong now. And Python shows no error message.',
             screen="Only the price strip sorts to 8, 20, 30; the lines turn red."),
        dict(part='A table', who='host',
             say='We need something that keeps every row together. We need a table. And this is our new word. DataFrame. It is a table in Python, with names for the columns, and labels for the rows.',
             screen="New word: DataFrame."),
        dict(part='Build it', who='host',
             say='DataFrames come from a library with the name pandas. We import it, and give it a short name, p d. Almost everybody uses this short name.',
             screen="import pandas as pd types in.",
             code='import pandas as pd', hl=1),
        dict(part='Build it', who='host',
             say='Then we write p d, dot, DataFrame, and give it a dictionary. Every key becomes the name of a column. And its list becomes the values in that column.',
             screen="The dictionary types in; two columns drop down.",
             code='import pandas as pd\n\nbox = pd.DataFrame({\n    "qty": [12, 5, 40],\n    "price": [20, 30, 8]})', hl=4),
        dict(part='Build it', who='host',
             say='Now the rows need their labels. We write them here, after the word index. Every label sits in front of its row.',
             screen="index= types in; three labels slide in front of the rows.",
             code=D.rstrip('\n'), hl=6),
        dict(part='Run it', who='host',
             say='We print it, and here is our table. It has columns with names, and rows with labels. The same picture, on the screen.',
             screen="Run: the printed table.",
             code=D + 'print(box)', hl=8, out=T1),
        dict(part='Read it', who='host',
             say='Read it like a register. A row is a single item, with everything about it. A column is a single question, for all the items.',
             screen="The row Cotton lights up, then the column price."),
        dict(part='One column', who='host',
             say='We can take a column out of the table. We write its name in square brackets. We get all the prices, and the labels come with them. A single column like this is called a Series.',
             screen="The price column slides out with its labels; tag: Series.",
             code=D + 'print(box["price"])', hl=8,
             out=['Bandage    20', 'Cotton     30', 'Gloves      8', 'Name: price, dtype: int64']),
        dict(part='One value', who='host',
             say='And now we add a second pair of brackets, with the word Cotton. Make a guess. What will we see?',
             screen="box[\"price\"][\"Cotton\"] types in; question mark. A held pause.",
             code=D + 'print(box["price"]["Cotton"])', hl=8),
        dict(part='One value', who='host',
             say='We see thirty. First, Python takes the column. Then it looks for the label. No counting of positions.',
             screen="Column lights, then row; the cell 30 glows.",
             code=D + 'print(box["price"]["Cotton"])', hl=8, out=["30"]),
        dict(part='Sort it again', who='host',
             say='Do you remember the trouble with the lists? Let us sort the table by price. The gloves go up, and they take their quantity with them. Every row stays together.',
             screen="sort_values: whole rows move; no value gets lost.",
             code=D + 'print(box.sort_values("price"))', hl=8,
             out=['         qty  price', 'Gloves    40      8', 'Bandage   12     20', 'Cotton     5     30']),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A DataFrame is a table. A Series is a single column of it. And the index holds the labels of the rows.',
             screen="EXAM NOTE sticky: DataFrame, Series, index."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a small table, and a line with two pairs of brackets. First find the column. Then find the row. What will the screen show?',
             screen="A table with question marks; two brackets. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
