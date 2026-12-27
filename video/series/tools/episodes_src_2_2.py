# CANONICAL SOURCE for the Line by Line chapter 2.2 script (Nested conditions).
# Edit here, never in 2-2/*.md or 2-2/episodes.json: build.py 2-2 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../2-2/beats.md.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c2.

ORDER = ['c2']
SINGLE_QUANTITIES = set()


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/2-2/en.json,
    and the film must never show the programs of that lesson's checks or practice tasks."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('pregnant', 'fridge', 'weight', 'age', 'dose', 'temp'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c2
FULL = ('needs_rx = {}\nhas_rx = {}\nif needs_rx:\n    if has_rx:\n        print("Sell it")\n    else:\n'
        '        print("Ask for Rx")\nelse:\n    print("No Rx needed")')
SHORT = 'needs_rx = True\nhas_rx = False\nif needs_rx:\n    if has_rx:\n        print("Sell it")\n{0}else:\n{0}    print("No Rx needed")'

EPISODES.append(dict(
    bite='c2', title='Nested if: which else belongs to which if?',
    idea='An if inside another if is asked only when the outer answer is True. Each level adds four spaces, and an else belongs to the if at the same indentation.',
    check='MCQ: "In nested code, how does Python know which if an else belongs to?"',
    covers='explanation: nested if (c1), levels and pairing (c2); animation nest; glossary Nested if, Inner, Outer; the silent wrong decision of c2; exam note.',
    setting='The counter at Campus Pharmacy; the first question is a card, the second lives inside a room that opens only when the first answer is True. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='Raj is at the counter of Campus Pharmacy. Some medicines need a prescription. Some do not.',
             screen="Indigo sky, small planet. A counter with two medicines: one marked Rx, one plain. The Raj, Campus Pharmacy pill."),
        dict(part='The problem', who='host',
             say='So he asks a first question. Does this medicine need a prescription? If it does not, he simply gives it.',
             screen="The first question card: needs a prescription? The False road leads to 'No prescription needed'."),
        dict(part='A question inside a question', who='host',
             say='But if it does, he asks a second question. Does the customer have one?',
             screen="The True road leads into a room; inside it, the second question card."),
        dict(part='A question inside a question', who='host',
             say='Look where the second question lives. It is inside the first. Raj asks it only when the first answer is yes. In Python, this is called a nested if.',
             screen="The room glows. New word: NESTED IF, an if inside another if."),
        dict(part='Write it', who='host',
             say='Let us write it. The first two lines are the facts. This medicine needs a prescription, and the customer does not have one.',
             screen="Code types in: needs_rx = True, has_rx = False. A small tag: rx = prescription.",
             code='needs_rx = True\nhas_rx = False', hl=2),
        dict(part='Write it', who='host',
             say='Now the first question. Everything that belongs to it moves four spaces to the right.',
             screen="if needs_rx: types in; a green band marks the first four spaces.",
             code=FULL.format('True', 'False'), hl=3),
        dict(part='Write it', who='host',
             say='The second question goes inside. And the line below it moves four more. That makes eight.',
             screen="if has_rx: and print(\"Sell it\"); a second band marks the next four spaces.",
             code=FULL.format('True', 'False'), hl=4),
        dict(part='Which else?', who='host',
             say='Now there are two else lines. The first else starts after four spaces. So it belongs to the inner if.',
             screen="else: and Ask for a prescription; a blue line joins it to if has_rx.",
             code=FULL.format('True', 'False'), hl=6),
        dict(part='Which else?', who='host',
             say='The last one starts at the left edge. So it belongs to the outer if. An else pairs with the if that lines up with it.',
             screen="else: and No prescription needed; a pink line joins it to if needs_rx.",
             code=FULL.format('True', 'False'), hl=8),
        dict(part='Run it', who='host',
             say='Run it. The first answer is True, so Python goes inside. The second answer is False. So it prints, ask for a prescription.',
             screen="The ball rolls to the first card, enters the room, and turns off at False.",
             code=FULL.format('True', 'False'), hl=7, out=['Ask for Rx']),
        dict(part='Run it', who='host',
             say='The next customer wants cough drops. They do not need a prescription. Make a guess. Which line will Python print?',
             screen="needs_rx = False. The output waits. A held pause.",
             code=FULL.format('False', 'False'), hl=1),
        dict(part='Run it', who='host',
             say='The first answer is False. So Python skips the whole room, and goes to the outer else. It never asked the second question.',
             screen="The ball rolls past the room, which stays dark; output No Rx needed.",
             code=FULL.format('False', 'False'), hl=9, out=['No Rx needed']),
        dict(part='Four small spaces', who='host',
             say='Now watch how a small mistake becomes a big one. Here is a shorter program. It has only one else, at the left edge.',
             screen="The short program: one else, joined by a pink line to if needs_rx.",
             code=SHORT.format(''), hl=6),
        dict(part='Four small spaces', who='host',
             say='Someone pushes that else four spaces to the right. It still looks neat. Python shows no error.',
             screen="The else and its line slide right; the pink line snaps to if has_rx and turns blue.",
             code=SHORT.format('    '), hl=6),
        dict(part='Four small spaces', who='host',
             say='The medicine needs a prescription, and the customer has none. Read it slowly. What will it print?',
             screen="The two facts light up. A held pause.",
             code=SHORT.format('    '), hl=1),
        dict(part='Four small spaces', who='host',
             say='It prints, no prescription needed. That is wrong, and it is dangerous!',
             screen="Output No Rx needed, with a red cross.",
             code=SHORT.format('    '), hl=7, out=['No Rx needed']),
        dict(part='Four small spaces', who='host',
             say='The else now lines up with the inner if, so it belongs to the inner if. Python follows the spaces, not what you meant.',
             screen="The blue line joins else to if has_rx; a banner: Python follows the spaces.",
             code=SHORT.format('    '), hl=6),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. A nested if is an if inside another if. Each level adds four spaces. And an else pairs with the if at the same indentation.',
             screen="EXAM NOTE sticky: Nested if, Each level, else."),
        dict(part='Your turn', who='host',
             say='Your turn. Look at every else line, and go straight up. Which if does it meet?',
             screen="A blank staircase of ifs and elses with question marks. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
