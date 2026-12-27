# CANONICAL SOURCE for the Line by Line chapter 3.2 script.
# Edit here, never in 3-2/*.md or 3-2/episodes.json: build.py 3-2 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../3-2/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']
SINGLE_QUANTITIES = {('eighty', 'five')}


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/3-2/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('Ravi', '54', 'patient', 'Aspirin', 'Insulin', 'Meena', 'allerg', 'stock'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

D = 'price = {\n    "Soap": 40,\n    "Gel": 85,\n    "Mask": 10\n}'
def P(x): return D + '\n' + x

EPISODES.append(dict(
    bite='c3', title='Dictionaries: find it by name',
    idea='A list finds a value by its place. A dictionary finds it by its name: every value has a key, like a label on a drawer.',
    check='MCQ: "What does this print?"',
    covers='explanation: key and value, lookup (c3); updating and adding (c4); a missing key gives KeyError (e1); exam note.',
    setting='The price list of Campus Pharmacy becomes a cabinet with a label on every drawer. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='A customer asks Raj, how much is the hand gel? Raj has all his prices in a list.',
             screen="Indigo sky, small planet. A customer's question; a row of boxes: 40, 85, 10."),
        dict(part='The problem', who='host',
             say='But a list only knows place numbers. Which of these is the gel? Raj has to remember it. And a real shop has hundreds of products.',
             screen="Index 0, 1, 2 under the boxes, a question mark over each; more and more boxes."),
        dict(part='Labels', who='host',
             say='So let us do what every shop does. Put a label on every drawer. Now you read the label, open the drawer, and there is the price.',
             screen="A cabinet with the labels Soap, Gel, Mask; the Gel drawer opens: 85."),
        dict(part='Labels', who='host',
             say='In Python, this is a dictionary. The label is called the key. What is inside is called the value.',
             screen="New word: DICTIONARY; arrows: key, value."),
        dict(part='Write it', who='host',
             say='We write it in curly braces. First the key, then a colon, then the value. After each pair, a comma.',
             screen="price = { \"Soap\": 40, ... } types in; the drawers appear with the lines.",
             code=D, hl=2),
        dict(part='Look it up', who='host',
             say='Now the customer wants the price of the gel. We do not write a place number. We write the key, in square brackets.',
             screen="print(price[\"Gel\"]) types in.",
             code=P('print(price["Gel"])'), hl=6),
        dict(part='Look it up', who='host',
             say='Python reads the labels, finds Gel, and opens the drawer. Eighty five rupees.',
             screen="The Gel drawer opens; output 85.",
             code=P('print(price["Gel"])'), hl=6, out=['85']),
        dict(part='Change it', who='host',
             say='Next, the price of the mask goes up. We write the key again, and give it a new value.',
             screen="price[\"Mask\"] = 15 types in.",
             code=P('price["Mask"] = 15\nprint(price["Mask"])'), hl=6),
        dict(part='Change it', who='host',
             say='Make a guess. Will there be a second drawer for the mask? Or will the old price go away?',
             screen="A held pause; two pictures with question marks.",
             code=P('price["Mask"] = 15\nprint(price["Mask"])'), hl=6),
        dict(part='Change it', who='host',
             say='The old price goes away. A key can be there only once. So now, the mask is fifteen rupees.',
             screen="10 flies out of the drawer, 15 goes in; output 15.",
             code=P('price["Mask"] = 15\nprint(price["Mask"])'), hl=7, out=['15']),
        dict(part='Add to it', who='host',
             say='And what if the key is new? Raj starts to sell a pain balm. The line looks just the same.',
             screen="price[\"Balm\"] = 60 types in.",
             code=P('price["Mask"] = 15\nprice["Balm"] = 60\nprint(len(price))'), hl=7),
        dict(part='Add to it', who='host',
             say='There is no label with this name. So Python makes a new drawer. Now we have four of them.',
             screen="A fourth drawer slides in; output 4.",
             code=P('price["Mask"] = 15\nprice["Balm"] = 60\nprint(len(price))'), hl=8, out=['4']),
        dict(part='A wrong label', who='host',
             say='Now be careful with this. Somebody types gel with a small letter. Will Python find it?',
             screen="print(price[\"gel\"]); a held pause.",
             code=P('price["Mask"] = 15\nprice["Balm"] = 60\nprint(price["gel"])'), hl=8),
        dict(part='A wrong label', who='host',
             say='It will not. We get a key error. For Python, a small letter and a capital letter are different. The key must match exactly.',
             screen="KeyError: 'gel'; the labels Gel and gel side by side.",
             code=P('price["Mask"] = 15\nprice["Balm"] = 60\nprint(price["gel"])'), hl=8),
        dict(part='List or dictionary?', who='host',
             say='So which should you use? If the order matters, use a list. If you want to find things by name, use a dictionary.',
             screen="Two cards: list, numbered boxes; dictionary, labelled drawers."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A dictionary keeps pairs of key and value, in curly braces. An old key changes the value. A new key adds a pair.',
             screen="EXAM NOTE sticky: the pair, old key, new key, wrong key."),
        dict(part='Your turn', who='host',
             say='Your turn. You will see a dictionary, and a key in square brackets. Read the labels. Which drawer opens, and what is inside?',
             screen="A cabinet with question marks. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
