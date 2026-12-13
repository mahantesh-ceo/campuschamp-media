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
