# Chapter 1.2: Installing Python and IDEs (episode map, draft 1)

Ten episodes, one per bite (Exam Corner r1 has no video), in the same order as 1.1:
**c1 c2 c3 c4 c5 w1 e1 p1 p2 p3 r2** = eleven bites with a film. Narrator only, same small
planet, same art kit, amber bar and output panel as 1.1. Each episode opens by linking to an
earlier one by name ("In Lesson 1.1, Episode 4..."). Target 1:30–2:30 each, about 20 minutes in all.

| # | Bite | Episode | Picture | Links back to | Check after it |
|---|------|---------|---------|---------------|----------------|
| 1 | c1 | Installing Python | The interpreter box from 1.1 Ep 4 moves into a laptop. python.org, Downloads, the installer screen, the PATH box lit amber, Install Now, then Command Prompt: `python --version` prints a version. Mac: `python3 --version`. | 1.1 Ep 4 (interpreter) | MCQ: which option prevents "'python' is not recognized" (quiz 3) |
| 2 | c2 | Text editor vs IDE | The same `print` line in Notepad (plain, grey, cannot run) beside an IDE: colours, Run button, output panel, error hint. | 1.1 Ep 5 (first program) | MCQ: what IDE stands for (quiz 1) |
| 3 | c3 | Three popular IDEs | Three cards: Jupyter (cells, output and a graph under each cell; Anaconda, Colab), PyCharm (larger projects), VS Code (free, Microsoft, Python extension). | Ep 2 | MCQ: which tool runs code in cells (quiz 2) |
| 4 | c4 | Advantages of IDEs | One program; five features light up in turn: highlighting, auto-completion, error hints, one-click run, debugger stepping with the amber bar. Exam-favourite table at the end. | 1.1 Ep 4 (amber bar), Ep 2 | MCQ: which is NOT an advantage (quiz 4) |
| 5 | c5 | No laptop? | A phone: Champ Lab runs the same line in the browser; Colab as a free notebook. "Install on a laptop when you can: practicals may use one." | Ep 3 (Colab) | NEW MCQ: only a phone, where do you run this course's code? |
| 6 | w1 | Watch the setup check run | `setup_check.py`, four lines, amber bar line by line, output panel fills; the same code in Jupyter, PyCharm, VS Code and Champ Lab: "only the buttons look different". | Ep 4 | Parsons (as generated) |
| 7 | e1 | When Python gets stuck | `python --version` typed at `>>>` gives NameError (the name error from 1.1 Ep 6), fix: `exit()` then the terminal. `import numpyy` gives ModuleNotFoundError: misspelt or not installed (pip in Lesson 1.7). The PATH message and the Notepad `.py.txt` trap as two quick cards. | 1.1 Ep 6, Ep 1 | NEW MCQ: you typed `python --version` at `>>>` and got NameError; what now? |
| 8 | p1 | Task: your first IDE message | Set the task (print `My IDE is ready!`), the expected output; no solution. | Ep 2 | write (as generated) |
| 9 | p2 | Task: setup check report | Set the task; Python must calculate 250 + 250; no solution. | Ep 6 | write (as generated) |
| 10 | p3 | Task: fix the old tutorial code | `print "Python is ready"` and its SyntaxError; find the fix; no solution. | 1.1 Ep 9 | fixbug (as generated) |
| 11 | r2 | Summary | Opens with the p3 fix (brackets), then recaps Episodes 1–10; "Next lesson: variables and data types." | all | NEW MCQ from quiz 5 (VS Code) or a recap question |

## Work before Episode 1
- Re-match checks: the generator assigned quiz items in order, so c1 got "What does IDE stand
  for?". Use the column above; write the three NEW checks (c5, e1, r2).
- Series tools: build.py and the engine are fixed to 1-1. Make the chapter an argument
  (`build.py 1-2`, `engine/episodes/1-2/`, `video/series/1-2/`, `media/bp101t/1-2/en/`), keeping 1-1 output byte-identical.
- Episode scripts go in a new `tools/episodes_src_1_2.py`.

## Open question for the founder
- Windows install route (affects Episode 1 and the c1 text): python.org now leads Windows users to
  the Python install manager, which has no "Add to PATH" box; the classic installer (with the box)
  is still offered until Python 3.16.
