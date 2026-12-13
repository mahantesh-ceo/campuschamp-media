# CANONICAL SOURCE for the Line by Line chapter 1.3 scripts (Variables and data types).
# Edit here, never in 1-3/*.md or 1-3/episodes.json: build.py 1-3 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Episode map: ../1-3/beats.md.
# Narrator only, same planet, art kit and conventions as chapters 1.1 and 1.2.

# Full planned order; build.py accepts any approved prefix of it.
ORDER = ['c1', 'c2', 'c3', 'c4', 'c5', 'w1', 'e1', 'p1', 'p2', 'p3', 'p4', 'r2']

# One quantity said in words counts as one number.
SINGLE_QUANTITIES = {('six', 'hundred', 'fifty')}

# The practice targets, filled in as their episodes are written; each must equal its bite in en.json.
PRACTICE = {}


def check_lesson(lesson, run):
    """Each episode's stated check must be the check its bite carries in content/bp101t/1-3/en.json."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
    built = {ep['bite'] for ep in EPISODES}
    for bite, want in PRACTICE.items():
        chk = bites.get(bite, {}).get('check') or {}
        have = {k: chk.get(k) for k in want}
        if bite in built and have != want:
            problems.append(f"{bite}: episode task {want!r} differs from the bite {have!r}")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c1
# The 1.1 label (Episode 8) typed 250 twice: the reason to want a variable.
CODE_C1_LABEL = (
    'print("Strength  :", 250, "mg")\n'
    'print("Daily dose:", 250 * 3, "mg")'
)
CODE_C1_STORE = 'dose_mg = 500'
CODE_C1_USE = (
    'dose_mg = 500\n'
    'print("Dose:", dose_mg, "mg")'
)
CODE_C1_CHANGE = (
    'dose_mg = 500\n'
    'dose_mg = 650\n'
    'print("Dose:", dose_mg, "mg")'
)
CODE_C1_NEWLABEL = (
    'strength_mg = 250\n'
    'print("Strength  :", strength_mg, "mg")\n'
    'print("Daily dose:", strength_mg * 3, "mg")'
)
EPISODES.append(dict(
    bite='c1', title='What is a variable?',
    idea='A variable is a labelled box: a name that stores a value. The = sign means store (assignment), you use the value by its name, and you can replace it at any time.',
    check='MCQ: "What does dose_mg = 500 do?"',
    covers='learn 1 (store and change a value); explanation 1; animation boxes; glossary Variable, Value, Assignment; exam short Q "What is a variable?".',
    setting='The same small planet in a deep indigo sky; a Campus Pharmacy shelf of labelled boxes. Narrator only.',
    beats=[
        dict(part='Episode 1', who='host',
             say='Remember the medicine label from the first lesson? You wrote the strength, two hundred and fifty, straight into the code.',
             screen="Indigo sky, small planet. A 'Lesson 1.1 · Episode 8' pill. A code panel with the two label lines; both 250s glow amber.",
             code=CODE_C1_LABEL),
        dict(part='Episode 1', who='host',
             say='Now the doctor changes the strength. You must find every two hundred and fifty and change each of them. Miss any, and the label is wrong.',
             screen="A prescription slip slides in: 'Strength: 500 mg'. The first 250 flips to 500; the second stays 250 and turns red. A red 'Label wrong' tag.",
             code=CODE_C1_LABEL),
        dict(part='Episode 1', who='host',
             say='A pharmacy shelf has a better idea. Every box has a label. The label says what is inside, and the box holds it.',
             screen="A Campus Pharmacy shelf rises on the planet: labelled boxes (Paracetamol, Amoxicillin, Cetirizine). A hand points at one label, then the box lid opens."),
        dict(part='Episode 1', who='host',
             say='Python has labelled boxes too. They are called variables.',
             screen="One box slides off the shelf to the centre. 'New word: variable' pill. Under the box: 'name' points at the label, 'value' points inside."),
        dict(part='Episode 1', who='host',
             say='Here is how you make one. dose underscore m g, equals, five hundred.',
             screen="A code panel; the line 'dose_mg = 500' types itself, key by key.",
             code=CODE_C1_STORE, hl=1),
        dict(part='Episode 1', who='host',
             say='Python makes a box, writes dose underscore m g on the label, and puts five hundred inside.',
             screen="An empty box appears beside the code; the name dose_mg flies from the line onto its label; 500 flies from the line and drops inside.",
             code=CODE_C1_STORE, hl=1),
        dict(part='Episode 1', who='host',
             say='Read this equals sign as store. Store five hundred in a box called dose underscore m g.',
             screen="The = in the line glows amber; a tag above it reads 'store'. An arrow runs from 500 (right) to dose_mg (left).",
             code=CODE_C1_STORE, hl=1),
        dict(part='Episode 1', who='host',
             say='In maths, equals means both sides are the same. In Python, it means store the value on the right in the name on the left. This is called assignment.',
             screen="Left: a maths slate 'x = y' with 'same' under it, greyed and crossed. Right: the code line with 'value → name' and the pill 'New word: assignment'.",
             code=CODE_C1_STORE, hl=1),
        dict(part='Episode 1', who='host',
             say='Now use the box by its name. Python looks inside the box, and print shows the value.',
             screen="A second line types itself: print(\"Dose:\", dose_mg, \"mg\"). The amber bar runs both lines; a light beam from dose_mg in the print line to the box; 500 lifts out into the output.",
             code=CODE_C1_USE, hl=2, out=['Dose: 500 mg']),
        dict(part='Episode 1', who='host',
             say='You can change what is inside at any time. A new line stores six hundred and fifty in the same box.',
             screen="A new line 'dose_mg = 650' slides in between the two; the box lid opens and 650 hovers above it.",
             code=CODE_C1_CHANGE, hl=2),
        dict(part='Episode 1', who='host',
             say='The old value is gone. A box holds only its newest value.',
             screen="500 is lifted out of the box and fades away; 650 drops in. The box label stays dose_mg.",
             code=CODE_C1_CHANGE, hl=2),
        dict(part='Episode 1', who='host',
             say='So when print looks inside, it finds six hundred and fifty.',
             screen="The amber bar runs all three lines; the beam from dose_mg to the box; the output shows the new value, and the value in the output glows.",
             code=CODE_C1_CHANGE, hl=3, out=['Dose: 650 mg']),
        dict(part='Episode 1', who='host',
             say='Back to the label. Keep the strength in a variable, and use its name everywhere. When the strength changes, you change a single line.',
             screen="The label code returns, rewritten: strength_mg = 250 on top; both uses now read strength_mg (they glow with a link line to the box). The top value flips to 500 and both uses glow mint.",
             code=CODE_C1_NEWLABEL, hl=1),
        dict(part='Episode 1', who='host',
             say='For the exam, a variable is a named place in memory that stores a value. And the equals sign means store.',
             screen="EXAM NOTE sticky: 'Variable = a named place in memory that stores a value.  = means store (assignment).  Example: dose_mg = 500'."),
        dict(part='Episode 1', who='host',
             say='Every box needs a good label. Which names does Python allow, and which ones break your code? That is next.',
             screen="The shelf returns; a label maker prints a blank label; two name cards hover beside it: patient_weight (mint tick) and patient weight (red question mark). Fade out.",
             hold=4, pause=2.0),
    ]))
