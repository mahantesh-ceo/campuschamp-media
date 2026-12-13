# CANONICAL SOURCE for the Line by Line chapter 1.2 scripts (Installing Python and IDEs).
# Edit here, never in 1-2/*.md or 1-2/episodes.json: build.py 1-2 regenerates both.
# Beat fields are the same as episodes_src.py (chapter 1.1). Episode map: ../1-2/beats.md.
# Narrator only, same planet, art kit and conventions as chapter 1.1.

# Full planned order; build.py accepts any approved prefix of it.
ORDER = ['c1', 'c2', 'c3', 'c4', 'c5', 'w1', 'e1', 'p1', 'p2', 'p3', 'r2']

PY_VERSION = 'Python 3.15.3'   # latest stable on python.org when Episode 1 was made (Dec 2026)


def check_lesson(lesson, run):
    """Each episode's stated check must be the check its bite carries in content/bp101t/1-2/en.json."""
    problems = []
    bites = {b['id']: b for b in lesson.get('bites', [])}
    for ep in EPISODES:
        q = (bites.get(ep['bite'], {}).get('check') or {}).get('q')
        if q and q not in ep['check']:
            problems.append(f"{ep['bite']}: episode check does not quote the bite's question {q!r}")
    return problems


EPISODES = []

# ---------------------------------------------------------------- c1
# Classic python.org installer with the PATH box (founder's choice, 2026-12-13); one line on the install manager.
EPISODES.append(dict(
    bite='c1', title='Installing Python',
    idea='Installing Python means putting the interpreter on your computer: download it from python.org, tick Add python.exe to PATH, install, and check with python --version.',
    check='MCQ: "While installing Python on Windows, which option prevents the error "\'python\' is not recognized"?"',
    covers='learn 1 (install and check); explanation 1; mistakes 1 (PATH) and the Mac command; glossary PATH, Installer; exam short Q on installing Python.',
    setting='The same small planet in a deep indigo sky; a laptop on the ground. Narrator only.',
    beats=[
        dict(part='Episode 1', who='host',
             say='Remember the interpreter from the last lesson? It reads your code and runs it, line by line.',
             screen="Indigo sky, small planet. A 'Lesson 1.1 · Episode 4' pill. A short code panel; the amber bar steps down its lines and output appears. INTERPRETER card."),
        dict(part='Episode 1', who='host',
             say='But a brand new laptop has no interpreter. Type a line of Python, and nothing understands it.',
             screen="A fresh laptop lands on the planet. A print line flies in and bounces off the screen; a grey 'no interpreter' slot inside the laptop stays empty."),
        dict(part='Episode 1', who='host',
             say='Installing Python means putting the interpreter on your computer. It is free, and it takes a few minutes.',
             screen="The interpreter box (amber bar on it) drops into the laptop's empty slot and clicks in. Pills: Free · A few minutes."),
        dict(part='Episode 1', who='host',
             say='Open your browser and go to python dot org. Under Downloads, choose the Windows installer.',
             screen="A browser window: python.org, the Downloads menu, a highlighted 'Windows installer (64-bit)' button; a file drops into the downloads tray."),
        dict(part='Episode 1', who='host',
             say='Open the file you downloaded. Before you click anything, look at the bottom of the first screen.',
             screen="The installer window opens: 'Install Python', Install Now, Customize installation; the camera eases down to the two checkboxes at the bottom."),
        dict(part='Episode 1', who='host',
             say='There is a small box that says, Add python dot exe to PATH. Put a tick in that box.',
             screen="The 'Add python.exe to PATH' box glows amber, then gets a tick."),
        dict(part='Episode 1', who='host',
             say='PATH is the list of places Windows looks in when you type a command. Ticking the box puts Python on that list.',
             screen="A PATH card: a list of folders. A Python folder slides into the list and gets a mint tick. 'New word: PATH'."),
        dict(part='Episode 1', who='host',
             say='Skip it, and Windows will say that python is not recognized. That little box saves a lot of trouble.',
             screen="Red terminal line: 'python' is not recognized as an internal or external command, operable program or batch file. Then back to the ticked box with a mint glow."),
        dict(part='Episode 1', who='host',
             say='Now click Install Now, and wait for the bar to fill.',
             screen='Install Now is pressed; a progress bar fills; Setup was successful with a mint tick.'),
        dict(part='Episode 1', who='host',
             say='Let us check that it worked. Open Command Prompt, type python, space, dash dash version, and press Enter.',
             screen="A Command Prompt window. 'python --version' types itself, key by key; Enter pulses."),
        dict(part='Episode 1', who='host',
             say='Python answers with its version number. If you see it, Python is ready.',
             screen=f"The reply '{PY_VERSION}' appears under the command; the version is boxed in mint; a big tick."),
        dict(part='Episode 1', who='host',
             say='On a Mac, use the macOS installer from the same page. Then, in Terminal, type python three, dash dash version.',
             screen="A Mac Terminal window: 'python3 --version' and the reply. A small 'On a Mac' pill."),
        dict(part='Episode 1', who='host',
             say='python dot org may also offer a newer tool, the Python install manager. It sets up the python command for you, so there is no box to tick.',
             screen="A small side card: 'Python install manager' with 'python', 'py' command chips; no checkbox, a mint tick."),
        dict(part='Episode 1', who='host',
             say='For the exam, remember two things. Tick Add python dot exe to PATH, and check with python dash dash version.',
             screen="EXAM NOTE sticky: '1. Tick Add python.exe to PATH  2. Check: python --version'."),
        dict(part='Episode 1', who='host',
             say='The interpreter is in place. But where do you actually write your code? In Notepad, or somewhere smarter? That is next.',
             screen="The laptop with the interpreter glowing inside. Two cards rise: Notepad (plain) and IDE (colourful), with an amber question mark between them. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- c2
CODE_C2 = (
    'print("Drug: Paracetamol")\n'
    'print("Strength:", 500, "mg")\n'
    'print("Daily dose:", 500 * 3, "mg")'
)
EPISODES.append(dict(
    bite='c2', title='Text editor vs IDE',
    idea='A text editor like Notepad only stores plain text; an IDE (Integrated Development Environment) lets you write, run and fix code in one place, like pharmacy software beside plain paper.',
    check='MCQ: "What does IDE stand for?"',
    covers='learn 2 (what an IDE is); explanation 2; animation ide; glossary Text editor, IDE; exam short Q "Define IDE".',
    setting='The same small planet in a deep indigo sky; the laptop from Episode 1. Narrator only.',
    beats=[
        dict(part='Episode 2', who='host',
             say='In Episode 1, you put the interpreter on your computer. Now, where do you write your code?',
             screen="The laptop from Episode 1 with the interpreter glowing inside. An amber 'Where do you write your code?' pill."),
        dict(part='Episode 2', who='host',
             say='You could use a text editor, like Notepad. Here are three lines from the last lesson.',
             screen="A Notepad window pops up: plain white, black text. The three label lines type themselves in."),
        dict(part='Episode 2', who='host',
             say='Notepad stores your code as plain text. Every word looks the same, in one plain colour.',
             screen="The words print, the drug name and the numbers flash briefly, all the same black. Tag: 'plain text'."),
        dict(part='Episode 2', who='host',
             say='But Notepad cannot run it. You save the file, open Command Prompt, and run it from there.',
             screen="No Run button in Notepad (a grey ghost button is crossed out). Save as program.py; a Command Prompt window: python program.py, then the three output lines.",
             code=CODE_C2, out=['Drug: Paracetamol', 'Strength: 500 mg', 'Daily dose: 1500 mg']),
        dict(part='Episode 2', who='host',
             say='And if you make a mistake, Notepad says nothing. It just waits.',
             screen="In Notepad, the closing bracket of line 1 disappears. Nothing happens; a tiny clock ticks."),
        dict(part='Episode 2', who='host',
             say='Now meet an IDE. It stands for Integrated Development Environment.',
             screen="An IDE window slides in beside Notepad. 'New word: IDE', then the three words letter by letter."),
        dict(part='Episode 2', who='host',
             say='Integrated means everything in one place. Development means building programs. Environment is the place where you work.',
             screen="Each word gets a pill: Integrated = everything in one place, Development = building programs, Environment = where you work."),
        dict(part='Episode 2', who='host',
             say='Here are the same three lines, now in an IDE window. Press Run, and the output appears right below.',
             screen="The IDE code panel with the three lines; the Run button is pressed; the output panel below fills line by line.",
             code=CODE_C2, out=['Drug: Paracetamol', 'Strength: 500 mg', 'Daily dose: 1500 mg']),
        dict(part='Episode 2', who='host',
             say='Python words light up in colours, so the code is easy to read.',
             screen="print glows cyan, the text in quotes orange, the numbers pink."),
        dict(part='Episode 2', who='host',
             say='Leave out a bracket, and a red wavy line appears, before you even run it.',
             screen="The closing bracket of line 1 disappears; a red wavy line appears under the line and a hint: '\"(\" was not closed'."),
        dict(part='Episode 2', who='host',
             say='Think of a prescription. You can write one on plain paper. Or you can use pharmacy software.',
             screen="Split: a plain paper slip on the left; a Campus Pharmacy billing screen on the right."),
        dict(part='Episode 2', who='host',
             say='The software checks the spelling, warns you about problems, and prints the label for you.',
             screen="On the software side: a spell-check tick, an amber warning triangle, a label sliding out."),
        dict(part='Episode 2', who='host',
             say='A text editor is the paper. An IDE is the software.',
             screen="Notepad slides under the paper; the IDE slides under the software. Equals signs pop in."),
        dict(part='Episode 2', who='host',
             say='For the exam, remember this. IDE stands for Integrated Development Environment: one place to write, run and fix your code.',
             screen="EXAM NOTE sticky: 'IDE = Integrated Development Environment' and 'Write, run and fix code in one place'."),
        dict(part='Episode 2', who='host',
             say='But which IDE should you use? There are three popular ones. That is next.',
             screen="Three blank cards with question marks rise beside the IDE window. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- c3
CODE_C3 = (
    'print("Drug: Paracetamol")\n'
    'print("Daily dose:", 500 * 3, "mg")'
)
EPISODES.append(dict(
    bite='c3', title='Three popular IDEs',
    idea='Three popular Python IDEs: Jupyter Notebook runs code in cells with each output or graph right below (Anaconda, Google Colab); PyCharm by JetBrains suits larger projects; VS Code by Microsoft is a free, lightweight editor that becomes a Python IDE with the Python extension.',
    check='MCQ: "Which tool runs code in small cells and shows the output or graph right below each cell?"',
    covers='learn 2 (popular IDEs); explanation 3 (Jupyter, PyCharm, VS Code table); exam short Q "Name any two Python IDEs".',
    setting='The same small planet in a deep indigo sky; the IDE window from Episode 2 and its three question-mark cards. Narrator only.',
    beats=[
        dict(part='Episode 3', who='host',
             say='In Episode 2, you met the IDE. It is the place where you write, run and fix your code. Today, meet three popular ones.',
             screen="The IDE window from Episode 2 with the three question-mark cards beside it. The cards flip face down, ready."),
        dict(part='Episode 3', who='host',
             say='The first is Jupyter Notebook. It is great for data, graphs and step-by-step experiments.',
             screen="Card 1 flips: 'Jupyter Notebook', an orange notebook icon. Tags: data, graphs, experiments."),
        dict(part='Episode 3', who='host',
             say='In Jupyter, you write your code in small boxes called cells. You run one cell at a time.',
             screen="A notebook page fills the screen: two empty cells with In [ ] labels. New word: cell."),
        dict(part='Episode 3', who='host',
             say='Run a cell, and its output appears right below it. Then run the next cell.',
             screen="Cell 1 runs, its output line appears right under it; then cell 2 runs, its output appears right under it.",
             code=CODE_C3, out=['Drug: Paracetamol', 'Daily dose: 1500 mg']),
        dict(part='Episode 3', who='host',
             say='A cell can even show a graph, right under the code. That is why Jupyter is loved for data work.',
             screen="A third cell runs; a small bar graph grows right under it."),
        dict(part='Episode 3', who='host',
             say='At Campus Pharmacy, Raj could keep a week of sales in a notebook, and see the graph right below.',
             screen="The bars get day labels Mon to Sun and a title 'Strips sold'. Raj's name tag beside the notebook."),
        dict(part='Episode 3', who='host',
             say='Jupyter comes with Anaconda. You can also use it free and online, in Google Colab.',
             screen="Two chips under the Jupyter card: 'Anaconda' and 'Google Colab: free, online, in your browser'."),
        dict(part='Episode 3', who='host',
             say='The second is PyCharm, a full-featured Python IDE made by JetBrains.',
             screen="Card 2 flips: 'PyCharm', a green icon, 'by JetBrains'."),
        dict(part='Episode 3', who='host',
             say='PyCharm suits larger projects, with many files. Its Community edition is free.',
             screen="A project tree opens: a folder with many files. A chip: 'Community edition: free'."),
        dict(part='Episode 3', who='host',
             say='The third is VS Code, a free and lightweight editor made by Microsoft.',
             screen="Card 3 flips: 'VS Code', a blue icon, 'by Microsoft', a feather for lightweight."),
        dict(part='Episode 3', who='host',
             say='Add the Python extension, and VS Code becomes a powerful Python IDE.',
             screen="A puzzle-piece 'Python extension' snaps into the VS Code card; the card glows: 'Python IDE'."),
        dict(part='Episode 3', who='host',
             say='So, Jupyter for data and graphs. PyCharm for larger projects. VS Code for all-round coding.',
             screen="The three cards in a row, each with its one-line 'best for' label lighting up in turn."),
        dict(part='Episode 3', who='host',
             say='For this course, Jupyter Notebook, or Google Colab, is the most useful. Pharmacy work is mostly about data and graphs.',
             screen="The Jupyter card rises and gets an amber ring: 'Our pick for this course'. The other two dim."),
        dict(part='Episode 3', who='host',
             say='For the exam, remember this. Jupyter runs code in cells, and shows the output or graph right below each cell.',
             screen="EXAM NOTE sticky: 'Jupyter: code in cells, output or graph below each cell' and 'PyCharm: JetBrains. VS Code: Microsoft'."),
        dict(part='Episode 3', who='host',
             say='But why use an IDE at all, and not Notepad? Next, the advantages of an IDE.',
             screen="Notepad and the IDE window side by side; small stars pop over the IDE. Fade out.",
             hold=4, pause=2.0),
    ]))

# ---------------------------------------------------------------- c4
EPISODES.append(dict(
    bite='c4', title='Advantages of IDEs',
    idea='An IDE helps you write faster, make fewer mistakes and find bugs sooner: syntax highlighting, auto-completion, error hints, one-click run, a debugger, project files and easy installs. It still needs Python installed.',
    check='MCQ: "Which of these is NOT an advantage of an IDE over a text editor?"',
    covers='learn 2 (why use an IDE); explanation 4 (advantages table); exam short Q "List the advantages of an IDE over a text editor".',
    setting='The same small planet in a deep indigo sky; the IDE window from Episode 2 with the three label lines. Narrator only.',
    beats=[
        dict(part='Episode 4', who='host',
             say='In Episode 2, you saw an IDE run code and catch a missing bracket. Today, let us list everything an IDE does for you.',
             screen="The IDE window from Episode 2 with its red wavy line, then an empty checklist card slides in beside it."),
        dict(part='Episode 4', who='host',
             say='Here is our program, the label lines you already know. Watch each feature light up in turn.',
             screen="The IDE code panel with the three label lines, all plain and grey. Five empty slots on the checklist."),
        dict(part='Episode 4', who='host',
             say='First, syntax highlighting. Python words appear in colours, so your code is easy to read.',
             screen="Colours wash over the code: print cyan, text in quotes orange, numbers pink. Checklist slot 1: Syntax highlighting."),
        dict(part='Episode 4', who='host',
             say='Second, auto-completion. Type the first letters of print, and the IDE suggests the whole word. Press Enter to accept it.',
             screen="A new line: 'pri' typed, a small suggestion box drops down with 'print' highlighted; Enter fills it in. Slot 2: Auto-completion."),
        dict(part='Episode 4', who='host',
             say='Third, error hints while you type. Leave out a quote mark, and a red wavy line appears right away.',
             screen="A closing quote mark vanishes from line 1; a red wavy line and a hint appear at once. Slot 3: Error hints."),
        dict(part='Episode 4', who='host',
             say='Fourth, run with one click. Press Run, and the output appears right below.',
             screen="The quote mark comes back; Run is pressed; the output panel fills line by line. Slot 4: One-click run.",
             code=CODE_C2, out=['Drug: Paracetamol', 'Strength: 500 mg', 'Daily dose: 1500 mg']),
        dict(part='Episode 4', who='host',
             say='Fifth, the debugger. It runs your program line by line, so you can find bugs.',
             screen="A small bug icon on the toolbar glows. Slot 5: Debugger."),
        dict(part='Episode 4', who='host',
             say='Remember the amber bar from the last lesson? It marks the line Python is running right now.',
             screen="The amber reading bar from lesson 1.1 appears on line 1."),
        dict(part='Episode 4', who='host',
             say='With a debugger, you move that bar yourself, one step at a time, and stop wherever you like.',
             screen="A Step button is pressed; the bar steps to line 2, then line 3; each step prints its output line. A red stop dot sits beside line 3."),
        dict(part='Episode 4', who='host',
             say='There is more. An IDE keeps your project files together, and installs libraries and extensions easily.',
             screen="A small file tree slides out on the left; a puzzle-piece extension drops in. Two more checklist rows."),
        dict(part='Episode 4', who='host',
             say='In short, an IDE helps you write faster, make fewer mistakes, and find bugs sooner.',
             screen="Three pills: Write faster, Fewer mistakes, Find bugs sooner."),
        dict(part='Episode 4', who='host',
             say='But there is one thing an IDE cannot do. It cannot run code without Python installed. It uses the interpreter you installed in Episode 1.',
             screen="The interpreter box from Episode 1 is pulled out of the laptop; the IDE's Run button goes grey with a red cross. The box goes back; Run turns green again."),
        dict(part='Episode 4', who='host',
             say='For the exam, this table is a favourite. A text editor has none of these features. The IDE has them all.',
             screen="EXAM table: Feature, Text editor, IDE. Seven rows; red crosses down the text editor column, green ticks down the IDE column."),
        dict(part='Episode 4', who='host',
             say='If a question asks which is NOT an advantage, look for the thing an IDE cannot do, like running code without Python.',
             screen="An amber sticky: 'NOT an advantage: running code without Python installed'."),
        dict(part='Episode 4', who='host',
             say='But what if you have no laptop at all, only a phone? That is next.',
             screen="The laptop fades; a phone rises on the planet with a question mark on its screen. Fade out.",
             hold=4, pause=2.0),
    ]))
