# CANONICAL SOURCE for the Line by Line chapter 1.7 script (Libraries and pip).
# Edit here, never in 1-7/*.md or 1-7/episodes.json: build.py 1-7 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Film map: ../1-7/beats.md.
# Narrator only, same planet, art kit and conventions as chapters 1.1 to 1.6.
# Video budget (founder, 2026-12-15): one concept film for the lesson, on bite c5.

ORDER = ['c5']
SINGLE_QUANTITIES = {('thirty', 'five'), ('three', 'five')}  # 35 and 3.5 said in words


def check_lesson(lesson, run):
    """The film's stated check must be the check its bite carries in content/bp101t/1-7/en.json,
    and the film must never show practice p1's or p4's numbers."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
        for b in ep['beats']:
            for spoiler in ('23', '45', '144', '4.1'):
                if spoiler in b.get('code', '') or spoiler in ''.join(b.get('out', [])):
                    problems.append(f"{ep['bite']}: code uses {spoiler}, which the student must work out")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c5
CODE_DIV = 'print(35 / 10)'
CODE_IMP = 'import math'
CODE_CEIL = 'import math\nprint(math.ceil(35 / 10))'
CODE_NP = 'import numpy'
NP_ERR = ['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    import numpy', "ModuleNotFoundError: No module named 'numpy'"]
# The machine that checks this file has no NumPy, so the working program has no 'out' here.
# Checked by hand on Python 3.14 with NumPy 2.5.5: it prints 375.0.
CODE_NPOK = 'import numpy as np\nprint(np.mean([250, 500, 375]))'

EPISODES.append(dict(
    bite='c5', title='import and pip',
    idea='The standard library is already on the shelf: just import it. Other libraries live on PyPI: pip brings one to your computer once, in the terminal, and then you import it in every program.',
    check='MCQ: "Where do you type pip install numpy?"',
    covers='explanation: module and library (c1), standard library (c2), alias (c3), third-party libraries (c4), pip (c5); error e1 ModuleNotFoundError; glossary Module, Standard library, Third-party library, PyPI, pip, import, Alias; exam note.',
    setting='The same small planet; Raj\'s counter at Campus Pharmacy; toolboxes on a shelf stand for libraries; a code panel, its output panel and a terminal window. Narrator only.',
    beats=[
        dict(part='The problem', who='host',
             say='Raj has to pack thirty-five tablets. Each strip holds ten. How many strips does he need?',
             screen="Indigo sky, small planet. Three full strips and one half-empty strip. The Raj, Campus Pharmacy pill."),
        dict(part='The problem', who='host',
             say='Python says three point five. But nobody can pack half a strip. Raj needs a tool that rounds up.',
             screen="Code: print(35 / 10), output 3.5; a strip cut in half with a cross.",
             code=CODE_DIV, hl=1, out=['3.5']),
        dict(part='Library', who='host',
             say='He could write that tool himself. But somebody has already written it, and tested it, and shared it.',
             screen="A blank page crossed out; a finished tool with a tested tick."),
        dict(part='Library', who='host',
             say='A file of ready-made code is called a module. A collection of modules for one kind of job is called a library.',
             screen="New word: LIBRARY. A toolbox opens; tools sit inside."),
        dict(part='Import', who='host',
             say='The math module has the tool Raj wants. To use it, write import math at the top of the program.',
             screen="Code: import math. The math toolbox slides off the shelf and opens beside the code.",
             code=CODE_CEIL, hl=1),
        dict(part='Import', who='host',
             say='Then write math, a dot, and the name of the tool. This one is called ceil, short for ceiling. It rounds up.',
             screen="Code: print(math.ceil(35 / 10)); math, dot, ceil light up in turn; a number line rises to the ceiling.",
             code=CODE_CEIL, hl=2),
        dict(part='Import', who='host',
             say='Run it. Raj needs four strips.',
             screen="Output 4; the fourth strip slides in with a tick.",
             code=CODE_CEIL, hl=2, out=['4']),
        dict(part='Standard library', who='host',
             say='Raj did not install anything. The math module came with Python, and so did many others. Together, they are called the standard library.',
             screen="New word: STANDARD LIBRARY. A shelf labelled 'comes with Python': math, statistics, random, datetime."),
        dict(part='Not on the shelf', who='host',
             say='But some libraries are not on this shelf. For fast work on long lists of numbers, scientists use NumPy. So Raj tries to import it.',
             screen="Code: import numpy; an empty place on the shelf labelled numpy.",
             code=CODE_NP, hl=1),
        dict(part='Not on the shelf', who='host',
             say='Python cannot run it. The message says, no module named NumPy. Make a guess. What went wrong?',
             screen="Output in red: ModuleNotFoundError: No module named 'numpy'. A held pause.",
             code=CODE_NP, hl=1, out=NP_ERR),
        dict(part='Not on the shelf', who='host',
             say='The spelling is right. The library is just not on this computer yet.',
             screen="numpy spelling gets a tick; the empty shelf place blinks."),
        dict(part='Order it', who='host',
             say='Think of a medicine that is not in stock. First you order it. Then you can use it.',
             screen="A pharmacy shelf with a gap, an order form, a box arriving."),
        dict(part='Order it', who='host',
             say='Python has a big store on the internet for this. It is called the Python Package Index, and its libraries are free.',
             screen="A store building labelled PyPI, Python Package Index; boxes numpy, pandas, matplotlib in the window."),
        dict(part='Order it', who='host',
             say='And the tool that brings a library from the store to your computer is called pip.',
             screen="New word: PIP. A delivery van drives from the store towards a computer."),
        dict(part='pip install', who='host',
             say='You do not write pip in your program. You open the terminal, and type pip install numpy.',
             screen="A terminal window opens, clearly different from the code panel: pip install numpy."),
        dict(part='pip install', who='host',
             say='Pip downloads the library, and puts it on your shelf. You do this only once.',
             screen="Terminal: Successfully installed numpy. The van delivers the numpy toolbox into the empty place."),
        dict(part='pip install', who='host',
             say='Now go back to the program. The same import works. Most people also give it a short name, np. That short name is called an alias.',
             screen="Code: import numpy as np, print(np.mean([250, 500, 375])); output 375.0 with a tick; 'as np' lights up.",
             code=CODE_NPOK, hl=1),
        dict(part='Two different jobs', who='host',
             say='So keep these two apart. Pip install puts a library on your computer. You do it once. Import brings the library into your program. You do it in every program.',
             screen="Two cards: pip install, terminal, once; import, program, every time."),
        dict(part='Two different jobs', who='host',
             say='In Champ Lab, NumPy is already installed for you. So there, you only write the import.',
             screen="A Champ Lab window with numpy, pandas and matplotlib ticked."),
        dict(part='Exam note', who='host',
             say='For the exam, remember this. The standard library comes with Python. Other libraries come from the Python Package Index, and pip installs them. Pip is for the terminal, and import is for the program.',
             screen="EXAM NOTE sticky: standard library, comes with Python; third-party, pip install; terminal against program."),
        dict(part='Your turn', who='host',
             say='Your turn. A friend wants to use pandas on a new computer. What must she do first, and where must she type it?',
             screen="A new computer, an empty place labelled pandas, two empty boxes: What? Where? No answer shown. Fade out.",
             hold=4, pause=2.0),
    ]))
