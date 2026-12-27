# CANONICAL SOURCE for the Line by Line chapter 3.5 script.
# Edit here, never in 3-5/*.md or 3-5/episodes.json: build.py 3-5 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../3-5/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/3-5/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('ORS', 'Zinc', 'Paracetamol', 'Cetirizine', 'strips', 'stock', '42', '165', '200'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

P1 = 'import csv\n\nwith open("sales.csv") as f:'
P2 = P1 + '\n    rows = csv.DictReader(f)\n    for row in rows:\n        print(row)'
def T(q): return ('import csv\n\ntotal = 0\nwith open("sales.csv") as f:\n    rows = csv.DictReader(f)\n    for row in rows:\n'
                  '        n = ' + q + '\n        total = total + n\nprint(total)')

EPISODES.append(dict(
    bite='c3', title='CSV files: every row is a dictionary',
    files={'sales.csv': 'item,qty\nSoap,40\nGel,25\nMask,60\n'},
    idea='A CSV file is plain text: a header line, then one line for each record. DictReader turns every line into a dictionary, with the header as the keys. The values are text, so change them with int before you count.',
    check='MCQ: "What does this print?"',
    covers='explanation: what a CSV file is, with open (c1); csv.DictReader, keys from the header, int before a sum (c3); values are text (c2); exam note.',
    setting='The second shop of Campus Pharmacy sends its sales as a file, sales.csv. Narrator only.',
    beats=[
        dict(part='The file', who='host',
             say='Campus Pharmacy has a second shop. Every evening, it sends Raj a file with its sales. This file is called sales dot csv.',
             screen="Indigo sky, small planet. A second shop; a file sales.csv flies to Raj."),
        dict(part='The file', who='host',
             say='Let us look inside. It is only text. Every line is a record, and a comma stands between the values. That is why it is called CSV. Comma separated values.',
             screen="The file opens: item,qty / Soap,40 / Gel,25 / Mask,60. The commas light up. New word: CSV."),
        dict(part='The file', who='host',
             say='The first line is special. It is the header. It gives the name of every column. Here, item, and quantity.',
             screen="The header line lights up: item, qty."),
        dict(part='Open it', who='host',
             say='First, we open the file, and call it f. The word with is helpful. It closes the file for us, when the block ends.',
             screen="import csv, with open(...) as f: type in.",
             code=P1, hl=3),
        dict(part='Read it', who='host',
             say='Now we need a reader. It comes from the csv module, and it is called DictReader. That is short for dictionary reader.',
             screen="rows = csv.DictReader(f) types in.",
             code=P1 + '\n    rows = csv.DictReader(f)', hl=4),
        dict(part='Read it', who='host',
             say='It takes the header first. These names become the keys. Then it takes the next line, and puts every value under its key. So a line becomes a dictionary.',
             screen="item and qty fly to the labels of two drawers; Soap and 40 fall in."),
        dict(part='Read it', who='host',
             say='A for loop gives us the rows, one after the other. Let us print them.',
             screen="for row in rows: print(row) types in.",
             code=P2, hl=6),
        dict(part='Run it', who='host',
             say='We get three rows, for soap, gel, and mask. The header is not here, because it is now the keys. But look at the numbers. They have quote marks around them.',
             screen="Three dictionaries in the output; the quotes around '40' light up.",
             code=P2, hl=6, out=["{'item': 'Soap', 'qty': '40'}", "{'item': 'Gel', 'qty': '25'}", "{'item': 'Mask', 'qty': '60'}"]),
        dict(part='The total', who='host',
             say='Raj wants the total. So we start with zero. In every round, we take the quantity from the row by its name, and add it to the total.',
             screen="total = 0, n = row[\"qty\"], total = total + n type in.",
             code=T('row["qty"]'), hl=7),
        dict(part='The total', who='host',
             say='Remember the quote marks, and make a guess. What will happen when we run it?',
             screen="A held pause over the program.",
             code=T('row["qty"]'), hl=8),
        dict(part='The total', who='host',
             say='We get a type error. For Python, everything in a file is text. This is not the number forty. It is only text that looks like a number. You cannot add text to a number.',
             screen="TypeError; the value '40' as two letters next to the total 0.",
             code=T('row["qty"]'), hl=8),
        dict(part='The total', who='host',
             say='The cure is short. Put int around it. Now the text becomes a number.',
             screen="n = int(row[\"qty\"]); the quotes fall off.",
             code=T('int(row["qty"])'), hl=7),
        dict(part='Run it again', who='host',
             say='Watch the total grow. First the soap, then the gel, then the mask. And here is the answer for Raj.',
             screen="40, 65, 125; output 125.",
             code=T('int(row["qty"])'), hl=9, out=['125']),
        dict(part='Why by name?', who='host',
             say='Next month, the shop adds a column in front. Does our program still work? It does. We asked for the quantity by its name, and not by its place.',
             screen="A new column date slides in front; qty is still found."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The first line of a CSV file is the header. DictReader gives every row as a dictionary. And the values are text, so change them with int, or float.',
             screen="EXAM NOTE sticky: header, DictReader, int()."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a file, and a loop that adds. Follow the total on paper, round by round. What is in it at the end?',
             screen="A small file with question marks and an empty total box. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
