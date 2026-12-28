# CANONICAL SOURCE for the Line by Line chapter 4.5 script.
# Edit here, never in 4-5/*.md or 4-5/episodes.json: build.py 4-5 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../4-5/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/4-5/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('B102', 'B108', 'slow', 'Metformin'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

R = 'import pandas as pd\n\ndf = pd.read_csv("shelf.csv")\nlow = df["stock"] < 10\nsoon = df["months"] < 3\n'

EPISODES.append(dict(
    bite='c3', title='Two conditions: or, and',
    idea='Each condition gives a column of True and False. The bar | keeps a row if at least one answer is True; the sign & keeps it only if both are True. The words or and and do not work on whole columns, and each condition needs its own round brackets.',
    check='MCQ: "What does this print?"',
    covers='explanation: two masks, | and &, row by row; why or fails (ValueError); round brackets around each condition (c3); links to the mask film of 3.4; exam note.',
    setting='Raj checks the shelf at Campus Pharmacy: what is running out, what expires soon? Narrator only.',
    files={'shelf.csv': 'name,stock,months\nORS,4,20\nSoap,30,12\nSyrup,40,2\nCream,6,1\nCotton,50,30\n'},
    beats=[
        dict(part='The shelf', who='host',
             say='Raj checks the shelf at Campus Pharmacy. Some products are running out. And some will expire soon. He wants to find both, before a customer does.',
             screen="Indigo sky, small planet. A shelf with five products; one nearly empty, one with a clock."),
        dict(part='The shelf', who='host',
             say='Here is his table. For every product, it shows the stock. And it shows how many months are left until it expires.',
             screen="The table: name, stock, months."),
        dict(part='Two questions', who='host',
             say='The first question. Is the stock less than ten? Pandas answers for every row, True or False. You know this from the vaccine fridge. It is a mask.',
             screen="low = df[\"stock\"] < 10; a column of True/False chips.",
             code=R, hl=4),
        dict(part='Two questions', who='host',
             say='The next question. Will it expire in less than three months? Again, an answer for every row. Now we have a pair of masks. We call them low, and soon.',
             screen="soon = df[\"months\"] < 3; another column of chips.",
             code=R, hl=5),
        dict(part='Or', who='host',
             say='Raj must look at a product if it is low, or if it expires soon. In pandas, or is a thin standing line. It is called the bar.',
             screen="A big | between low and soon: or."),
        dict(part='Or', who='host',
             say='Python goes row by row. If at least a single answer is True, the row stays. If both are False, the row goes. How many rows will stay? Make a guess.'.replace('at least a single answer', 'any answer'),
             screen="Chips join row by row into a result column with question marks. A held pause.",
             code=R + 'print(df[low | soon])', hl=6),
        dict(part='Or', who='host',
             say='Three of the rows stay. ORS is low. The syrup will expire soon. And the cream is both. Soap and cotton are fine, so they are gone.',
             screen="The result column fills; three rows glow; the output appears.",
             code=R + 'print(df[low | soon])', hl=6,
             out=['    name  stock  months', '0    ORS      4      20', '2  Syrup     40       2', '3  Cream      6       1']),
        dict(part='And', who='host',
             say='Now a different question. Which product is low, and also expires soon? For and, we use this sign. It is on the key of the number seven.'.replace(' It is on the key of the number seven.', ' It is called the ampersand.'),
             screen="The | turns into &: and."),
        dict(part='And', who='host',
             say='This time, both answers must be True. Go through the rows yourself. Which rows will stay? Make a guess.',
             screen="Result column with question marks. A held pause.",
             code=R + 'print(df[low & soon])', hl=6),
        dict(part='And', who='host',
             say='Only the cream. It is low, and it expires soon. Every other row has a False somewhere, and that is enough to send it away.',
             screen="Only Cream stays.",
             code=R + 'print(df[low & soon])', hl=6,
             out=['    name  stock  months', '3  Cream      6       1']),
        dict(part='Why not the word?', who='host',
             say='But why not simply write the word or? Try it, and Python stops with an error message. The word or needs a single True or False. Here, it gets a whole column of them. So use the signs.',
             screen="low or soon → ValueError: The truth value of a Series is ambiguous.",
             code=R + 'print(df[low or soon])', hl=6),
        dict(part='Round brackets', who='host',
             say='You can also write both questions in a single line. Then put each question in its own round brackets. Without them, Python joins the wrong things first.',
             screen="(df[\"stock\"] < 10) | (df[\"months\"] < 3); the round brackets glow."),
        dict(part='Remember', who='host',
             say='Here is a way to remember. Or opens the door wide, so more rows come in. And makes the door narrow, so fewer rows come in.',
             screen="Two doors: or, wide; and, narrow."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The bar means or, any answer is True. The ampersand means and, both must be True. And every condition gets round brackets.',
             screen="EXAM NOTE sticky: |, &, ( )."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a pair of masks, joined by a sign. First, which sign is it? Then go row by row, and write True or False. How many are True?',
             screen="Two columns of question marks and a sign. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
