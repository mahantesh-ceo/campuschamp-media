# CANONICAL SOURCE for the Line by Line chapter 1.3 scripts (Variables and data types).
# Edit here, never in 1-3/*.md or 1-3/episodes.json: build.py 1-3 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Episode map: ../1-3/beats.md.
# Narrator only, same planet, art kit and conventions as chapters 1.1 and 1.2.

# Full planned order; build.py accepts any approved prefix of it.
ORDER = ['c1', 'c2', 'c3', 'c4', 'c5', 'w1', 'e1']  # video budget, 2026-12-15: no practice or recap films

# One quantity said in words counts as one number.
SINGLE_QUANTITIES = {('six', 'hundred', 'fifty'), ('fifty', 'two', 'five'), ('five', 'hundred', 'five', 'hundred', 'five', 'hundred')}  # the repeated text read aloud  # 'fifty two point five' is one weight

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

# ---------------------------------------------------------------- c2
# Every broken name is shown with Python's real message; the fix follows each one.
CODE_C2_NUM = '2nd_dose = 250'
CODE_C2_SPACE = 'patient weight = 52'
CODE_C2_HYPHEN = 'dose-mg = 500'
CODE_C2_CASE = (
    'weight = 52\n'
    'Weight = 60\n'
    'print(weight, Weight)'
)
CODE_C2_CASE_ERR = (
    'weight = 52\n'
    'print(Weight)'
)
CODE_C2_KEYWORD = 'True = 5'
EPISODES.append(dict(
    bite='c2', title='Naming your variables',
    idea='Variable names use letters, numbers and underscores only; they cannot start with a number, contain spaces or hyphens, or be a keyword; and they are case-sensitive. Good names say what is inside.',
    check='MCQ: "Which of these is a valid variable name?"',
    covers='learn 2 (naming rules); explanation 2; mistakes 1-3 (space, number first, hyphen); glossary Keyword; exam long Q (rules for naming variables).',
    setting='The same small planet in a deep indigo sky; the dose_mg box from Episode 1 and a board of naming rules. Narrator only.',
    beats=[
        dict(part='Episode 2', who='host',
             say='In Episode 1, you made a labelled box called dose underscore m g. Now, what are you allowed to write on a label?',
             screen="An 'Episode 1' pill. The dose_mg box with 500 inside. A blank label slides out beside it with a blinking cursor."),
        dict(part='Episode 2', who='host',
             say='Python has a few rules for names. Break one, and the program stops before a single line runs.',
             screen="A 'Naming rules' board rises on the right with five empty rows. A red stop sign flashes over a code line."),
        dict(part='Episode 2', who='host',
             say='First, use only letters, numbers and underscores. The underscore joins words, as in dose underscore m g.',
             screen="Rule row 1 fills: 'letters, numbers, _'. Mint chips: dose_mg, patient2, weight_kg, each with a tick; the underscores glow."),
        dict(part='Episode 2', who='host',
             say='Next, a name cannot start with a number. Python stops with a syntax error.',
             screen="Code panel: '2nd_dose = 250' in red. The red output panel types the real message. Rule row 2 fills: 'no number first'.",
             code=CODE_C2_NUM, hl=1,
             out=['  File "program.py", line 1', '    2nd_dose = 250', '    ^', 'SyntaxError: invalid decimal literal']),
        dict(part='Episode 2', who='host',
             say='Put the number later instead, as in dose underscore two.',
             screen="A mint chip 'dose_2 = 250' slides over the red line with a tick.",
             code=CODE_C2_NUM, hl=1),
        dict(part='Episode 2', who='host',
             say='No spaces. To Python, patient weight looks like two separate words, so it cannot tell what you mean.',
             screen="Code panel: 'patient weight = 52'. The real message types below; the arrows point at weight. Rule row 3 fills: 'no spaces'.",
             code=CODE_C2_SPACE, hl=1,
             out=['  File "program.py", line 1', '    patient weight = 52', '            ^^^^^^', 'SyntaxError: invalid syntax']),
        dict(part='Episode 2', who='host',
             say='A hyphen fails too, because Python reads it as minus. Join the words with an underscore instead.',
             screen="Code panel: 'dose-mg = 500'. The real message types below; the - glows red with a 'minus' tag. A mint chip 'dose_mg = 500' with a tick.",
             code=CODE_C2_HYPHEN, hl=1,
             out=['  File "program.py", line 1', '    dose-mg = 500', '    ^^^^^^^', "SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?"]),
        dict(part='Episode 2', who='host',
             say='Names are case sensitive. weight in small letters and Weight with a capital W are two different boxes.',
             screen="Code panel with three lines; output '52 60'. Two boxes appear: weight holding 52 and Weight holding 60. Rule row 4 fills: 'case-sensitive'.",
             code=CODE_C2_CASE, hl=3, out=['52 60']),
        dict(part='Episode 2', who='host',
             say='So if you only made weight, and then ask for Weight, Python says that name is not defined.',
             screen="Code panel: weight = 52, print(Weight). The real NameError types below, ending: Did you mean: 'weight'? The capital W glows.",
             code=CODE_C2_CASE_ERR, hl=2,
             out=['Traceback (most recent call last):', '  File "program.py", line 2, in <module>', '    print(Weight)', '          ^^^^^^', "NameError: name 'Weight' is not defined. Did you mean: 'weight'?"]),
        dict(part='Episode 2', who='host',
             say='Last, do not use Python\'s own words, like True, if and for. These are keywords, and Python keeps them for itself.',
             screen="Chips True, if, for, each with a small lock. 'New word: keyword'. Code panel: 'True = 5' and its real message. Rule row 5 fills: 'no keywords'.",
             code=CODE_C2_KEYWORD, hl=1,
             out=['  File "program.py", line 1', '    True = 5', '    ^^^^', 'SyntaxError: cannot assign to True']),
        dict(part='Episode 2', who='host',
             say='Those are the rules. Now a good habit: choose names that say what is inside.',
             screen="The rules board slides aside with all five rows ticked. Two boxes come forward, both holding 52.5."),
        dict(part='Episode 2', who='host',
             say='Compare x with patient weight k g. Weeks later, you will still know what that box holds.',
             screen="One box is labelled x, with a grey question mark; the other is labelled patient_weight_kg, with a mint tick."),
        dict(part='Episode 2', who='host',
             say='Write names in small letters, and join the words with underscores.',
             screen="A style pill: 'small letters + underscores'. Mint examples: dose_mg, patient_weight_kg, in_stock."),
        dict(part='Episode 2', who='host',
             say='For the exam, list the rules. Letters, numbers and underscores only. No number first, no spaces, no keywords. And names are case sensitive.',
             screen="EXAM NOTE sticky with the five rules, each with its example: dose_2, patient_weight, dose_mg, weight vs Weight, not True."),
        dict(part='Episode 2', who='host',
             say='So far, our boxes held whole numbers. But a box can also hold text, a decimal, or True. Those are data types, and they are next.',
             screen="Four boxes on the shelf: 30, 52.5, \"Amoxicillin\" and True, each with a question-mark tag under it. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- c3
# One box per type; the shape of the value decides the type. The real NameError for true in small letters.
CODE_C3_INT = 'tablets = 30'
CODE_C3_FLOAT = 'weight_kg = 52.5'
CODE_C3_STR = 'drug = "Amoxicillin"'
CODE_C3_BOOL = 'in_stock = True'
CODE_C3_BOOL_ERR = 'in_stock = true'
CODE_C3_ALL = (
    'tablets = 30\n'
    'weight_kg = 52.5\n'
    'drug = "Amoxicillin"\n'
    'in_stock = True\n'
    'print(tablets, weight_kg, drug, in_stock)'
)
EPISODES.append(dict(
    bite='c3', title='The four basic data types',
    idea='Every value has a data type: int for whole numbers, float for numbers with a decimal point, str for text in quotes, and bool for True or False (capital letter, no quotes).',
    check='MCQ: "What is the data type of 52.5?"',
    covers='learn 3 (the four basic data types); explanation 3; mistake 4 (true in small letters); glossary Data type, Integer, Float, Boolean; exam short Q (four data types with an example of each).',
    setting='The same small planet; the four boxes from the end of Episode 2 on the Campus Pharmacy shelf, each with a question-mark tag. Narrator only.',
    beats=[
        dict(part='Episode 3', who='host',
             say='Episode 2 ended on a shelf of boxes, each with a question mark. Each one holds a different kind of value.',
             screen="An 'Episode 2' pill. Four boxes: 30, 52.5, \"Amoxicillin\" and True, each with a question-mark tag."),
        dict(part='Episode 3', who='host',
             say='The kind of value is called its data type. Python has four basic ones.',
             screen="'New word: data type'. A type board with four empty slots rises on the right."),
        dict(part='Episode 3', who='host',
             say='First, whole numbers, like tablets equals thirty. A whole number is an integer, and Python calls it int.',
             screen="Code panel: 'tablets = 30'. The 30 drops into a box labelled tablets. The box gets a pink tag 'int'. Slot 1 fills: int, whole numbers.",
             code=CODE_C3_INT, hl=1),
        dict(part='Episode 3', who='host',
             say='Integers have no decimal point. Tablets, strips and patients are counted with integers.',
             screen="Strips and tablet counts tick past: 10, 30, 120, each with an int tag."),
        dict(part='Episode 3', who='host',
             say='Next, numbers with a decimal point, like weight k g equals fifty two point five. Python calls these floats.',
             screen="Code panel: 'weight_kg = 52.5'; the decimal point glows. The 52.5 drops into its box with an orange tag 'float'. Slot 2 fills.",
             code=CODE_C3_FLOAT, hl=1),
        dict(part='Episode 3', who='host',
             say='Third, text, like drug equals Amoxicillin. Text inside quotes is a string, and Python calls it s t r.',
             screen="Code panel: 'drug = \"Amoxicillin\"'; both quotes glow. The text drops into its box with a cyan tag 'str'. Slot 3 fills.",
             code=CODE_C3_STR, hl=1),
        dict(part='Episode 3', who='host',
             say='The quotes show Python where the text starts and where it ends.',
             screen="Two amber brackets mark the opening and closing quotes around Amoxicillin."),
        dict(part='Episode 3', who='host',
             say='Last, a value that is only True or False, like in stock equals True. This is a boolean, and Python calls it bool.',
             screen="Code panel: 'in_stock = True'. True drops into its box with a mint tag 'bool'. A True / False switch flips. Slot 4 fills.",
             code=CODE_C3_BOOL, hl=1),
        dict(part='Episode 3', who='host',
             say='True has a capital T and no quotes. Write true in small letters, and Python says the name is not defined, just like Weight in Episode 2.',
             screen="Code panel: 'in_stock = true' in red. The real NameError types below, ending: Did you mean: 'True'? The small t glows.",
             code=CODE_C3_BOOL_ERR, hl=1,
             out=['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    in_stock = true', '               ^^^^', "NameError: name 'true' is not defined. Did you mean: 'True'?"]),
        dict(part='Episode 3', who='host',
             say='Now put all four in a single program, and print them. Notice that print shows the text without its quotes.',
             screen="Code panel with five lines; the amber bar runs down them. Output: '30 52.5 Amoxicillin True'; Amoxicillin glows.",
             code=CODE_C3_ALL, hl=5, out=['30 52.5 Amoxicillin True']),
        dict(part='Episode 3', who='host',
             say='For the exam, list the four basic data types, each with an example. Integer, like thirty tablets. Float, like a weight of fifty two point five. String, like a drug name in quotes. Boolean, True or False.',
             screen="EXAM NOTE sticky: int, float, str, bool, each with its pharmacy example."),
        dict(part='Episode 3', who='host',
             say='But how can you check a type for yourself? Python has a tool that tells you, and it is next.',
             screen="The four boxes with their tags; a magnifying glass hovers over a box with no tag. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- c4
# Ask Python with type(); "500" in quotes is the twist. Each answer is the real <class ...> line.
CODE_C4_INT = 'print(type(500))'
CODE_C4_FLOAT = 'print(type(52.5))'
CODE_C4_BOOL = 'print(type(True))'
CODE_C4_STR = 'print(type("500"))'
CODE_C4_VAR = (
    'weight_kg = 52.5\n'
    'print(type(weight_kg))'
)
EPISODES.append(dict(
    bite='c4', title='Checking the type with type()',
    idea='type() tells you the data type of a value or a variable; wrap it in print() to see the answer. "500" in quotes is a str, not a number.',
    check='MCQ: "What does print(type("500")) show?"',
    covers='learn 3 (data types); explanation 4 (type()); glossary type(); quiz 4.',
    setting='The same small planet; the untagged "500" box from the end of Episode 3, a code panel and its output panel. Narrator only.',
    beats=[
        dict(part='Episode 4', who='host',
             say='Episode 3 ended with a box that had no type tag. How can you find out what kind of value is inside?',
             screen="An 'Episode 3' pill. The four tagged boxes; the dose box holding \"500\" has a question-mark tag and a magnifying glass over it."),
        dict(part='Episode 4', who='host',
             say='Ask Python. It has a tool called type. Put a value inside its brackets, and type finds its data type.',
             screen="A chip 'type( )' with an empty slot between the brackets; a value chip slides into the slot."),
        dict(part='Episode 4', who='host',
             say='To see the answer, wrap it in print.',
             screen="Code panel types 'print(type(500))'; the outer print( ) glows, then the inner type( ).",
             code=CODE_C4_INT, hl=1),
        dict(part='Episode 4', who='host',
             say='Python answers class int. For now, read class as type: five hundred is an int.',
             screen="Run. Output: <class 'int'>. The word int glows pink and a pink 'int' tag drops under a 500 box.",
             code=CODE_C4_INT, hl=1, out=["<class 'int'>"]),
        dict(part='Episode 4', who='host',
             say='Ask about fifty two point five, and the answer is float.',
             screen="The code changes to 'print(type(52.5))'. Output: <class 'float'>; an orange float tag.",
             code=CODE_C4_FLOAT, hl=1, out=["<class 'float'>"]),
        dict(part='Episode 4', who='host',
             say='And True gives bool, short for boolean.',
             screen="The code changes to 'print(type(True))'. Output: <class 'bool'>; a mint bool tag.",
             code=CODE_C4_BOOL, hl=1, out=["<class 'bool'>"]),
        dict(part='Episode 4', who='host',
             say='Now look closely. Put quotes around five hundred, and ask again.',
             screen="The code changes to 'print(type(\"500\"))'; both quotes glow amber.",
             code=CODE_C4_STR, hl=1),
        dict(part='Episode 4', who='host',
             say='Python says str. In quotes, five hundred is text, not a number.',
             screen="Output: <class 'str'>; a cyan str tag. Side by side: a box holding 500 tagged int, and a box holding \"500\" tagged str.",
             code=CODE_C4_STR, hl=1, out=["<class 'str'>"]),
        dict(part='Episode 4', who='host',
             say='The quote marks change the type, even when the text looks like a number.',
             screen="The two boxes again; the quotes on \"500\" pulse, and a not-equal sign sits between the boxes."),
        dict(part='Episode 4', who='host',
             say='Type works on a box too. Ask about weight k g, and Python checks the value inside it. The box holds fifty two point five, so the answer is float.',
             screen="Code panel: weight_kg = 52.5, then print(type(weight_kg)). The amber bar steps down; the 52.5 lifts out of its box. Output: <class 'float'>.",
             code=CODE_C4_VAR, hl=2, out=["<class 'float'>"]),
        dict(part='Episode 4', who='host',
             say='For the exam, remember this. type, with a value in its brackets, gives that value\'s data type. Wrap it in print to show the answer.',
             screen="EXAM NOTE sticky: type(value) gives the data type; print(type(...)) shows it; the answers int, float, str and bool."),
        dict(part='Episode 4', who='host',
             say='So why does it matter if a dose is stored as text? Next, you will do sums with a dose stored as text, and the answer will surprise you.',
             screen="The int box with 500 and the str box with \"500\"; a multiply sign and a question mark hover between them. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- c5
# The same sum with a number and with text; the real outputs 1500 and 500500500. No error appears, which is the danger.
CODE_C5_NUM = (
    'dose = 500\n'
    'print(dose * 3)'
)
CODE_C5_TEXT = (
    'dose = "500"\n'
    'print(dose * 3)'
)
CODE_C5_CHECK = (
    'dose = "500"\n'
    'print(type(dose))'
)
EPISODES.append(dict(
    bite='c5', title='Why data types matter',
    idea='Python treats numbers and text differently: * multiplies a number but repeats text, so a dose stored as "500" gives 500500500 instead of 1500, with no error. Store doses as numbers and check with type().',
    check='MCQ: "dose = "500". What does print(dose * 3) show?"',
    covers='explanation 5 (why data types matter); mistake 5 (a number in quotes); the pharmacy warning.',
    setting='The same small planet; the two dose boxes from Episode 4, a code panel and its output panel. Narrator only.',
    beats=[
        dict(part='Episode 5', who='host',
             say='Episode 4 ended with a pair of dose boxes. One holds a number, and the other holds text that looks like a number.',
             screen="An 'Episode 4' pill. The dose box holding 500 with an int tag, and the dose box holding \"500\" with a str tag."),
        dict(part='Episode 5', who='host',
             say='Do the same sum with each, and watch what Python does.',
             screen="A multiply sign and a question mark hover between the two boxes."),
        dict(part='Episode 5', who='host',
             say='First, the number. Store five hundred in dose. Then print the dose times three.',
             screen="Code panel types 'dose = 500' and 'print(dose * 3)'; the * glows.",
             code=CODE_C5_NUM, hl=2),
        dict(part='Episode 5', who='host',
             say='Python multiplies, and shows fifteen hundred. That is the right total.',
             screen="Run. Output: 1500 in mint, with a tick. The int box shows 500 times 3 equals 1500.",
             code=CODE_C5_NUM, hl=2, out=['1500']),
        dict(part='Episode 5', who='host',
             say='Now the same lines, with quote marks around five hundred.',
             screen="The first line changes to 'dose = \"500\"'; the quotes glow amber.",
             code=CODE_C5_TEXT, hl=1),
        dict(part='Episode 5', who='host',
             say='Python shows five hundred five hundred five hundred.',
             screen="Run. Output: 500500500, typed slowly, the three 500s lit one after another.",
             code=CODE_C5_TEXT, hl=2, out=['500500500']),
        dict(part='Episode 5', who='host',
             say='With text, the star does not multiply. It repeats the text, and joins the copies together.',
             screen="The \"500\" chip copies itself three times and the copies snap together into 500500500."),
        dict(part='Episode 5', who='host',
             say='And there is no error. The program runs, and the wrong answer looks like a real number.',
             screen="The output 500500500 sits calmly in a normal output panel, with no red; a small 'no error' tag beside it."),
        dict(part='Episode 5', who='host',
             say='In a pharmacy, that is dangerous. A dose stored as text gives a nonsense total instead of the daily dose.',
             screen="A Campus Pharmacy label card: 'Daily dose: 500500500 mg' with a red warning sign, next to the right card 'Daily dose: 1500 mg' with a tick."),
        dict(part='Episode 5', who='host',
             say='So store doses and weights as numbers, without quotes. If you are not sure, check with type, as in Episode 4.',
             screen="Code panel: dose = \"500\", print(type(dose)). Output: <class 'str'>, lit cyan, with a 'not a number' tag.",
             code=CODE_C5_CHECK, hl=2, out=["<class 'str'>"]),
        dict(part='Episode 5', who='host',
             say='For the exam, remember this. The star multiplies numbers, but it repeats text. The data type decides what an operation does.',
             screen="EXAM NOTE sticky: 500 * 3 gives 1500; \"500\" * 3 gives 500500500; the data type decides what * does."),
        dict(part='Episode 5', who='host',
             say='Next, watch a whole patient record run, line by line, as each box fills.',
             screen="A patient_record.py panel with its lines still hidden and four empty labelled boxes; the amber bar waits on line 1. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- w1
# The lesson's own walkthrough program (en.json walkthrough.code), run line by line; boxes fill as each line runs.
CODE_W1 = (
    '# Patient record\n'
    'patient_name = "Ananya"\n'
    'weight_kg = 52.5\n'
    'dose_mg_per_kg = 10\n'
    'in_stock = True\n'
    'print(patient_name, "weighs", weight_kg, "kg")\n'
    'print("Dose:", weight_kg * dose_mg_per_kg, "mg")\n'
    'print("In stock:", in_stock)'
)
# The same print moved above the boxes: the real NameError.
CODE_W1_EARLY = (
    'print(patient_name, "weighs", weight_kg, "kg")\n'
    'patient_name = "Ananya"\n'
    'weight_kg = 52.5'
)
EPISODES.append(dict(
    bite='w1', title='Watch it run',
    idea='A whole program runs top to bottom: the comment is skipped, each = fills a box (str, float, int, bool), then the prints open the boxes, and the output comes out in the order of the code. A box must be filled before it is used.',
    check='Parsons: "Put the lines in the order the program runs them"',
    covers='walkthrough (patient_record.py, every step); boxes and types from Episodes 1 and 3; why the order matters (NameError if print comes first).',
    setting='The same small planet; the patient_record.py code panel, the amber bar, a shelf of four boxes and the output panel. Narrator only.',
    beats=[
        dict(part='Episode 6', who='host',
             say='Episode 1 showed a variable as a labelled box. Episode 3 gave every value a data type.',
             screen="An 'Episode 1' pill over a labelled box; an 'Episode 3' pill over the four type tags."),
        dict(part='Episode 6', who='host',
             say='Now, watch a whole program use them, line by line, as each box fills.',
             screen="The patient_record.py panel types in; an empty shelf of four boxes and an empty output panel."),
        dict(part='Episode 6', who='host',
             say='Press Run. The amber bar starts on line 1. It is a comment, so Python skips it.',
             screen="Run is pressed; the bar lands on the comment line, the hash glows, the bar glides on.",
             code=CODE_W1, hl=1),
        dict(part='Episode 6', who='host',
             say='The next line stores the text Ananya in a box called patient name. It has quote marks, so it is a string.',
             screen="Bar on line 2; the patient_name box fills with \"Ananya\" and gets a str tag.",
             code=CODE_W1, hl=2),
        dict(part='Episode 6', who='host',
             say='Then weight kg stores fifty two point five. It has a decimal point, so it is a float.',
             screen="Bar on line 3; the weight_kg box fills with 52.5 and gets a float tag.",
             code=CODE_W1, hl=3),
        dict(part='Episode 6', who='host',
             say='The dose box stores ten milligrams per kilogram, a whole number. Its type is int.',
             screen="Bar on line 4; the dose_mg_per_kg box fills with 10 and gets an int tag.",
             code=CODE_W1, hl=4),
        dict(part='Episode 6', who='host',
             say='And in stock stores True, with a capital T. That is a bool, short for boolean.',
             screen="Bar on line 5; the in_stock box fills with True and gets a bool tag.",
             code=CODE_W1, hl=5),
        dict(part='Episode 6', who='host',
             say='Every box is full now, and each has its own data type. Nothing has been printed yet.',
             screen="The four full boxes glow in their type colours; the output panel is still empty.",
             code=CODE_W1, hl=5),
        dict(part='Episode 6', who='host',
             say='Now print opens the boxes. Python looks inside patient name and weight kg, and shows their values.',
             screen="Bar on line 6; values fly out of the two boxes into the output: Ananya weighs 52.5 kg.",
             code=CODE_W1, hl=6, out=['Ananya weighs 52.5 kg']),
        dict(part='Episode 6', who='host',
             say='The next line multiplies the weight by the dose per kilogram. A float times an int gives a float, so the answer ends in point zero.',
             screen="Bar on line 7; 52.5 * 10 glows; output: Dose: 525.0 mg, with .0 lit.",
             code=CODE_W1, hl=7, out=['Dose: 525.0 mg']),
        dict(part='Episode 6', who='host',
             say='The last line shows the bool from the in stock box.',
             screen="Bar on line 8; output: In stock: True.",
             code=CODE_W1, hl=8, out=['In stock: True']),
        dict(part='Episode 6', who='host',
             say='Look at the output. It comes out in the same order as the code, from top to bottom.',
             screen="Arrows link each print line to its output line, top to bottom.",
             code=CODE_W1, hl=8),
        dict(part='Episode 6', who='host',
             say='That order matters. Move the print above the boxes, and Python stops with a name error, because the box is not filled yet.',
             screen="A small program with print first; the real NameError types below; the empty patient_name box glows red.",
             code=CODE_W1_EARLY, hl=1,
             out=['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    print(patient_name, "weighs", weight_kg, "kg")', '          ^^^^^^^^^^^^', "NameError: name 'patient_name' is not defined"]),
        dict(part='Episode 6', who='host',
             say='For the exam, remember this. Python runs the lines from top to bottom, and a value must be stored before it is used.',
             screen="EXAM NOTE sticky: runs top to bottom; store first, then use."),
        dict(part='Episode 6', who='host',
             say='Next, the two mistakes that stop Python most often, and how to fix them.',
             screen="Two red message cards, NameError and TypeError, face down. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- e1
# The two errors from en.json errors.examples, with Python's real tracebacks; then quick cards for the name slips from Episodes 2 and 3.
CODE_E1_NAME = 'dose_mg = 500\nprint(dose)'
CODE_E1_NAME_FIX = 'dose_mg = 500\nprint(dose_mg)'
CODE_E1_TYPE = 'print("Dose: " + 500)'
CODE_E1_TYPE_FIX = 'print("Dose:", 500)'
EPISODES.append(dict(
    bite='e1', title='When Python gets stuck',
    idea='The two most common errors with variables: NameError (asking for a name that was never created, such as dose instead of dose_mg; check the exact spelling) and TypeError ("Dose: " + 500: + cannot join a str and an int; the easiest fix is a comma). Quick recap of the name slips from Episodes 2 and 3.',
    check='MCQ: print("Dose: " + 500) gives a TypeError. Which line prints Dose: 500 without an error?',
    covers='errors (intro, NameError example, TypeError example and its definition callout); mistakes 1 to 4 as quick cards; the comma fix, another fix in the next lesson.',
    setting='The same small planet; the code panel, the red error box and the empty dose_mg box from Episode 6. Narrator only.',
    beats=[
        dict(part='Episode 7', who='host',
             say='Episode 6 ended with a name error, when print came before the boxes. Now, meet the two mistakes that stop Python most often.',
             screen="An 'Episode 6' pill over the red NameError strip; two red cards, NameError and TypeError, turn face up."),
        dict(part='Episode 7', who='host',
             say='The first is a name that does not exist. Store five hundred in dose underscore m g, then print dose.',
             screen="Code panel types: dose_mg = 500, print(dose). The dose_mg box fills with 500.",
             code=CODE_E1_NAME, hl=2),
        dict(part='Episode 7', who='host',
             say='Python stops with a name error. Name dose is not defined.',
             screen="The real traceback types in a red box; the last line is lit; the carets sit under dose.",
             code=CODE_E1_NAME, hl=2,
             out=['Traceback (most recent call last):', '  File "program.py", line 2, in <module>', '    print(dose)', '          ^^^^', "NameError: name 'dose' is not defined"]),
        dict(part='Episode 7', who='host',
             say='The box is called dose underscore m g. No box has the label dose, so Python is stuck.',
             screen="The dose_mg box beside an empty spot labelled dose with a question mark; a magnifier sweeps over the shelf."),
        dict(part='Episode 7', who='host',
             say='Python only knows the exact names you created. Check the spelling, and the capital letters too.',
             screen="dose and dose_mg side by side; the missing _mg glows amber. A chip: exact name, exact spelling."),
        dict(part='Episode 7', who='host',
             say='Use the exact name, and the program runs.',
             screen="print(dose) becomes print(dose_mg); output: 500, with a mint tick.",
             code=CODE_E1_NAME_FIX, hl=2, out=['500']),
        dict(part='Episode 7', who='host',
             say='The second mistake is joining text and a number with a plus sign.',
             screen="Code panel: print(\"Dose: \" + 500). The text chip and the number chip slide towards each other.",
             code=CODE_E1_TYPE, hl=1),
        dict(part='Episode 7', who='host',
             say='This time, the message says type error. It can only join text to text, not an int.',
             screen="The real traceback in a red box; the last line is lit.",
             code=CODE_E1_TYPE, hl=1,
             out=['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    print("Dose: " + 500)', '          ~~~~~~~~~^~~~~', 'TypeError: can only concatenate str (not "int") to str']),
        dict(part='Episode 7', who='host',
             say='A type error means a value has the wrong data type for that action. The plus sign joins strings, but not a string and a number.',
             screen="New word card: TypeError, the wrong data type for the action. str + str joins with a tick; str + int with a cross."),
        dict(part='Episode 7', who='host',
             say='The easiest fix is a comma. Print shows both values, with a space between them.',
             screen="The + turns into a comma; output: Dose: 500, with a mint tick; the space glows.",
             code=CODE_E1_TYPE_FIX, hl=1, out=['Dose: 500']),
        dict(part='Episode 7', who='host',
             say='You will learn another fix in the next lesson.',
             screen="A small 'Lesson 1.4' card with a lock that opens a little."),
        dict(part='Episode 7', who='host',
             say='Episode 2 showed more slips in names. A space, a digit at the start, or a hyphen gives a syntax error.',
             screen="Three red cards: patient weight = 52, 2nd_dose = 250, dose-mg = 500, each tagged SyntaxError."),
        dict(part='Episode 7', who='host',
             say='And true in small letters gives a name error, as in Episode 3.',
             screen="A fourth card: in_stock = true, tagged NameError, with the capital T fix."),
        dict(part='Episode 7', who='host',
             say='For the exam, remember this. A name error means Python does not know that name. A type error means a value has the wrong data type.',
             screen="EXAM NOTE sticky: NameError, the name was never created; TypeError, the wrong data type; fix + with a comma."),
        dict(part='Episode 7', who='host',
             say='Next, your turn. Print a pharmacy label from variables.',
             screen="A practice card: 'Your turn: print a label from variables', with two filled boxes, drug and strength_mg. Fade out.",
             hold=4, pause=2.0),
    ]))
