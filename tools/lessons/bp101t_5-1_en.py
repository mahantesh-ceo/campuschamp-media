"""Lesson 5.1 (English). Run to write content/bp101t/5-1/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of matplotlib 3.5.2 and pandas 1.5.3 in Champ Lab (Pyodide 0.25.1). Every
# program also prints something, so each task is checked on its output as well as its chart.
# The chart images in media/bp101t/5-1/charts/ were drawn by these same programs in Champ Lab.
CHARTS = "media/bp101t/5-1/charts"


def img(name, alt):
    return "![" + alt + "](" + CHARTS + "/" + name + ".png)"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


IMPORT = "import matplotlib.pyplot as plt\n"
STAB = '''
# Assay (%) of one batch in a stability study, tested every 3 months
months = [0, 3, 6, 9, 12]
assay = [100.1, 99.6, 99.0, 98.7, 98.1]
'''
ACCEL = '''
# The same product stored at 25 °C and, in the accelerated study, at 40 °C
months = [0, 1, 2, 3, 6]
a25 = [100.1, 99.9, 99.8, 99.6, 99.2]
a40 = [100.1, 99.0, 98.1, 97.2, 94.6]
'''
LABELS = 'plt.xlabel("Month")\nplt.ylabel("Assay (%)")\n'

S1 = IMPORT + STAB + "\nplt.plot(months, assay)\nplt.show()\n\nprint(\"Points plotted:\", len(months))\n"
S2 = (IMPORT + STAB + "\nplt.plot(months, assay, marker=\"o\", color=\"green\", linestyle=\"--\")\n"
      + LABELS + "plt.title(\"Stability at 25 °C / 60% RH\")\nplt.show()\n\nprint(\"Lowest assay:\", min(assay))\n")
S3 = (IMPORT + ACCEL + "\nplt.plot(months, a25, marker=\"o\", label=\"25 °C / 60% RH\")\n"
      "plt.plot(months, a40, marker=\"s\", label=\"40 °C / 75% RH\")\n" + LABELS
      + "plt.legend()\nplt.show()\n\nprint(\"Drop at 25 °C:\", round(a25[0] - a25[-1], 1))\n"
      "print(\"Drop at 40 °C:\", round(a40[0] - a40[-1], 1))\n")
S4 = (IMPORT + ACCEL + "\nplt.plot(months, a40, marker=\"o\")\nplt.axhline(95, color=\"red\", linestyle=\"--\")\n"
      + LABELS + "plt.show()\n\nfor i in range(len(months)):\n    if a40[i] < 95:\n"
      "        print(\"Month\", months[i], \"is below 95%:\", a40[i])\n")
S5 = '''import pandas as pd
import matplotlib.pyplot as plt

# The 40 °C results, as the lab saved them
data = """month,assay
0,100.1
1,99.0
2,98.1
3,97.2
6,94.6
"""
with open("stability_40.csv", "w") as f:
    f.write(data)

stab = pd.read_csv("stability_40.csv")
plt.plot(stab["month"], stab["assay"], marker="o")
''' + LABELS + '''plt.show()

print("Rows:", len(stab))
print("Lowest:", stab["assay"].min())
'''

C_FIRST, O_FIRST = py(S1), out("Points plotted: 5")
C_STYLE, O_STYLE = py(S2), out("Lowest assay: 98.1")
C_TWO, O_TWO = py(S3), out("Drop at 25 °C: 0.9\nDrop at 40 °C: 5.5")
C_LIMIT, O_LIMIT = py(S4), out("Month 6 is below 95%: 94.6")
C_PANDAS, O_PANDAS = py(S5), out("Rows: 5\nLowest: 94.6")

I_FIRST = img("s1", "Line plot of assay against month: five points joined by a line, falling from 100.1 to 98.1")
I_STYLE = img("s2", "The same line, green and dashed, with a circle at each point, axis labels and a title")
I_TWO = img("s3", "Two lines with a legend: the 25 °C line stays near 100%, the 40 °C line falls to 94.6")
I_LIMIT = img("s4", "The 40 °C line with a red dashed line at 95%; the last point, month 6, is below it")
I_PANDAS = img("s5", "Line plot of the assay column against the month column of the table")

WALK = '''import pandas as pd
import matplotlib.pyplot as plt

# Vaccine fridge readings every 2 hours for one day (allowed: 2 to 8 °C)
data = """hour,temp
0,4.8
2,5.1
4,4.6
6,4.9
8,5.3
10,6.2
12,9.4
14,7.1
16,5.5
18,4.7
20,4.4
22,4.9
"""
with open("fridge_log.csv", "w") as f:
    f.write(data)

log = pd.read_csv("fridge_log.csv")
plt.plot(log["hour"], log["temp"], marker="o")
plt.axhline(8, color="red", linestyle="--")
plt.axhline(2, color="red", linestyle="--")
plt.xlabel("Hour")
plt.ylabel("Temperature (°C)")
plt.title("Vaccine fridge, 24 hours")
plt.show()

high = log[log["temp"] > 8]
print("Readings:", len(log))
print("Above 8 °C:", len(high))
print(high)
'''
HIGH = "   hour  temp\n6    12   9.4"
WALK_OUT = "Readings: 12\nAbove 8 °C: 1\n" + HIGH


def ln(start):
    """1-based number of the walkthrough line that starts with `start`."""
    for n, line in enumerate(WALK.split("\n"), 1):
        if line.startswith(start):
            return n
    raise KeyError(start)


# Tasks
T1_SET = IMPORT + '''
# Hardness (kN) of a tablet taken every few minutes during one compression run
samples = [1, 2, 3, 4, 5, 6]
hardness = [7.2, 7.4, 7.1, 6.8, 6.5, 6.3]
'''
T1_ASK = "# Plot hardness against sample, then print the two lines below"
T1_SOL = T1_SET + "\n" + T1_ASK + "\nplt.plot(samples, hardness)\nplt.show()\n\nprint(\"Samples:\", len(samples))\nprint(\"Last hardness:\", hardness[-1])\n"
T1_OUT = "Samples: 6\nLast hardness: 6.3"

T2_SET = IMPORT + '''
# Moisture (%) of granules in the dryer, measured every 10 minutes
minutes = [0, 10, 20, 30, 40, 50]
moisture = [8.5, 6.1, 4.3, 3.0, 2.2, 1.9]
'''
T2_ASK = "# Circles, a dashed line and axis labels; then print the final moisture"
T2_SOL = (T2_SET + "\n" + T2_ASK + "\nplt.plot(minutes, moisture, marker=\"o\", linestyle=\"--\")\n"
          "plt.xlabel(\"Minutes\")\nplt.ylabel(\"Moisture (%)\")\nplt.show()\n\nprint(\"Final moisture:\", moisture[-1])\n")
T2_OUT = "Final moisture: 1.9"

T3_SET = IMPORT + '''
# The same granules dried at 50 °C and at 60 °C
minutes = [0, 10, 20, 30, 40, 50]
dry_50 = [8.5, 6.1, 4.3, 3.0, 2.2, 1.9]
dry_60 = [8.5, 5.0, 3.1, 2.0, 1.4, 1.2]
'''
T3_ASK = "# Both lines on one chart, with labels and a legend; then print the two final values"
T3_SOL = (T3_SET + "\n" + T3_ASK + "\nplt.plot(minutes, dry_50, marker=\"o\", label=\"50 °C\")\n"
          "plt.plot(minutes, dry_60, marker=\"o\", label=\"60 °C\")\nplt.legend()\nplt.show()\n\n"
          "print(\"Final at 50 °C:\", dry_50[-1])\nprint(\"Final at 60 °C:\", dry_60[-1])\n")
T3_OUT = "Final at 50 °C: 1.9\nFinal at 60 °C: 1.2"

T4_SET = IMPORT + '''
# Temperature (°C) inside a vaccine shipment box, every 4 hours (allowed: 2 to 8 °C)
hours = [0, 4, 8, 12, 16, 20, 24]
temp = [5.0, 5.6, 6.1, 8.7, 9.2, 6.8, 5.4]
'''
T4_ASK = "# Plot the readings with a limit line at 8, then count the readings above 8"
T4_SOL = (T4_SET + "\n" + T4_ASK + "\nplt.plot(hours, temp, marker=\"o\")\nplt.axhline(8, color=\"red\", linestyle=\"--\")\n"
          "plt.show()\n\ncount = 0\nfor t in temp:\n    if t > 8:\n        count = count + 1\nprint(\"Readings above 8:\", count)\n")
T4_OUT = "Readings above 8: 2"


L = {
    "id": "5-1",
    "course": "bp101t",
    "unit": "Unit V",
    "unitTitle": "Data Visualization with Matplotlib",
    "number": "5.1",
    "title": "Line plots",
    "minutes": 25,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "See the trend, not the numbers",
        "md": "A stability study tests the same batch again and again: at 0, 3, 6, 9 and 12 months. Here are the assay results: 100.1, 99.6, 99.0, 98.7, 98.1.\n\nIs the drug losing potency? Slowly or quickly? Will it still be above 95% at 24 months? Five numbers in a row make you work it out. A **line plot** shows it at a glance: one point for each test, joined in time order, and the slope of the line *is* the answer.\n\nThis unit uses **Matplotlib**, the library almost every Python chart is built on. It runs in Champ Lab: run a program and the chart appears under its output. In this lesson you draw line plots of stability data and temperature logs — the charts a QA department looks at every week.",
    },
    "learn": [
        "How to draw a line plot with **plt.plot(x, y)** and show it with **plt.show()**",
        "How to change the look of a line: **marker**, **color** and **linestyle**, and name the axes with **plt.xlabel()** and **plt.ylabel()**",
        "How to put two lines on one chart and tell them apart with **label=** and **plt.legend()**",
        "How to draw a limit line with **plt.axhline()**, and plot columns of a pandas table",
    ],
    "explanation": [
        {
            "heading": "Your first line plot: plt.plot(x, y)",
            "md": "Matplotlib's drawing commands live in its `pyplot` module. Everyone imports it with the short name `plt`.\n\n" + C_FIRST + "\n" + O_FIRST + "\n" + I_FIRST + "\n\n`plt.plot(months, assay)` takes two lists of the same length. The first gives the **x** values, along the bottom; the second gives the **y** values, up the side. Point by point: month 0 with 100.1, month 3 with 99.6, and so on. Matplotlib puts a point at each pair and joins them with straight lines, in the order of the lists.\n\n`plt.show()` says the chart is finished. On a computer it opens a window; in Champ Lab the chart appears under the output. The `print` still runs as usual.\n\nThe line falls about 2% in a year. Now read the y axis: it runs only from 98 to 100. Matplotlib zooms in on the data, so a small 2% drop fills the whole height and looks steep. Always read the numbers on the axes, not just the shape; lesson 5.7 comes back to this.",
            "callout": {
                "type": "definition",
                "title": "Line plot",
                "md": "A **line plot** shows how one quantity changes with another — usually with time. Each (x, y) pair is a point, and the points are joined in order. `plt.plot(x, y)` draws it; `x` and `y` must have the same number of values.",
            },
        },
        {
            "heading": "Markers, colour, line style and labels",
            "md": "The plain line hides where the real measurements are. Keyword arguments change how the line looks, and three more lines name the chart.\n\n" + C_STYLE + "\n" + O_STYLE + "\n" + I_STYLE + "\n\n- `marker=\"o\"` puts a circle on each measured point. Others: `\"s\"` square, `\"^\"` triangle, `\"x\"` cross.\n- `color=\"green\"` sets the colour: `\"red\"`, `\"blue\"`, `\"black\"`, `\"orange\"`...\n- `linestyle=\"--\"` makes it dashed. `\"-\"` is solid (the default), `\":\"` dotted, `\"-.\"` dash-dot.\n\n`plt.xlabel()` and `plt.ylabel()` name the axes, with units, and `plt.title()` names the chart. Lesson 5.3 covers labels, titles and legends in detail; from now on, every chart in this course has axis labels.",
            "callout": {
                "type": "tip",
                "title": "Mark the real points",
                "md": "Use a marker whenever the points are measurements. The straight line between two tests is only a guess at what happened in between; the markers show which values were actually measured.",
            },
        },
        {
            "heading": "Two lines on one chart: label= and plt.legend()",
            "md": "Each `plt.plot()` before `plt.show()` adds another line to the **same** chart. The accelerated study stores the product at 40 °C to see in six months what might happen in two years.\n\n" + C_TWO + "\n" + O_TWO + "\n" + I_TWO + "\n\nMatplotlib gives each line its own colour automatically. `label=` names each line, and `plt.legend()` draws the box that matches names to colours. Without the legend, nobody can tell which line is which.\n\nThe chart makes the comparison immediate: at 25 °C the line is almost flat, a 0.9% drop. At 40 °C it falls steeply, a 5.5% drop in six months. Heat speeds up degradation, which is why storage conditions are printed on every label.",
            "callout": {
                "type": "definition",
                "title": "Legend",
                "md": "A **legend** is the key that says which line is which. Give each `plt.plot()` a `label=\"...\"`, then call `plt.legend()` once, before `plt.show()`.",
            },
        },
        {
            "heading": "A limit line: plt.axhline()",
            "md": "A QC chart is read against a limit. `plt.axhline(y)` draws a horizontal line right across the chart at that y value.\n\n" + C_LIMIT + "\n" + O_LIMIT + "\n" + I_LIMIT + "\n\nThe red dashed line is the 95% assay limit. Any point below it is out of specification, and the eye finds it at once: month 6. The loop finds the same point in the numbers, so the chart and the printed report agree.\n\n`plt.axvline(x)` is the partner: a vertical line, for example to mark the day a process changed.",
            "callout": {
                "type": "warning",
                "title": "Never tidy a chart",
                "md": "If a point is below the limit, it stays on the chart. Deleting it, changing it or leaving it out so the chart looks clean is data falsification. A chart in a QC record must show every result that was measured.",
            },
        },
        {
            "heading": "Plotting columns of a table",
            "md": "Real results come in files. A pandas column works in `plt.plot()` just like a list.\n\n" + C_PANDAS + "\n" + O_PANDAS + "\n" + I_PANDAS + "\n\n`stab[\"month\"]` is x and `stab[\"assay\"]` is y. Look at the bottom axis: months 3 to 6 take twice the space of 0 to 1, because Matplotlib places each point at its real x value. That is why x is always given. With only `plt.plot(stab[\"assay\"])`, Matplotlib would number the points 0, 1, 2, 3, 4 and draw month 6 as if it were month 4.",
            "callout": {
                "type": "tip",
                "title": "Always pass x",
                "md": "`plt.plot(y)` alone uses 0, 1, 2 ... as x. That is only right when the measurements are evenly spaced and start at 0. Pass the real times: `plt.plot(times, values)`.",
            },
        },
    ],
    "walkthrough": {
        "intro": "A vaccine fridge must stay between 2 and 8 °C. This program plots one day of readings with both limits, and lists any reading outside them.",
        "filename": "fridge_log.py",
        "code": WALK,
        "output": WALK_OUT,
        "plot": {"src": CHARTS + "/walk.png", "alt": "Fridge temperature over 24 hours with red dashed lines at 2 and 8 °C; the reading at hour 12, 9.4, is above the top line", "step": 6},
        "steps": [
            {"line": None, "say": "This program draws one day of a vaccine fridge's temperature log, with its limits.", "output": None, "audio": "step-01.mp3"},
            {"line": 2, "say": "Matplotlib's plotting module is imported with the short name p l t. Pandas reads the file.", "output": None, "audio": "step-02.mp3"},
            {"line": ln("data ="), "say": "Twelve readings, one every two hours. Lines nineteen to twenty two save them and read them into log.", "output": None, "audio": "step-03.mp3", "vars": {"log": "a DataFrame, 12 rows x 2 columns"}},
            {"line": ln("plt.plot("), "say": "plot takes hour as x and temperature as y, and puts a circle on every reading.", "output": None, "audio": "step-04.mp3"},
            {"line": ln("plt.axhline(8"), "say": "Two red dashed lines across the chart: the upper limit, eight degrees, and the lower limit, two.", "output": None, "audio": "step-05.mp3"},
            {"line": ln("plt.xlabel("), "say": "Axis labels with units, and a title.", "output": None, "audio": "step-06.mp3"},
            {"line": ln("plt.show()"), "say": "show finishes the chart. Look at it: one point, at hour twelve, is above the red line. The door was probably left open.", "output": None, "audio": "step-07.mp3"},
            {"line": ln("high ="), "say": "A mask, as in lesson 4.5, keeps the rows above eight. The chart showed the problem; the table gives the exact record.", "output": None, "audio": "step-08.mp3", "vars": {"high": "a DataFrame, 1 row x 2 columns"}},
            {"line": ln("print(\"Readings"), "say": "Twelve readings.", "output": "Readings: 12", "audio": "step-09.mp3"},
            {"line": ln("print(\"Above"), "say": "One of them above eight degrees.", "output": "Above 8 °C: 1", "audio": "step-10.mp3"},
            {"line": ln("print(high)"), "say": "Hour twelve, nine point four degrees. That excursion goes into the report exactly as measured.", "output": HIGH, "audio": "step-11.mp3"},
        ],
        "keyTerms": [
            {"term": "import matplotlib.pyplot as plt", "meaning": "Matplotlib's plotting commands, under the short name plt."},
            {"term": "plt.plot(x, y)", "meaning": "A point at each (x, y) pair, joined by lines in order."},
            {"term": "marker=\"o\", color=\"red\", linestyle=\"--\"", "meaning": "Circles on the points, the line's colour, a dashed line."},
            {"term": "plt.axhline(8)", "meaning": "A horizontal line across the chart at y = 8: a limit."},
            {"term": "plt.xlabel() / plt.ylabel() / plt.title()", "meaning": "Names for the axes and the chart."},
            {"term": "plt.show()", "meaning": "The chart is finished: show it."},
        ],
    },
    "errors": {
        "intro": "Two errors you will meet in your first charts. Both are ValueErrors raised inside plt.plot().",
        "examples": [
            {
                "title": "x and y of different lengths",
                "code": "import matplotlib.pyplot as plt\n\nmonths = [0, 3, 6, 9, 12]\nassay = [100.1, 99.6, 99.0, 98.7]\nplt.plot(months, assay)\nplt.show()",
                "output": "ValueError: x and y must have same first dimension, but have shapes (5,) and (4,)",
                "errorLine": 5,
                "md": "Five months but only four assay values. Every x needs its y. The shapes (5,) and (4,) are the two lengths; check them with `len(months)` and `len(assay)` and find the missing result.",
            },
            {
                "title": "A colour name Matplotlib does not know",
                "code": "import matplotlib.pyplot as plt\n\nmonths = [0, 3, 6, 9, 12]\nassay = [100.1, 99.6, 99.0, 98.7, 98.1]\nplt.plot(months, assay, color=\"grean\")\nplt.show()",
                "output": "ValueError: 'grean' is not a valid value for color: supported inputs are (r, g, b) and (r, g, b, a) 0-1 float tuples; '#rrggbb', '#rrggbbaa', '#rgb', '#rgba' strings; named color strings; string reprs of 0-1 floats for grayscale values; 'C0', 'C1', ... strings for colors of the color cycle; and pairs combining one of the above with an alpha value",
                "errorLine": 5,
                "md": "A spelling mistake: `\"green\"`. Colour names, marker codes and line styles are fixed words. A wrong marker gives a similar error: `marker=\"circle\"` raises `Unrecognized marker style 'circle'`; the circle is `\"o\"`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Plotting only y: `plt.plot(assay)`",
            "see": "No error, but the x axis runs 0, 1, 2, 3, 4 instead of the real months 0, 3, 6, 9, 12",
            "fix": "Always pass the x values first: `plt.plot(months, assay)`.",
        },
        {
            "mistake": "Forgetting the import",
            "see": "`NameError: name 'plt' is not defined`",
            "fix": "Start every chart program with `import matplotlib.pyplot as plt`.",
        },
        {
            "mistake": "Giving lines a `label=` but no `plt.legend()`",
            "see": "No error, but two coloured lines and no way to tell which is which",
            "fix": "Call `plt.legend()` once, after the `plt.plot()` lines and before `plt.show()`.",
        },
        {
            "mistake": "Leaving out an out-of-limit reading so the chart looks clean",
            "see": "A neat chart that hides an excursion. In a QC record, that is data falsification",
            "fix": "Plot every measured value, draw the limit with `plt.axhline()`, and report what falls outside it.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Hardness during a compression run",
            "md": "Draw a **line plot** of `hardness` (y) against `samples` (x). Then print the number of samples and the last hardness. The chart must appear, and the output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": T1_SET + "\n" + T1_ASK + "\n",
            "hints": [
                "x first, then y: plt.plot(samples, hardness), then plt.show().",
                "len(samples) gives the count; hardness[-1] is the last value.",
            ],
            "solution": T1_SOL,
            "solutionNote": "Hardness drifts down from 7.4 to 6.3 kN through the run. A steady trend like that is easy to miss in a table and obvious on a chart: worth checking the press before the next run.",
            "check": {"type": "exactOutput", "mustContain": ["plt.plot("], "plot": True},
        },
        {
            "id": "t2",
            "title": "A drying curve with markers",
            "md": "Plot `moisture` against `minutes` with **circle markers** and a **dashed line**, and label the axes `Minutes` and `Moisture (%)`. Then print the final moisture. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": T2_SET + "\n" + T2_ASK + "\n",
            "hints": [
                "plt.plot(minutes, moisture, marker=\"o\", linestyle=\"--\")",
                "plt.xlabel(\"Minutes\") and plt.ylabel(\"Moisture (%)\"), then plt.show(). moisture[-1] is the final value.",
            ],
            "solution": T2_SOL,
            "check": {"type": "exactOutput", "mustContain": ["marker=\"o\"", "linestyle=\"--\"", "plt.xlabel("], "plot": True},
        },
        {
            "id": "t3",
            "title": "Two drying temperatures",
            "md": "Plot **both** drying curves on one chart. Give them the labels `50 °C` and `60 °C` and add a **legend**. Then print the two final moisture values. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": T3_SET + "\n" + T3_ASK + "\n",
            "hints": [
                "Two plt.plot() calls before plt.show(), each with its own label=\"...\".",
                "plt.legend() draws the key. dry_50[-1] and dry_60[-1] are the final values.",
            ],
            "solution": T3_SOL,
            "solutionNote": "At 60 °C the granules reach 2% moisture after about 30 minutes; at 50 °C it takes about 40. Whether the faster drying is acceptable depends on whether the drug is stable at 60 °C.",
            "check": {"type": "exactOutput", "mustContain": ["label=", "plt.legend()"], "plot": True},
        },
        {
            "id": "t4",
            "title": "Spot the excursion",
            "md": "Plot `temp` against `hours` with circle markers and a **limit line at 8** drawn with `plt.axhline()`. Then use a loop to **count the readings above 8**. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": T4_SET + "\n" + T4_ASK + "\n",
            "hints": [
                "plt.axhline(8, color=\"red\", linestyle=\"--\") draws the limit.",
                "Start with count = 0; for each t in temp, if t > 8, add 1. Then print(\"Readings above 8:\", count).",
            ],
            "solution": T4_SOL,
            "solutionNote": "Two readings in a row above 8 °C: the shipment was warm for at least four hours. It is reported to QA exactly as recorded; whether the vaccine can still be used is decided from its stability data, never by editing the log.",
            "check": {"type": "exactOutput", "mustContain": ["axhline(8"], "plot": True},
        },
    ],
    "quiz": [
        {
            "q": "In `plt.plot(months, assay)`, what does `months` give?",
            "options": ["The y values, up the side", "The x values, along the bottom", "The title", "The colour of the line"],
            "answer": 1,
            "why": "The first list is x and the second is y. Each pair becomes one point.",
        },
        {
            "q": "What does `plt.plot([0, 3, 6], [100.1, 99.6])` do?",
            "options": ["Draws two points", "Draws three points with the last y as 0", "Raises a ValueError: x and y must have same first dimension", "Draws nothing and prints nothing"],
            "answer": 2,
            "why": "Three x values but two y values. Every x needs its y.",
            "code": True,
        },
        {
            "q": "Which draws circles on the points with a dashed line?",
            "options": ["plt.plot(x, y, marker=\"--\", linestyle=\"o\")", "plt.plot(x, y, marker=\"o\", linestyle=\"--\")", "plt.plot(x, y, style=\"circle dashed\")", "plt.plot(x, y, \"circle\")"],
            "answer": 1,
            "why": "marker sets the point symbol (\"o\" is a circle) and linestyle the line (\"--\" is dashed).",
            "code": True,
        },
        {
            "q": "Two lines have `label=` set, but the chart shows no key. What is missing?",
            "options": ["plt.title()", "plt.show()", "plt.legend()", "plt.axhline()"],
            "answer": 2,
            "why": "label= only names the line; plt.legend() draws the key that shows the names.",
        },
        {
            "q": "What does `plt.axhline(95)` draw?",
            "options": ["A vertical line at x = 95", "A horizontal line across the chart at y = 95", "A point at (95, 95)", "95 lines"],
            "answer": 1,
            "why": "axhline is a horizontal line at a y value, used for limits. axvline is vertical.",
        },
        {
            "q": "A fridge reading of 9.4 °C is above the 8 °C limit. What should the chart in the QC record show?",
            "options": ["Leave the point out so the chart looks normal", "Change it to 8.0", "Show it exactly as measured, with the limit line, and report it", "Average it with its neighbours"],
            "answer": 2,
            "why": "A record chart must show every measured value. Hiding or changing an excursion is data falsification.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "What is Matplotlib? How is pyplot imported?",
                "marks": 2,
                "md": "**Matplotlib** is a Python library for drawing charts and graphs: line plots, bar charts, histograms, scatter plots and more. Its `pyplot` module has the plotting commands and is imported as:\n\n```python\nimport matplotlib.pyplot as plt\n```",
            },
            {
                "q": "What is a line plot? Write the code to draw one.",
                "marks": 2,
                "md": "A **line plot** shows how one quantity changes with another, usually time. Each (x, y) pair is a point and the points are joined by straight lines in order.\n\n```python\nimport matplotlib.pyplot as plt\nmonths = [0, 3, 6, 9, 12]\nassay = [100.1, 99.6, 99.0, 98.7, 98.1]\nplt.plot(months, assay)\nplt.show()\n```",
            },
            {
                "q": "Name three keyword arguments of plt.plot() that change the look of a line.",
                "marks": 2,
                "md": "- `marker` — the symbol at each point, e.g. `\"o\"` circle, `\"s\"` square.\n- `color` — the colour of the line, e.g. `\"red\"`.\n- `linestyle` — e.g. `\"-\"` solid, `\"--\"` dashed, `\":\"` dotted.\n\nAlso `label` (the name shown in the legend) and `linewidth`.",
            },
        ],
        "long": [
            {
                "q": "Explain how to draw a line plot in Matplotlib. Describe the functions used to style it, label it and show several lines.",
                "marks": 5,
                "md": "1. **Import** — `import matplotlib.pyplot as plt`.\n2. **Plot** — `plt.plot(x, y)` puts a point at each (x, y) pair and joins them in order. x and y must have the same length.\n3. **Style** — `marker=\"o\"`, `color=\"green\"`, `linestyle=\"--\"`.\n4. **Labels** — `plt.xlabel()`, `plt.ylabel()` and `plt.title()` name the axes (with units) and the chart.\n5. **Several lines** — call `plt.plot()` once per line before `plt.show()`; give each a `label=` and call `plt.legend()`.\n6. **Reference lines** — `plt.axhline(y)` for a horizontal limit, `plt.axvline(x)` for a vertical mark.\n7. **Show** — `plt.show()` displays the finished chart.\n\n**Use in pharmacy**: stability trends (assay against time), temperature logs, drying curves and process trends, compared with their limits.",
            },
            {
                "q": "Write a Python program to plot the assay of a product stored at 25 °C and at 40 °C over 0, 1, 2, 3 and 6 months on one chart, with axis labels, a legend and a line at the 95% limit.",
                "marks": 5,
                "md": "```python\nimport matplotlib.pyplot as plt\n\nmonths = [0, 1, 2, 3, 6]\na25 = [100.1, 99.9, 99.8, 99.6, 99.2]\na40 = [100.1, 99.0, 98.1, 97.2, 94.6]\n\nplt.plot(months, a25, marker=\"o\", label=\"25 °C / 60% RH\")\nplt.plot(months, a40, marker=\"s\", label=\"40 °C / 75% RH\")\nplt.axhline(95, color=\"red\", linestyle=\"--\")\nplt.xlabel(\"Month\")\nplt.ylabel(\"Assay (%)\")\nplt.title(\"Stability study\")\nplt.legend()\nplt.show()\n```\n\n**How it works**: each `plt.plot()` adds one line with its own marker and label; `axhline` draws the 95% limit; the labels and legend make the chart readable. The 40 °C line falls below the limit at 6 months, while the 25 °C line stays near 100%.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 5.1 · Line plots",
        "children": [
            {"label": "plt.plot(x, y)", "children": [{"label": "import matplotlib.pyplot as plt"}, {"label": "Same length x and y"}, {"label": "plt.show()"}]},
            {"label": "Style", "children": [{"label": "marker=\"o\""}, {"label": "color=\"green\""}, {"label": "linestyle=\"--\""}]},
            {"label": "Labels", "children": [{"label": "xlabel / ylabel"}, {"label": "title"}, {"label": "Units on axes"}]},
            {"label": "Several lines", "children": [{"label": "One plot() each"}, {"label": "label=\"...\""}, {"label": "plt.legend()"}]},
            {"label": "Limits", "children": [{"label": "plt.axhline(y)"}, {"label": "plt.axvline(x)"}, {"label": "Never hide a point"}]},
        ],
    },
    "summary": [
        "`import matplotlib.pyplot as plt`, then `plt.plot(x, y)` draws a line plot: a point at each (x, y) pair, joined in order; `plt.show()` shows it.",
        "x and y must have the same length; always pass the real x values, or Matplotlib numbers the points 0, 1, 2 ...",
        "`marker=\"o\"`, `color=\"green\"` and `linestyle=\"--\"` change the look; `plt.xlabel()`, `plt.ylabel()` and `plt.title()` name the axes and the chart.",
        "Several `plt.plot()` calls draw several lines on one chart; `label=` and `plt.legend()` say which is which.",
        "`plt.axhline(y)` draws a limit line. A QC chart shows every measured value, including the ones outside the limit.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["matplotlib line plot tutorial beginners", "matplotlib plt.plot marker linestyle"],
    },
    "animations": [
        {
            "id": "lineplot",
            "title": "From two lists to a line",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "pairs", "type": "card", "title": "months  ·  assay", "icon": "\U0001f4c8", "color": "slate", "mono": True,
                 "lines": ["x = 0    y = 100.1", "x = 3    y = 99.6", "x = 6    y = 99.0", "x = 9    y = 98.7", "x = 12   y = 98.1"],
                 "desktop": {"x": 40, "y": 24, "w": 320, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "pair", "type": "pill", "text": "1 · pair x[i] with y[i]", "color": "indigo",
                 "desktop": {"x": 400, "y": 44, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "point", "type": "pill", "text": "2 · one point per pair", "color": "amber",
                 "desktop": {"x": 400, "y": 104, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 236, "w": 328, "h": 30}},
                {"id": "join", "type": "pill", "text": "3 · join the points in order", "color": "emerald",
                 "desktop": {"x": 400, "y": 164, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 276, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "What plt.plot draws",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 324, "w": 328, "h": 264}},
            ],
            "steps": [
                {"say": "Two lists of the same length: the months of a stability study, and the assay measured at each.", "audio": "anim-lineplot-01.mp3",
                 "actions": [{"do": "show", "target": "pairs"}, {"do": "show", "target": "out"}, {"do": "scanLines", "target": "pairs"}]},
                {"say": "Step one. plot pairs the first x with the first y, the second with the second, and so on.", "audio": "anim-lineplot-02.mp3",
                 "actions": [{"do": "show", "target": "pair"}, {"do": "pulse", "target": "pair"}, {"do": "highlightLine", "target": "pairs", "line": 0}]},
                {"say": "Step two. Each pair becomes a point: across to the x value, up to the y value.", "audio": "anim-lineplot-03.mp3",
                 "actions": [{"do": "show", "target": "point"}, {"do": "pulse", "target": "point"}, {"do": "appendOutput", "target": "out", "text": "point at (0, 100.1)"}, {"do": "appendOutput", "target": "out", "text": "point at (3, 99.6)  ·  (6, 99.0)  ·  (9, 98.7)  ·  (12, 98.1)"}]},
                {"say": "Step three. The points are joined by straight lines, in the order of the lists.", "audio": "anim-lineplot-04.mp3",
                 "actions": [{"do": "show", "target": "join"}, {"do": "pulse", "target": "join"}, {"do": "appendOutput", "target": "out", "text": "(0, 100.1) → (3, 99.6) → (6, 99.0) → (9, 98.7) → (12, 98.1)"}]},
                {"say": "The line slopes gently down. About two percent lost in a year: the trend you could not see in a row of numbers.", "audio": "anim-lineplot-05.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "plt.plot(months, assay)  →  a line that falls slowly"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "5-1", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
