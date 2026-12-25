"""Lesson 5.3 (English). Run to write content/bp101t/5-3/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of matplotlib 3.5.2 in Champ Lab (Pyodide 0.25.1). Champ Lab shows one figure per
# run; plt.subplots() puts several charts in that one figure. Tasks read the labels back from the
# chart (plt.gca().get_title() ...) so the checker can see them in the output.
# The chart images in media/bp101t/5-3/charts/ were drawn by these same programs in Champ Lab.
CHARTS = "media/bp101t/5-3/charts"


def img(name, alt):
    return "![" + alt + "](" + CHARTS + "/" + name + ".png)"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


IMPORT = "import matplotlib.pyplot as plt\n"
DATA = '''
# Patient P-017: blood glucose (mg/dL) for 14 days on metformin
days = list(range(1, 15))
fasting = [182, 176, 179, 171, 168, 165, 160, 152, 146, 141, 138, 133, 129, 127]
'''
POST = "post_meal = [248, 240, 244, 236, 231, 226, 220, 205, 196, 190, 184, 178, 172, 169]\n"
LABELS = 'plt.xlabel("Day")\nplt.ylabel("Glucose (mg/dL)")\n'

S1 = (IMPORT + DATA + "\nplt.plot(days, fasting, marker=\"o\")\nplt.title(\"Fasting blood glucose, patient P-017\", fontsize=14)\n"
      + LABELS + "plt.show()\n\nprint(\"Week 1 mean:\", round(sum(fasting[:7]) / 7, 1))\n"
      "print(\"Week 2 mean:\", round(sum(fasting[7:]) / 7, 1))\n")
S2 = (IMPORT + DATA + POST + "\nplt.plot(days, fasting, marker=\"o\", label=\"Fasting\")\n"
      "plt.plot(days, post_meal, marker=\"s\", label=\"2 h after a meal\")\n" + LABELS
      + "plt.legend(loc=\"upper right\")\nplt.show()\n\nhigh = 0\nfor g in post_meal:\n    if g > 180:\n        high = high + 1\n"
      "print(\"Post-meal days above 180:\", high)\n")
S3 = (IMPORT + DATA + "\nplt.plot(days, fasting, marker=\"o\")\n" + LABELS
      + "plt.ylim(0, 200)\nplt.xticks(days)\nplt.grid(True, alpha=0.3)\nplt.show()\n\n"
      "fall = fasting[0] - fasting[-1]\nprint(\"Fall:\", fall, \"mg/dL\")\nprint(\"Fall:\", round(fall / fasting[0] * 100, 1), \"percent\")\n")
S4 = (IMPORT + DATA + "\nplt.plot(days, fasting, marker=\"o\")\n"
      "plt.axhspan(80, 130, color=\"green\", alpha=0.15)\n"
      "plt.text(1, 85, \"Fasting target: 80-130\")\n"
      "plt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 175),\n             arrowprops={\"arrowstyle\": \"->\"})\n"
      + LABELS + "plt.ylim(70, 190)\nplt.show()\n\nin_target = 0\nfor g in fasting:\n    if 80 <= g <= 130:\n        in_target = in_target + 1\n"
      "print(\"Days in the fasting target:\", in_target)\n")
S5 = (IMPORT + DATA + '''
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(days, fasting, marker="o")
ax1.set_title("Day by day")
ax1.set_xlabel("Day")
ax1.set_ylabel("Glucose (mg/dL)")

ax2.boxplot([fasting[:7], fasting[7:]], tick_labels=["Week 1", "Week 2"])
ax2.set_title("Week by week")
ax2.set_ylabel("Glucose (mg/dL)")

plt.tight_layout()
plt.show()

print("Charts:", len(fig.axes))
print(ax1.get_title(), "|", ax2.get_title())
''')

C_TITLE, O_TITLE = py(S1), out("Week 1 mean: 171.6\nWeek 2 mean: 138.0")
C_LEGEND, O_LEGEND = py(S2), out("Post-meal days above 180: 11")
C_RANGE, O_RANGE = py(S3), out("Fall: 55 mg/dL\nFall: 30.2 percent")
C_NOTE, O_NOTE = py(S4), out("Days in the fasting target: 2")
C_SUB, O_SUB = py(S5), out("Charts: 2\nDay by day | Week by week")

I_TITLE = img("s1", "Line plot of fasting glucose falling from 182 to 127 over 14 days, with a large title and labelled axes")
I_LEGEND = img("s2", "Two lines, fasting and 2 hours after a meal, with a legend box in the upper right naming them")
I_RANGE = img("s3", "The fasting line on a y axis from 0 to 200, with every day marked on the x axis and a light grid")
I_NOTE = img("s4", "The fasting line with a green band from 80 to 130, a note naming the band, and an arrow at day 8 labelled Dose 1000 mg")
I_SUB = img("s5", "One figure with two charts: on the left the day-by-day line, on the right box plots of week 1 and week 2")

WALK = IMPORT + '''
# Patient P-017: blood glucose (mg/dL) for 14 days on metformin.
# The dose went up from 500 mg to 1000 mg on day 8.
days = list(range(1, 15))
fasting = [182, 176, 179, 171, 168, 165, 160, 152, 146, 141, 138, 133, 129, 127]
''' + POST + '''
plt.plot(days, fasting, marker="o", label="Fasting")
plt.plot(days, post_meal, marker="s", label="2 h after a meal")
plt.axhspan(80, 130, color="green", alpha=0.15, label="Fasting target")
plt.annotate("Dose 1000 mg", xy=(8, 152), xytext=(9, 225),
             arrowprops={"arrowstyle": "->"})
plt.title("Blood glucose, patient P-017, days 1 to 14")
plt.xlabel("Day")
plt.ylabel("Glucose (mg/dL)")
plt.ylim(0, 260)
plt.xticks(days)
plt.grid(True, alpha=0.3)
plt.legend(loc="lower left")
plt.show()

week1 = sum(fasting[:7]) / 7
week2 = sum(fasting[7:]) / 7
print("Fasting, week 1:", round(week1, 1))
print("Fasting, week 2:", round(week2, 1))
print("Change:", round(week2 - week1, 1))
'''
WALK_OUT = "Fasting, week 1: 171.6\nFasting, week 2: 138.0\nChange: -33.6"


def ln(start):
    """1-based number of the walkthrough line that starts with `start`."""
    for n, line in enumerate(WALK.split("\n"), 1):
        if line.startswith(start):
            return n
    raise KeyError(start)


READ_LABELS = "\n# Read the labels back from the chart, so the checker can see them\nax = plt.gca()\nprint(ax.get_title())\nprint(ax.get_xlabel())\nprint(ax.get_ylabel())\nplt.show()\n"
T1_SET = IMPORT + '''
# Assay (%) of one batch in a stability study at 25 °C
months = [0, 3, 6, 9, 12]
assay = [100.1, 99.6, 99.0, 98.7, 98.1]

plt.plot(months, assay, marker="o")
'''
T1_ASK = '# Add the title "Stability at 25 °C" and the axis labels "Month" and "Assay (%)"\n'
T1_SOL = T1_SET + T1_ASK + 'plt.title("Stability at 25 °C")\nplt.xlabel("Month")\nplt.ylabel("Assay (%)")\n' + READ_LABELS
T1_OUT = "Stability at 25 °C\nMonth\nAssay (%)"

READ_LINES = "\n# Read the line names back from the chart\nfor line in plt.gca().get_lines():\n    print(line.get_label())\nplt.show()\n"
T2_SET = IMPORT + '''
# Temperature (°C) of two cold rooms, every 4 hours
hours = [0, 4, 8, 12, 16, 20]
room1 = [4.2, 4.5, 4.8, 5.1, 4.7, 4.4]
room2 = [5.6, 6.0, 6.4, 6.9, 6.3, 5.8]

'''
T2_ASK = '# Plot both rooms, labelled "Room 1" and "Room 2", and add a legend\n'
T2_STARTER = T2_SET + T2_ASK + "plt.plot(hours, room1)\nplt.plot(hours, room2)\n" + READ_LINES
T2_SOL = (T2_SET + T2_ASK + 'plt.plot(hours, room1, label="Room 1")\nplt.plot(hours, room2, label="Room 2")\n'
          'plt.legend(loc="upper left")\n' + READ_LINES)
T2_OUT = "Room 1\nRoom 2"

T3_SET = IMPORT + '''
fasting = [182, 176, 179, 171, 168, 165, 160, 152, 146, 141, 138, 133, 129, 127]
days = list(range(1, 15))

plt.plot(days, fasting, marker="o")
'''
T3_ASK = "# Make the y axis run from 0 to 300, and add a grid\n"
READ_YLIM = "\n# Read the y axis range back from the chart\nbottom, top = plt.gca().get_ylim()\nprint(bottom, top)\nplt.show()\n"
T3_SOL = T3_SET + T3_ASK + "plt.ylim(0, 300)\nplt.grid(True)\n" + READ_YLIM
T3_OUT = "0.0 300.0"

T4_SET = IMPORT + '''
# Hardness (kN) of a tablet taken every few minutes during one compression run
samples = [1, 2, 3, 4, 5, 6]
hardness = [7.2, 7.4, 7.1, 6.8, 6.5, 6.3]
'''
T4_ASK = '''# One figure, two charts side by side:
# left, hardness against sample, titled "Trend"; right, a histogram with 4 bins, titled "Spread".
# Then print the two titles, separated by " | "
'''
T4_SOL = (T4_SET + "\n" + T4_ASK + "fig, (ax1, ax2) = plt.subplots(1, 2)\n\nax1.plot(samples, hardness, marker=\"o\")\nax1.set_title(\"Trend\")\n\n"
          "ax2.hist(hardness, bins=4, edgecolor=\"black\")\nax2.set_title(\"Spread\")\n\nplt.tight_layout()\nplt.show()\n\n"
          "print(ax1.get_title(), \"|\", ax2.get_title())\n")
T4_OUT = "Trend | Spread"


L = {
    "id": "5-3",
    "course": "bp101t",
    "unit": "Unit V",
    "unitTitle": "Data Visualization with Matplotlib",
    "number": "5.3",
    "title": "Labels, titles and legends",
    "minutes": 30,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "A chart has to stand on its own",
        "md": "A clinical pharmacist sends a doctor a chart of a patient's blood glucose. Two lines slope down. The doctor asks: which line is fasting? What are the units? Is the target band 80–130 or 70–180? When did the dose change?\n\nIf the chart can't answer those questions by itself, it has failed — and in healthcare a misread chart can mean a wrong dose. A chart that goes into a record, a report or a meeting must carry everything a reader needs: a **title**, **axis labels with units**, a **legend** for every line, an honest **axis range**, and **notes** for the events that matter.\n\nThis lesson adds all of them, and ends by putting **several charts in one figure** — the layout of most real reports.",
    },
    "learn": [
        "How to name a chart and its axes, with units: **plt.title()**, **plt.xlabel()**, **plt.ylabel()** and **fontsize**",
        "How to place a **legend** with **plt.legend(loc=...)**",
        "How to set an honest axis range with **plt.ylim()**, choose ticks with **plt.xticks()** and add a **grid**",
        "How to mark events and targets with **plt.annotate()**, **plt.text()** and **plt.axhspan()**, and put several charts in one figure with **plt.subplots()**",
    ],
    "explanation": [
        {
            "heading": "Title and axis labels",
            "md": "Every chart in a record needs three names: what the chart is, and what each axis measures, **with its unit**.\n\n" + C_TITLE + "\n" + O_TITLE + "\n" + I_TITLE + "\n\n`plt.title()` puts the name above the chart. `fontsize=14` makes it larger; the default is 12. `plt.xlabel()` and `plt.ylabel()` name the axes. *Glucose (mg/dL)* matters: a reader in a lab that reports mmol/L would otherwise misread every number by a factor of 18.\n\n`fasting[:7]` is the first week and `fasting[7:]` the second, list slices. The mean fell from 171.6 to 138.0 mg/dL.",
            "callout": {
                "type": "warning",
                "title": "Patient privacy",
                "md": "The title names the patient by a code, *P-017*, not by name. A chart that leaves the ward — in a report, a presentation or a project — must not identify the patient. Keep the key that links codes to names in the hospital's records only.",
            },
        },
        {
            "heading": "Legends: label= and loc=",
            "md": "Two lines need a legend. You met `label=` and `plt.legend()` in 5.1; `loc=` chooses where the box goes.\n\n" + C_LEGEND + "\n" + O_LEGEND + "\n" + I_LEGEND + "\n\nBoth lines start high on the left and fall to the right, so the **upper right** corner is empty: the legend goes there and covers no data. Other places: `\"upper left\"`, `\"lower left\"`, `\"lower right\"`, `\"center\"`, and `\"best\"`, which lets Matplotlib find the emptiest corner.\n\nThe label is what the reader sees, so write it for the reader: *2 h after a meal*, not *pp* or *line2*. Eleven of the fourteen post-meal readings are above 180 mg/dL, so the patient's control after meals still needs work.",
            "callout": {
                "type": "tip",
                "title": "Legend last",
                "md": "Call `plt.legend()` after all the `plt.plot()` lines. It collects the labels that exist when it runs; a line plotted after it is left out of the legend.",
            },
        },
        {
            "heading": "Honest axes: ylim, xticks and grid",
            "md": "Matplotlib zooms the y axis to fit the data (you saw it in 5.1). That can make a small change look huge. `plt.ylim()` sets the range yourself.\n\n" + C_RANGE + "\n" + O_RANGE + "\n" + I_RANGE + "\n\n- `plt.ylim(0, 200)` runs the y axis from 0 to 200, so the fall is shown at its true size: 55 mg/dL, about 30%. A real and important improvement, but not the plunge a zoomed axis would suggest.\n- `plt.xticks(days)` puts a tick at every day, 1 to 14, instead of Matplotlib's choice of every other one.\n- `plt.grid(True, alpha=0.3)` adds faint grid lines so values can be read off; `alpha` sets how see-through they are, from 0 (invisible) to 1.\n\n`plt.xlim()` does the same as `ylim` for the x axis.",
            "callout": {
                "type": "warning",
                "title": "Charts that mislead",
                "md": "Starting the y axis just below the data can make a drug look twice as good as a placebo when the difference is a few percent. Drug promotion in India is governed by a code of marketing practice (UCPMP) that requires claims to be accurate and not misleading, and a chart is a claim. Choose the axis range that shows the true size of the effect, and state it.",
            },
        },
        {
            "heading": "Notes on the chart: annotate, text and axhspan",
            "md": "The most important fact about this chart is not a number: the dose was doubled on day 8. Put it on the chart.\n\n" + C_NOTE + "\n" + O_NOTE + "\n" + I_NOTE + "\n\n- `plt.axhspan(80, 130, ...)` shades a horizontal **band** from 80 to 130: the fasting target. `alpha=0.15` keeps it faint, behind the line.\n- `plt.text(1, 85, \"...\")` writes text with its left end at x = 1, y = 85.\n- `plt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 175), arrowprops=...)` writes the note at `xytext` and draws an arrow to the point `xy`. `arrowprops` is a dictionary of arrow settings; `{\"arrowstyle\": \"->\"}` is a plain arrow.\n\nNow the story reads straight off the chart: the readings were falling slowly, the dose went up on day 8, and by days 13 and 14 the fasting glucose is inside the target.",
            "callout": {
                "type": "definition",
                "title": "Annotation",
                "md": "An **annotation** is a note on a chart that points at one place: `plt.annotate(text, xy=(x, y), xytext=(tx, ty), arrowprops={\"arrowstyle\": \"->\"})`. Use it for events — a dose change, a process change, an excursion — that explain the data.",
            },
        },
        {
            "heading": "Several charts in one figure: plt.subplots()",
            "md": "A report often puts two views side by side. `plt.subplots()` makes one **figure** holding several **axes** — one per chart.\n\n" + C_SUB + "\n" + O_SUB + "\n" + I_SUB + "\n\n`plt.subplots(1, 2, figsize=(10, 4))` makes 1 row of 2 charts, in a figure 10 by 4 inches. It returns the figure and the axes, which are unpacked into `fig`, `ax1` and `ax2`.\n\nEach axes object has its own methods. Most are the `plt` functions with `set_` in front: `ax1.set_title()`, `ax1.set_xlabel()`, `ax1.set_ylabel()`, `ax1.set_ylim()`. The drawing ones keep their names: `ax1.plot()`, `ax2.hist()`, `ax2.boxplot()`, `ax2.legend()`.\n\n`plt.tight_layout()` spaces the charts so their labels don't overlap. The left chart shows the daily trend; the right one compares the weeks.\n\nEven a single chart has one axes: `plt.gca()`, *get current axes*, returns it. The tasks use it to read your labels back: `plt.gca().get_title()`.",
            "callout": {
                "type": "definition",
                "title": "Figure and axes",
                "md": "The **figure** is the whole picture; each **axes** is one chart inside it, with its own x and y axis. `fig, (ax1, ax2) = plt.subplots(1, 2)` makes a figure with two axes side by side; `plt.subplots(2, 1)` stacks them.",
            },
        },
    ],
    "walkthrough": {
        "intro": "Everything in one chart: a patient's two weeks of glucose readings, with a title, labelled axes, a legend, an honest range, the target band and the dose change marked.",
        "filename": "glucose_report.py",
        "code": WALK,
        "output": WALK_OUT,
        "plot": {"src": CHARTS + "/walk.png", "alt": "Two falling glucose lines over 14 days on a 0 to 260 axis, a green target band from 80 to 130, an arrow at day 8 labelled Dose 1000 mg, a title, labelled axes, a grid and a legend in the lower left", "step": 9},
        "steps": [
            {"line": None, "say": "This program turns two weeks of a patient's glucose readings into a chart a doctor can read on its own.", "output": None, "audio": "step-01.mp3"},
            {"line": ln("days ="), "say": "The data: days one to fourteen, fasting readings, and readings two hours after a meal. The patient is a code, P zero one seven.", "output": None, "audio": "step-02.mp3", "vars": {"days": "[1, 2, 3, ..., 14]", "fasting": "a list of 14 readings", "post_meal": "a list of 14 readings"}},
            {"line": ln("plt.plot(days, fasting"), "say": "Two lines, each with its own marker and a label for the legend.", "output": None, "audio": "step-03.mp3"},
            {"line": ln("plt.axhspan("), "say": "A faint green band from eighty to one thirty: the fasting target. It has a label too, so it appears in the legend.", "output": None, "audio": "step-04.mp3"},
            {"line": ln("plt.annotate("), "say": "An arrow pointing at day eight, with the note: dose one thousand milligrams. The statement continues on the next line.", "output": None, "audio": "step-05.mp3"},
            {"line": ln("plt.title("), "say": "The title, and both axes named with units.", "output": None, "audio": "step-06.mp3"},
            {"line": ln("plt.ylim("), "say": "The y axis from zero, so the fall is shown at its true size, and a tick for every day.", "output": None, "audio": "step-07.mp3"},
            {"line": ln("plt.grid("), "say": "A faint grid, and the legend in the empty lower left corner.", "output": None, "audio": "step-08.mp3"},
            {"line": ln("plt.legend("), "say": "Three entries in the legend: the two lines and the target band.", "output": None, "audio": "step-09.mp3"},
            {"line": ln("plt.show()"), "say": "The chart. Both lines fall after the dose change, and by the last two days the fasting line is inside the green band.", "output": None, "audio": "step-10.mp3"},
            {"line": ln("week1 ="), "say": "The mean fasting reading of each week, using slices: the first seven days and the last seven.", "output": None, "audio": "step-11.mp3", "vars": {"week1": "171.57142857142858", "week2": "138.0"}},
            {"line": ln("print(\"Fasting, week 1"), "say": "Week one, one seventy one point six.", "output": "Fasting, week 1: 171.6", "audio": "step-12.mp3"},
            {"line": ln("print(\"Fasting, week 2"), "say": "Week two, one thirty eight.", "output": "Fasting, week 2: 138.0", "audio": "step-13.mp3"},
            {"line": ln("print(\"Change"), "say": "A fall of thirty three point six milligrams per decilitre. The chart shows when it happened; the numbers say how much.", "output": "Change: -33.6", "audio": "step-14.mp3"},
        ],
        "keyTerms": [
            {"term": "plt.title(\"...\", fontsize=14)", "meaning": "The chart's name, above it, in a chosen size."},
            {"term": "plt.legend(loc=\"lower left\")", "meaning": "The legend, in the corner you choose (\"best\" lets Matplotlib pick)."},
            {"term": "plt.ylim(0, 260) / plt.xticks(days)", "meaning": "The y axis range, and where the x axis ticks go."},
            {"term": "plt.grid(True, alpha=0.3)", "meaning": "Faint grid lines to read values off."},
            {"term": "plt.annotate(text, xy=..., xytext=..., arrowprops=...)", "meaning": "A note with an arrow pointing at one place."},
            {"term": "plt.axhspan(80, 130)", "meaning": "A shaded horizontal band: a target range."},
        ],
    },
    "errors": {
        "intro": "Both errors come from axes objects, the charts inside a figure made with plt.subplots().",
        "examples": [
            {
                "title": "Calling ax.title() instead of ax.set_title()",
                "code": "import matplotlib.pyplot as plt\n\nfig, ax = plt.subplots()\nax.plot([1, 2, 3], [182, 176, 179])\nax.title(\"Fasting glucose\")\nplt.show()",
                "output": "TypeError: 'Text' object is not callable",
                "errorLine": 5,
                "md": "On an axes, `title` is not a function: it is the title's text object, so calling it fails. The function is `ax.set_title(\"Fasting glucose\")`. The same goes for `ax.set_xlabel()`, `ax.set_ylabel()` and `ax.set_ylim()`.",
            },
            {
                "title": "Unpacking more charts than you made",
                "code": "import matplotlib.pyplot as plt\n\nfig, (ax1, ax2, ax3) = plt.subplots(1, 2)\nplt.show()",
                "output": "ValueError: not enough values to unpack (expected 3, got 2)",
                "errorLine": 3,
                "md": "`plt.subplots(1, 2)` makes 2 charts, but the brackets ask for 3 names. Match them: `fig, (ax1, ax2) = plt.subplots(1, 2)`, or ask for `plt.subplots(1, 3)`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Axis labels without units: `plt.ylabel(\"Glucose\")`",
            "see": "No error, but a reader can't tell mg/dL from mmol/L",
            "fix": "Put the unit in brackets: `plt.ylabel(\"Glucose (mg/dL)\")`.",
        },
        {
            "mistake": "Using `plt.title()` with subplots",
            "see": "No error, but only the last chart gets the title",
            "fix": "With subplots, name each chart on its own axes: `ax1.set_title(...)`, `ax2.set_title(...)`.",
        },
        {
            "mistake": "Calling `plt.legend()` before the lines are plotted",
            "see": "An empty legend, or none at all",
            "fix": "Plot every line with its `label=` first, then call `plt.legend()`.",
        },
        {
            "mistake": "Cutting the y axis to make a small effect look big",
            "see": "A dramatic chart that misleads. In promotional material that breaks the marketing code",
            "fix": "Choose the range with `plt.ylim()` to show the true size of the change, and say what it is in numbers.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Name the chart",
            "md": "Add the title `Stability at 25 °C` and the axis labels `Month` and `Assay (%)`. The last lines of the program read them back from the chart. The output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": T1_SET + T1_ASK + READ_LABELS,
            "hints": [
                "plt.title(\"Stability at 25 °C\")",
                "plt.xlabel(\"Month\") and plt.ylabel(\"Assay (%)\"), before the lines that read them back.",
            ],
            "solution": T1_SOL,
            "check": {"type": "exactOutput", "mustContain": ["plt.title(", "plt.xlabel(", "plt.ylabel("], "plot": True},
        },
        {
            "id": "t2",
            "title": "Which room is which?",
            "md": "Give the two lines the labels `Room 1` and `Room 2`, and add a **legend**. The last lines print the name of each line on the chart. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": T2_STARTER,
            "hints": [
                "Add label=\"Room 1\" inside the first plt.plot(), and label=\"Room 2\" inside the second.",
                "Then plt.legend(). Without labels, Matplotlib names the lines _child0 and _child1.",
            ],
            "solution": T2_SOL,
            "solutionNote": "Room 2 runs about 1.5 °C warmer than Room 1 and peaks at 6.9 °C at hour 12. Both are inside 2–8 °C, but Room 2 has less margin: worth checking its door seal and cooling unit.",
            "check": {"type": "exactOutput", "mustContain": ["label=", "plt.legend("], "plot": True},
        },
        {
            "id": "t3",
            "title": "An honest y axis",
            "md": "Make the y axis run from **0 to 300**, and add a **grid**. The last line prints the y axis range. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": T3_SET + T3_ASK + READ_YLIM,
            "hints": [
                "plt.ylim(0, 300)",
                "plt.grid(True). Both go before the line that reads the range back.",
            ],
            "solution": T3_SOL,
            "check": {"type": "exactOutput", "mustContain": ["plt.ylim(", "plt.grid("], "plot": True},
        },
        {
            "id": "t4",
            "title": "Trend and spread, side by side",
            "md": "Make **one figure with two charts** using `plt.subplots(1, 2)`. Left: a line plot of hardness against sample, titled `Trend`. Right: a histogram of hardness with **4 bins**, titled `Spread`. Then print the two titles with ` | ` between them. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": T4_SET + "\n" + T4_ASK,
            "hints": [
                "fig, (ax1, ax2) = plt.subplots(1, 2), then ax1.plot(...) and ax2.hist(hardness, bins=4).",
                "ax1.set_title(\"Trend\"), ax2.set_title(\"Spread\"); print(ax1.get_title(), \"|\", ax2.get_title())",
            ],
            "solution": T4_SOL,
            "solutionNote": "The two views answer different questions: the trend shows hardness drifting down through the run; the histogram shows how wide the spread is. A report usually needs both.",
            "check": {"type": "exactOutput", "mustContain": ["plt.subplots(", "set_title("], "plot": True},
        },
    ],
    "quiz": [
        {
            "q": "Which line gives the y axis the name *Glucose (mg/dL)*?",
            "options": ["plt.title(\"Glucose (mg/dL)\")", "plt.ylabel(\"Glucose (mg/dL)\")", "plt.legend(\"Glucose (mg/dL)\")", "plt.yticks(\"Glucose (mg/dL)\")"],
            "answer": 1,
            "why": "ylabel names the y axis; title names the whole chart.",
            "code": True,
        },
        {
            "q": "What does `loc=\"upper right\"` in `plt.legend()` set?",
            "options": ["The legend's text", "Where the legend box goes", "The colour of the legend", "Which lines appear in it"],
            "answer": 1,
            "why": "loc places the legend; \"best\" lets Matplotlib choose the emptiest spot.",
        },
        {
            "q": "Why set `plt.ylim(0, 200)` on a chart of a fall from 182 to 127?",
            "options": ["To make the fall look bigger", "To show the change at its true size", "Because Matplotlib cannot draw without it", "To add a grid"],
            "answer": 1,
            "why": "An automatic zoom can exaggerate a change. Starting from 0 shows its real size.",
        },
        {
            "q": "What does `plt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 175), arrowprops={\"arrowstyle\": \"->\"})` draw?",
            "options": ["A line from day 8 to day 9", "The note at (9, 175) with an arrow to the point (8, 152)", "A shaded band", "A second chart"],
            "answer": 1,
            "why": "xytext is where the note goes; xy is the point the arrow points at.",
        },
        {
            "q": "After `fig, (ax1, ax2) = plt.subplots(1, 2)`, how do you title the left chart?",
            "options": ["plt.title(\"Left\")", "ax1.title(\"Left\")", "ax1.set_title(\"Left\")", "fig.title(\"Left\")"],
            "answer": 2,
            "why": "Axes methods put set_ in front: set_title, set_xlabel, set_ylabel. ax1.title(...) raises a TypeError.",
            "code": True,
        },
        {
            "q": "A chart of a patient's readings is going into a college project. How should the patient be named on it?",
            "options": ["Full name, so it is clear", "Name and hospital number", "A code such as P-017, with no identifying details", "Not at all, and remove the units too"],
            "answer": 2,
            "why": "Patient data used outside care must not identify the patient. A code keeps the chart useful and private.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "How are a title and axis labels added to a Matplotlib chart?",
                "marks": 2,
                "md": "```python\nplt.title(\"Blood glucose\")\nplt.xlabel(\"Day\")\nplt.ylabel(\"Glucose (mg/dL)\")\n```\n\n`plt.title()` names the chart; `plt.xlabel()` and `plt.ylabel()` name the axes, which should include units. `fontsize=` changes the text size.",
            },
            {
                "q": "What is a legend? How is it added?",
                "marks": 2,
                "md": "A **legend** is the key that identifies each line or set of points on a chart. Give each plot a `label=\"...\"`, then call `plt.legend()`; `loc=` sets its position, e.g. `plt.legend(loc=\"upper right\")`.",
            },
            {
                "q": "What is the use of plt.subplots()?",
                "marks": 2,
                "md": "`plt.subplots(rows, cols)` creates one **figure** with several **axes** (charts) in a grid, e.g. `fig, (ax1, ax2) = plt.subplots(1, 2)` for two charts side by side. Each axes is drawn and labelled with its own methods: `ax1.plot()`, `ax1.set_title()`, `ax1.set_xlabel()`.",
            },
        ],
        "long": [
            {
                "q": "Explain how to make a Matplotlib chart complete and readable: titles, labels, legends, axis limits, ticks, grid and annotations.",
                "marks": 5,
                "md": "1. **Title** — `plt.title(\"...\", fontsize=14)` says what the chart shows.\n2. **Axis labels with units** — `plt.xlabel(\"Day\")`, `plt.ylabel(\"Glucose (mg/dL)\")`.\n3. **Legend** — `label=\"...\"` on each line, then `plt.legend(loc=\"best\")`.\n4. **Axis limits** — `plt.xlim()` and `plt.ylim()` set the range; an honest range shows a change at its true size.\n5. **Ticks** — `plt.xticks(values)` and `plt.yticks(values)` choose where ticks go.\n6. **Grid** — `plt.grid(True, alpha=0.3)` helps reading values.\n7. **Annotations** — `plt.annotate(text, xy=(x, y), xytext=(tx, ty), arrowprops={\"arrowstyle\": \"->\"})` points to an event; `plt.text(x, y, text)` writes a note; `plt.axhspan(a, b)` shades a target range.\n8. **Several charts** — `fig, (ax1, ax2) = plt.subplots(1, 2)` with `ax.set_title()`, `ax.set_xlabel()` and `plt.tight_layout()`.\n\nA complete chart can be understood without the text around it, and patient charts use codes, not names.",
            },
            {
                "q": "Write a Python program to plot fasting and post-meal blood glucose of a patient over 14 days with a title, labelled axes, a legend, the target range shaded and the day of a dose change marked.",
                "marks": 5,
                "md": "```python\nimport matplotlib.pyplot as plt\n\ndays = list(range(1, 15))\nfasting = [182, 176, 179, 171, 168, 165, 160, 152, 146, 141, 138, 133, 129, 127]\npost_meal = [248, 240, 244, 236, 231, 226, 220, 205, 196, 190, 184, 178, 172, 169]\n\nplt.plot(days, fasting, marker=\"o\", label=\"Fasting\")\nplt.plot(days, post_meal, marker=\"s\", label=\"2 h after a meal\")\nplt.axhspan(80, 130, color=\"green\", alpha=0.15, label=\"Fasting target\")\nplt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 225),\n             arrowprops={\"arrowstyle\": \"->\"})\nplt.title(\"Blood glucose, patient P-017\")\nplt.xlabel(\"Day\")\nplt.ylabel(\"Glucose (mg/dL)\")\nplt.ylim(0, 260)\nplt.grid(True, alpha=0.3)\nplt.legend(loc=\"lower left\")\nplt.show()\n```\n\n**How it works**: two labelled lines; `axhspan` shades the target; `annotate` marks the dose change; the title, labels with units, an axis from 0 and the legend make the chart complete.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 5.3 · Labels, titles and legends",
        "children": [
            {"label": "Names", "children": [{"label": "plt.title(fontsize=)"}, {"label": "xlabel / ylabel"}, {"label": "Units in brackets"}]},
            {"label": "Legend", "children": [{"label": "label=\"...\""}, {"label": "plt.legend(loc=)"}, {"label": "After the plots"}]},
            {"label": "Axes", "children": [{"label": "plt.ylim() / xlim()"}, {"label": "plt.xticks()"}, {"label": "plt.grid()"}]},
            {"label": "Notes", "children": [{"label": "plt.annotate()"}, {"label": "plt.text()"}, {"label": "plt.axhspan()"}]},
            {"label": "Subplots", "children": [{"label": "fig, (ax1, ax2)"}, {"label": "ax.set_title()"}, {"label": "plt.tight_layout()"}]},
        ],
    },
    "summary": [
        "`plt.title()`, `plt.xlabel()` and `plt.ylabel()` name the chart and its axes; every axis label carries its unit.",
        "Give each line a `label=`, then call `plt.legend(loc=...)` after the plots; put the legend where it covers no data.",
        "`plt.ylim()` sets an honest range, `plt.xticks()` places the ticks and `plt.grid()` helps reading values. A chart must not exaggerate an effect.",
        "`plt.annotate()` points at events, `plt.text()` writes notes and `plt.axhspan()` shades a target band.",
        "`fig, (ax1, ax2) = plt.subplots(1, 2)` puts two charts in one figure; label each with `ax.set_title()`, `ax.set_xlabel()`, and finish with `plt.tight_layout()`.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["matplotlib title xlabel ylabel legend tutorial", "matplotlib subplots annotate beginners"],
    },
    "animations": [
        {
            "id": "anatomy",
            "title": "The parts of a complete chart",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "chart", "type": "card", "title": "A chart a doctor can read", "icon": "\U0001fa7a", "color": "slate", "mono": True,
                 "lines": ["title   what is this?", "xlabel  Day", "ylabel  Glucose (mg/dL)", "legend  which line is which", "note    what happened, when"],
                 "desktop": {"x": 40, "y": 24, "w": 320, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "names", "type": "pill", "text": "1 · name it: title and axes", "color": "indigo",
                 "desktop": {"x": 400, "y": 44, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "key", "type": "pill", "text": "2 · key it: legend", "color": "amber",
                 "desktop": {"x": 400, "y": 104, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 236, "w": 328, "h": 30}},
                {"id": "note", "type": "pill", "text": "3 · explain it: notes and bands", "color": "emerald",
                 "desktop": {"x": 400, "y": 164, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 276, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "The code for each part",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 324, "w": 328, "h": 264}},
            ],
            "steps": [
                {"say": "A doctor gets a chart with two lines and nothing else. What do they need to read it on their own?", "audio": "anim-anatomy-01.mp3",
                 "actions": [{"do": "show", "target": "chart"}, {"do": "show", "target": "out"}, {"do": "scanLines", "target": "chart"}]},
                {"say": "First, names. A title says what the chart is. Axis labels say what is measured, with units.", "audio": "anim-anatomy-02.mp3",
                 "actions": [{"do": "show", "target": "names"}, {"do": "pulse", "target": "names"}, {"do": "highlightLine", "target": "chart", "line": 2},
                             {"do": "appendOutput", "target": "out", "text": "plt.title(\"Blood glucose, patient P-017\")"},
                             {"do": "appendOutput", "target": "out", "text": "plt.xlabel(\"Day\");  plt.ylabel(\"Glucose (mg/dL)\")"}]},
                {"say": "Second, a key. Each line gets a label, and the legend shows which colour is which.", "audio": "anim-anatomy-03.mp3",
                 "actions": [{"do": "show", "target": "key"}, {"do": "pulse", "target": "key"}, {"do": "highlightLine", "target": "chart", "line": 3},
                             {"do": "appendOutput", "target": "out", "text": "plt.plot(days, fasting, label=\"Fasting\");  plt.legend()"}]},
                {"say": "Third, the story. A shaded band shows the target, and an arrow marks the day the dose changed.", "audio": "anim-anatomy-04.mp3",
                 "actions": [{"do": "show", "target": "note"}, {"do": "pulse", "target": "note"}, {"do": "highlightLine", "target": "chart", "line": 4},
                             {"do": "appendOutput", "target": "out", "text": "plt.axhspan(80, 130);  plt.annotate(\"Dose 1000 mg\", xy=(8, 152), ...)"}]},
                {"say": "Names, a key and the story. Now the chart answers the doctor's questions without anyone standing next to it.", "audio": "anim-anatomy-05.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "→ a chart that stands on its own"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "5-3", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
