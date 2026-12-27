# CANONICAL SOURCE for the Line by Line chapter 1.6 script (String operations).
# Edit here, never in 1-6/*.md or 1-6/episodes.json: build.py 1-6 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../1-6/beats.md.
# Narrator only, same planet, art kit and conventions as chapters 1.1 to 1.5.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c3.

ORDER = ['c3']


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/1-6/en.json,
    and the film must never show that check's code or practice p3's slice."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('BP101T', '2:5', '4:8', 'AMX', '2026'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c3
BOX1 = 'batch = "PCM-B12-2027"\n'
BOX2 = 'batch = "IBU-C45-2028"\n'
CODE_0 = BOX1 + 'print(batch[0])'
CODE_4 = BOX1 + 'print(batch[4])'
CODE_A = BOX1 + 'print(batch[0:3])'
CODE_B = BOX1 + 'print(batch[0:3])\nprint(batch[4:7])'
CODE_C = BOX1 + 'print(batch[0:3])\nprint(batch[4:7])\nprint(batch[-4:])'
CODE_E = CODE_C.replace('[0:3]', '[:3]')
CODE_D = BOX2 + 'print(batch[:3])\nprint(batch[4:7])\nprint(batch[-4:])'

EPISODES.append(dict(
    bite='c3', title='Slicing: a piece of a string',
    idea='Every character has an index, counted from 0. text[start:end] takes the characters from start up to, but not including, end. Negative indexes count from the end.',
    check='MCQ: "code = "BP101T". What does print(code[2:5]) show?"',
    covers='explanation: indexing and negative index (c2), slicing (c3); animation slice; glossary Index, Slice; exam note.',
    setting='The same small planet; a medicine box at Campus Pharmacy whose code lies across the screen as twelve numbered tiles; a code panel and its output panel. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='A new box of medicine arrives at Campus Pharmacy. Raj finds a long code printed on it.',
             screen="Indigo sky, small planet. A medicine box lands; its label shows PCM-B12-2027. The Raj, Campus Pharmacy pill."),
        dict(part='The problem', who='host',
             say='This code hides three facts. The medicine, the batch, and the year it expires. How can a program pull them apart?',
             screen="The code grows into twelve tiles; three question cards: Medicine ?, Batch ?, Expires ?."),
        dict(part='Index', who='host',
             say='Look at it the way Python does. Every character has a position number. That number is called its index.',
             screen="New word: INDEX. Numbers pop in one by one under the tiles, 0 to 11."),
        dict(part='Index', who='host',
             say='Python starts counting from zero. So the letter P, the first character, is at index zero.',
             screen="The 0 under P glows; a crossed-out 1 above it."),
        dict(part='Index', who='host',
             say='Write the index in square brackets, and Python gives you that character.',
             screen="Code: print(batch[0]). The P tile lifts; output P.",
             code=CODE_0, hl=2, out=['P']),
        dict(part='Index', who='host',
             say='Before you look, make a guess. What is at index four?',
             screen="Code: print(batch[4]); the output waits. A held pause.",
             code=CODE_4, hl=2),
        dict(part='Index', who='host',
             say='It is the letter B. The dash has a number too, because every character counts.',
             screen="Output B; the B tile lifts; then the dash at 3 glows.",
             code=CODE_4, hl=2, out=['B']),
        dict(part='Slice', who='host',
             say='But Raj does not want single letters. He wants a whole piece. A piece of a string is called a slice.',
             screen="New word: SLICE. Scissors slide in beside the tiles."),
        dict(part='Slice', who='host',
             say='Write where to start, then a colon, then where to end.',
             screen="Code: print(batch[0:3]); start, colon and end light up in turn.",
             code=CODE_A, hl=2),
        dict(part='Slice', who='host',
             say='Start at zero. Stop just before three. The piece is PCM, which is short for paracetamol.',
             screen="A start flag at 0; scissors cut just before 3; the three tiles lift out; output PCM; the Medicine card fills.",
             code=CODE_A, hl=2, out=['PCM']),
        dict(part='Slice', who='host',
             say='Remember this well. The start is taken, but the end is not. This is where most students lose marks.',
             screen="Tile 0 gets a tick 'taken'; tile 3 gets a cross 'not taken'."),
        dict(part='The batch', who='host',
             say='Now the batch number. It starts at index four. Make a guess. What should the end be?',
             screen="Code: print(batch[4:?]); tiles 4, 5, 6 glow softly; a held pause.",
             code=BOX1 + 'print(batch[0:3])'),
        dict(part='The batch', who='host',
             say='The last character we want is at six. So the end must be seven, the next number.',
             screen="The end becomes 7; scissors cut before 7; output B12; the Batch card fills.",
             code=CODE_B, hl=3, out=['PCM', 'B12']),
        dict(part='The batch', who='host',
             say='Here is a quick check. End minus start gives the length of the piece. Count the characters, and you are safe.',
             screen="7 - 4 = 3 beside the three tiles B, 1, 2, with a tick."),
        dict(part='The year', who='host',
             say='The year is at the very end. Python can count backwards too. The last character is at minus one.',
             screen="A second row of numbers pops in from the right: -1, -2, -3, -4."),
        dict(part='The year', who='host',
             say='So start at minus four, and leave the end empty. An empty end means, go right to the end.',
             screen="Code: print(batch[-4:]); the four tiles lift; output 2027; the Expires card fills.",
             code=CODE_C, hl=4, out=['PCM', 'B12', '2027']),
        dict(part='The year', who='host',
             say='You can leave the start empty too. An empty start means, begin from the first character.',
             screen="Code: line 2 becomes print(batch[:3]); the PCM tiles lift; the same output PCM.",
             code=CODE_E, hl=2, out=['PCM', 'B12', '2027']),
        dict(part='The year', who='host',
             say='And do not worry about the code itself. Slicing never changes it. It only gives you a copy of that piece.',
             screen="The three copied pieces sit in the cards; the twelve tiles are still whole, with a tick."),
        dict(part='The next box', who='host',
             say='Now the next box, with a different code. The program stays the same, and the new facts come out.',
             screen="The tiles flip to IBU-C45-2028; the same three cuts; output IBU, C45, 2028.",
             code=CODE_D, hl=1, out=['IBU', 'C45', '2028']),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. Counting starts at zero. A slice takes the start, and stops just before the end. A negative index counts from the end.',
             screen="EXAM NOTE sticky: text[0] first character; text[start:end] stops before end; text[-1] last character."),
        dict(part='Your turn', who='host',
             say='Your turn. You get a new code, with a start and an end. Which characters will the slice take?',
             screen="Six blank tiles with numbers, a start flag and scissors, a question mark. No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
