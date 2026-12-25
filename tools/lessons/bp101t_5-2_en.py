"""Lesson 5.2 (English). Run to write content/bp101t/5-2/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of matplotlib 3.5.2 and pandas 1.5.3 in Champ Lab (Pyodide 0.25.1). Champ Lab
# shows one chart per run, so every program draws one chart and also prints its key numbers.
# The chart images in media/bp101t/5-2/charts/ were drawn by these same programs in Champ Lab.
CHARTS = "media/bp101t/5-2/charts"


def img(name, alt):
    return "![" + alt + "](" + CHARTS + "/" + name + ".png)"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


WEIGHTS = '''weights = [248.2, 251.5, 249.8, 252.3, 247.1, 250.6, 253.9, 249.0, 246.5, 251.1,
           250.2, 248.7, 255.4, 249.5, 252.8, 250.9, 244.8, 251.7, 249.9, 250.4]
'''
LINE_B = "line_b = [84, 79, 88, 82, 85, 80, 83, 86, 81, 70]\n"

S1 = '''import matplotlib.pyplot as plt

# Twenty tablets of one batch, weighed one by one (mg)
''' + WEIGHTS + '''
plt.hist(weights, bins=range(244, 258, 2), edgecolor="black")
plt.xlabel("Weight (mg)")
plt.ylabel("Number of tablets")
plt.show()

print("Tablets:", len(weights))
print("Lightest:", min(weights), "Heaviest:", max(weights))
'''
S2 = '''import matplotlib.pyplot as plt
import pandas as pd

# Hardness (kN) and disintegration time (min) of 12 batches
batches = pd.DataFrame({
    "hardness": [4.1, 4.8, 5.2, 5.5, 6.0, 6.3, 6.8, 7.1, 7.5, 8.0, 8.4, 9.0],
    "dt": [3.2, 4.0, 4.1, 5.0, 5.4, 5.2, 6.3, 6.9, 7.0, 8.1, 8.8, 9.6],
})

plt.scatter(batches["hardness"], batches["dt"])
plt.xlabel("Hardness (kN)")
plt.ylabel("Disintegration time (min)")
plt.show()

print("Correlation:", round(batches["hardness"].corr(batches["dt"]), 2))
'''
S3 = '''import matplotlib.pyplot as plt
import statistics

# Dissolution (%) at 30 minutes: 10 tablets from each production line
line_a = [88, 91, 85, 90, 87, 92, 89, 86, 90, 88]
''' + LINE_B + '''
plt.boxplot([line_a, line_b], tick_labels=["Line A", "Line B"])
plt.ylabel("Dissolved at 30 min (%)")
plt.show()

print("Median A:", statistics.median(line_a))
print("Median B:", statistics.median(line_b))
'''
S4 = '''import matplotlib.pyplot as plt
import statistics

''' + LINE_B + '''q1, q2, q3 = statistics.quantiles(line_b, n=4, method="inclusive")
iqr = q3 - q1
low = q1 - 1.5 * iqr
high = q3 + 1.5 * iqr

plt.boxplot(line_b)
plt.ylabel("Dissolved at 30 min (%)")
plt.show()

print("Q1:", q1, "Median:", q2, "Q3:", q3)
print("Fences:", low, "to", high)
for x in line_b:
    if x < low or x > high:
        print("Outlier:", x)
'''

C_HIST, O_HIST = py(S1), out("Tablets: 20\nLightest: 244.8 Heaviest: 255.4")
C_SCAT, O_SCAT = py(S2), out("Correlation: 0.99")
C_BOX, O_BOX = py(S3), out("Median A: 88.5\nMedian B: 82.5")
C_OUT, O_OUT = py(S4), out("Q1: 80.25 Median: 82.5 Q3: 84.75\nFences: 73.5 to 91.5\nOutlier: 70")

I_HIST = img("s1", "Histogram of 20 tablet weights: six bars from 244 to 256 mg, tallest at 248 to 252 mg")
I_SCAT = img("s2", "Scatter plot: 12 points rising from left to right, harder tablets taking longer to disintegrate")
I_BOX = img("s3", "Two box plots side by side: Line A's box is higher and narrower; Line B has a lone point at 70")
I_OUT = img("s4", "One box plot of Line B, with the point at 70 drawn as a circle below the lower whisker")

TABLE = """| Question | Chart | Matplotlib |
|---|---|---|
| How does a value change over time? | Line plot | `plt.plot(x, y)` |
| How are the values of one measurement spread? | Histogram | `plt.hist(values, bins=...)` |
| Do two measurements move together? | Scatter plot | `plt.scatter(x, y)` |
| How do groups compare, and are there outliers? | Box plot | `plt.boxplot([a, b], tick_labels=[...])` |"""

WALK = '''import matplotlib.pyplot as plt

# Weight variation test: 20 tablets weighed one by one (mg)
''' + WEIGHTS + '''avg = sum(weights) / len(weights)
low = avg * 0.95
high = avg * 1.05

plt.hist(weights, bins=range(244, 258, 2), edgecolor="black")
plt.axvline(low, color="red", linestyle="--")
plt.axvline(high, color="red", linestyle="--")
plt.xlabel("Weight (mg)")
plt.ylabel("Number of tablets")
plt.title("Weight variation, 20 tablets")
plt.show()

outside = 0
for w in weights:
    if w < low or w > high:
        outside = outside + 1
print("Average:", round(avg, 1), "mg")
print("Limits:", round(low, 1), "to", round(high, 1), "mg")
print("Outside the limits:", outside)
'''
WALK_OUT = "Average: 250.2 mg\nLimits: 237.7 to 262.7 mg\nOutside the limits: 0"


def ln(start):
    """1-based number of the walkthrough line that starts with `start`."""
    for n, line in enumerate(WALK.split("\n"), 1):
        if line.startswith(start):
            return n
    raise KeyError(start)


IMPORT = "import matplotlib.pyplot as plt\n"

T1_SET = IMPORT + '''
# Fill weight (mg) of 20 capsules from one batch
fill = [301.2, 296.8, 303.5, 299.1, 305.0, 297.4, 300.6, 302.2, 298.3, 294.9,
        300.1, 304.1, 299.7, 301.8, 296.2, 302.9, 300.4, 298.8, 303.1, 299.5]
'''
T1_ASK = "# Histogram with 6 bins and black edges; then print the lightest and heaviest"
T1_SOL = (T1_SET + "\n" + T1_ASK + "\nplt.hist(fill, bins=6, edgecolor=\"black\")\nplt.xlabel(\"Fill weight (mg)\")\n"
          "plt.ylabel(\"Number of capsules\")\nplt.show()\n\nprint(\"Lightest:\", min(fill))\nprint(\"Heaviest:\", max(fill))\n")
T1_OUT = "Lightest: 294.9\nHeaviest: 305.0"

T2_SET = IMPORT + '''import pandas as pd

# Hardness (kN) and friability (% weight lost) of 8 trial batches
trials = pd.DataFrame({
    "hardness": [4.0, 4.5, 5.1, 5.6, 6.2, 6.8, 7.3, 7.9],
    "friability": [0.95, 0.82, 0.70, 0.61, 0.50, 0.43, 0.35, 0.30],
})
'''
T2_ASK = "# Scatter plot of friability against hardness; then print the correlation"
T2_SOL = (T2_SET + "\n" + T2_ASK + "\nplt.scatter(trials[\"hardness\"], trials[\"friability\"])\n"
          "plt.xlabel(\"Hardness (kN)\")\nplt.ylabel(\"Friability (%)\")\nplt.show()\n\n"
          "print(\"Correlation:\", round(trials[\"hardness\"].corr(trials[\"friability\"]), 2))\n")
T2_OUT = "Correlation: -0.99"

T3_SET = IMPORT + '''import statistics

# Assay (%) of 8 tablets made with the API from each of three suppliers
s1 = [99.1, 100.4, 98.7, 99.8, 100.9, 99.5, 100.2, 99.0]
s2 = [97.2, 101.8, 95.9, 103.1, 98.4, 102.5, 96.7, 100.6]
s3 = [99.6, 99.9, 100.1, 99.4, 100.3, 99.8, 100.0, 99.7]
'''
T3_ASK = "# Box plots of the three suppliers side by side; then print each median"
T3_SOL = (T3_SET + "\n" + T3_ASK + "\nplt.boxplot([s1, s2, s3], tick_labels=[\"S1\", \"S2\", \"S3\"])\n"
          "plt.ylabel(\"Assay (%)\")\nplt.show()\n\nprint(\"S1:\", statistics.median(s1))\n"
          "print(\"S2:\", statistics.median(s2))\nprint(\"S3:\", statistics.median(s3))\n")
T3_OUT = "S1: 99.65\nS2: 99.5\nS3: 99.85"

T4_SET = IMPORT + '''import statistics

# Volume (mL) of syrup in 12 bottles from the filling line
vol = [100.2, 99.8, 100.5, 100.1, 99.6, 100.3, 97.1, 100.0, 99.9, 100.4, 100.2, 99.7]
'''
T4_ASK = "# Box plot; then the fences (to 2 decimals) and each outlier"
T4_SOL = (T4_SET + "\n" + T4_ASK + "\nq1, q2, q3 = statistics.quantiles(vol, n=4, method=\"inclusive\")\n"
          "iqr = q3 - q1\nlow = q1 - 1.5 * iqr\nhigh = q3 + 1.5 * iqr\n\nplt.boxplot(vol)\nplt.ylabel(\"Volume (mL)\")\nplt.show()\n\n"
          "print(\"Fences:\", round(low, 2), \"to\", round(high, 2))\nfor v in vol:\n    if v < low or v > high:\n"
          "        print(\"Outlier:\", v)\n")
T4_OUT = "Fences: 99.1 to 100.9\nOutlier: 97.1"


L = {
    "id": "5-2",
    "course": "bp101t",
    "unit": "Unit V",
    "unitTitle": "Data Visualization with Matplotlib",
    "number": "5.2",
    "title": "Histograms, scatter and box plots",
    "minutes": 30,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "Twenty tablets, no timeline",
        "md": "The weight variation test weighs 20 tablets, one by one. There is no first or last tablet, so a line plot of them would be a meaningless zigzag. The question is different: **how are the weights spread?** Bunched tightly around the average, or scattered wide? Any strays?\n\nOther QC questions have their own shapes. Do harder tablets take longer to disintegrate — do two measurements **move together**? Does line B make more variable tablets than line A — how do **groups compare**?\n\nEach shape of question has its chart. A **histogram** shows a spread, a **scatter plot** shows a relationship, and a **box plot** compares groups and flags outliers. This lesson draws all three, with the same `plt` you used in 5.1.",
    },
    "learn": [
        "How to show the spread of one measurement with a **histogram**: **plt.hist()** and its **bins**",
        "How to see whether two measurements move together with a **scatter plot**: **plt.scatter()** and the correlation",
        "How to compare groups with **box plots**: **plt.boxplot()**, the median and the quartiles",
        "How a box plot flags **outliers**, and which chart answers which question",
    ],
    "explanation": [
        {
            "heading": "How values are spread: plt.hist()",
            "md": "A **histogram** cuts the range of values into equal slices, called **bins**, counts the values in each bin, and draws one bar per bin.\n\n" + C_HIST + "\n" + O_HIST + "\n" + I_HIST + "\n\n`bins=range(244, 258, 2)` gives the bin edges 244, 246, ... 256: six bins, 2 mg wide. The first bar counts the tablets from 244 up to 246 mg, and so on. `edgecolor=\"black\"` outlines each bar so they don't run together.\n\nThe shape is the message: a hill in the middle, at 248 to 252 mg, with fewer tablets at each side. Most tablets are close to the average, and the lightest and heaviest are only about 5 mg either side. That is a well-controlled compression run.\n\n`bins` can also be a number: `bins=6` makes six equal bins between the smallest and largest value. Too few bins hide the shape; too many leave gaps, because each bin catches only one or two values. For 20 to 50 values, 5 to 8 bins usually work.",
            "callout": {
                "type": "definition",
                "title": "Histogram",
                "md": "A **histogram** shows how the values of one measurement are spread. The x axis is the measurement, cut into **bins**; the height of each bar is how many values fall in that bin. `plt.hist(values, bins=...)` draws it.",
            },
        },
        {
            "heading": "Do two measurements move together? plt.scatter()",
            "md": "A **scatter plot** puts one dot per item, at its x and y, and does **not** join them. Here each dot is a batch.\n\n" + C_SCAT + "\n" + O_SCAT + "\n" + I_SCAT + "\n\nThe dots rise from left to right: the harder the tablets were pressed, the longer they took to disintegrate. The **correlation**, from pandas' `.corr()`, puts a number on it, from −1 to +1. Near +1 means the two rise together almost in a straight line, near −1 means one falls as the other rises, and near 0 means no straight-line relationship.\n\n0.99 is very strong. It is also a trade-off the formulator has to manage: pressing harder makes tablets that survive packing and transport, but every batch here must still disintegrate within the 15-minute limit for uncoated tablets.\n\nWhy no line? These are 12 separate batches, not one thing measured over time. Joining them would invent a path that never happened.",
            "callout": {
                "type": "warning",
                "title": "Correlation is not cause",
                "md": "A scatter plot shows that two things move together, not why. Here the cause is physical and well known. But if a plot showed that batches made on Mondays have lower assay, the day itself is not the cause; something that happens on Mondays is, and that needs investigating.",
            },
        },
        {
            "heading": "Comparing groups: plt.boxplot()",
            "md": "A **box plot** sums up a whole group of values in one small picture, so several groups fit side by side.\n\n" + C_BOX + "\n" + O_BOX + "\n" + I_BOX + "\n\n`plt.boxplot()` takes a **list of lists**, one box per group, and `tick_labels=` names them. Read each box from the middle out:\n\n- The **orange line inside the box** is the **median**, the middle value. Python's built-in `statistics` module gives the same number: `statistics.median()`.\n- The **box** runs from the first **quartile** (Q1) to the third (Q3), so it holds the middle half of the values. A tall box means a wide spread.\n- The **whiskers** reach out to the lowest and highest values that are not outliers.\n- A lone **circle** is an **outlier**.\n\nLine A's median, 88.5%, is higher than line B's, 82.5%, and its box is narrower: line A makes more consistent tablets. Line B also has one tablet far below the rest, at 70.",
            "callout": {
                "type": "definition",
                "title": "Median and quartiles",
                "md": "Sort the values. The **median** is the middle one (half the values are below it). **Q1** has a quarter of the values below it, **Q3** three quarters. The **interquartile range**, IQR = Q3 − Q1, is the width of the box: the spread of the middle half.",
            },
        },
        {
            "heading": "How a box plot finds outliers",
            "md": "Matplotlib does not guess which points are outliers. It uses a fixed rule, and you can work it out yourself.\n\n" + C_OUT + "\n" + O_OUT + "\n" + I_OUT + "\n\n`statistics.quantiles(line_b, n=4, method=\"inclusive\")` cuts the sorted values into four quarters and returns the three cut points: Q1, the median and Q3. `method=\"inclusive\"` is the same method Matplotlib uses.\n\nThe box is 84.75 − 80.25 = 4.5 wide. The **fences** are 1.5 box-widths beyond each end of the box: 80.25 − 6.75 = 73.5 and 84.75 + 6.75 = 91.5. Any value outside the fences is drawn as a circle. 70 is below 73.5, so it is an outlier; 79, the next lowest, is inside, so the lower whisker stops there.",
            "callout": {
                "type": "warning",
                "title": "An outlier is a result",
                "md": "A box plot marks a value as unusual; it does not make it wrong. In QC, a tablet that dissolved only 70% is investigated: was it a test error, or a real defect? It is never deleted because it spoils the chart, and the batch is never retested until it passes. Throwing away or retesting results until they look good is called *testing into compliance*, and it is a serious GMP violation.",
            },
        },
        {
            "heading": "Which chart for which question",
            "md": "Pick the chart by the question you are asking, not by what looks impressive.\n\n" + TABLE + "\n\nA chart can only answer the question it was built for. A line plot of 20 tablet weights invents an order that doesn't exist. A histogram of a stability study hides the time. A scatter plot of three groups can't show their spread as clearly as box plots.\n\nIn Champ Lab, each run shows one chart: the last one drawn. Put each chart in its own program, or run them one at a time. (Lesson 5.3 shows how to put several charts in one figure.)",
            "callout": {
                "type": "tip",
                "title": "Ask the question first",
                "md": "Before you write `plt.`, say the question in words: *how are the weights spread?* — histogram. *Does hardness affect disintegration?* — scatter. *Is line B worse than line A?* — box plots side by side.",
            },
        },
    ],
    "walkthrough": {
        "intro": "The weight variation test of the pharmacopoeia, as a chart. Twenty tablets of 250 mg or more may differ from their average weight by at most 5%. This program draws their weights as a histogram with the two limits, and counts any tablet outside them.",
        "filename": "weight_variation.py",
        "code": WALK,
        "output": WALK_OUT,
        "plot": {"src": CHARTS + "/walk.png", "alt": "Histogram of the 20 tablet weights between 244 and 256 mg, with red dashed limit lines far out at 237.7 and 262.7 mg", "step": 6},
        "steps": [
            {"line": None, "say": "This program runs the weight variation test on twenty tablets and draws it.", "output": None, "audio": "step-01.mp3"},
            {"line": ln("weights ="), "say": "The twenty weights, in milligrams, in the order they were weighed. The list continues on the next line.", "output": None, "audio": "step-02.mp3", "vars": {"weights": "a list of 20 weights"}},
            {"line": ln("avg ="), "say": "The average weight: the sum divided by the count. The long tail of nines is how a computer stores decimals; round() tidies it when we print.", "output": None, "audio": "step-03.mp3", "vars": {"avg": "250.21499999999992"}},
            {"line": ln("low ="), "say": "The limits are five percent either side of the average: ninety five and a hundred and five percent of it.", "output": None, "audio": "step-04.mp3", "vars": {"low": "237.70424999999992", "high": "262.72574999999995"}},
            {"line": ln("plt.hist("), "say": "A histogram, with bins two milligrams wide from two hundred forty four to two hundred fifty six, and black edges on the bars.", "output": None, "audio": "step-05.mp3"},
            {"line": ln("plt.axvline(low"), "say": "axvline draws vertical lines: the lower and upper limits, in red.", "output": None, "audio": "step-06.mp3"},
            {"line": ln("plt.show()"), "say": "The chart. Every bar sits well inside the two red lines. The spread is about eleven milligrams; the limits allow twenty five.", "output": None, "audio": "step-07.mp3"},
            {"line": ln("for w in"), "say": "The loop checks each weight against both limits and counts the ones outside.", "output": None, "audio": "step-08.mp3", "vars": {"outside": "0"}},
            {"line": ln("print(\"Average"), "say": "The average, two hundred fifty point two milligrams.", "output": "Average: 250.2 mg", "audio": "step-09.mp3"},
            {"line": ln("print(\"Limits"), "say": "The limits, two thirty seven point seven to two sixty two point seven.", "output": "Limits: 237.7 to 262.7 mg", "audio": "step-10.mp3"},
            {"line": ln("print(\"Outside"), "say": "None outside. The chart and the count agree: this batch passes this part of the test.", "output": "Outside the limits: 0", "audio": "step-11.mp3"},
        ],
        "keyTerms": [
            {"term": "plt.hist(values, bins=...)", "meaning": "A histogram: bars counting the values in each bin."},
            {"term": "bins=range(244, 258, 2)", "meaning": "Bin edges 244, 246 ... 256; bins=6 would make six equal bins."},
            {"term": "edgecolor=\"black\"", "meaning": "An outline round each bar."},
            {"term": "plt.axvline(x)", "meaning": "A vertical line across the chart at x: a limit."},
            {"term": "plt.scatter(x, y)", "meaning": "One unjoined dot per item: do two measurements move together?"},
            {"term": "plt.boxplot([a, b], tick_labels=[...])", "meaning": "One box per group: median, quartiles, whiskers and outliers."},
        ],
    },
    "errors": {
        "intro": "Both errors come from a mismatch between what you give the chart and what it needs.",
        "examples": [
            {
                "title": "x and y of different sizes in a scatter plot",
                "code": "import matplotlib.pyplot as plt\n\nhardness = [4.1, 4.8, 5.2, 5.5]\ndt = [3.2, 4.0, 4.1]\nplt.scatter(hardness, dt)\nplt.show()",
                "output": "ValueError: x and y must be the same size",
                "errorLine": 5,
                "md": "Four hardness values but three disintegration times: one batch has no y. Like `plt.plot()`, `plt.scatter()` needs one y for every x. Count both lists with `len()` and find the missing result.",
            },
            {
                "title": "More boxes than labels",
                "code": "import matplotlib.pyplot as plt\n\nline_a = [88, 91, 85, 90]\nline_b = [84, 79, 88, 82]\nplt.boxplot([line_a, line_b], tick_labels=[\"Line A\"])\nplt.show()",
                "output": "ValueError: Dimensions of labels and X must be compatible",
                "errorLine": 5,
                "md": "Two groups, so two boxes, but only one label. `tick_labels=` needs exactly one name per group, in the same order: `tick_labels=[\"Line A\", \"Line B\"]`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Drawing a line plot of measurements that have no order",
            "see": "No error, but a zigzag joining tablet 1 to tablet 2 to tablet 3, which means nothing",
            "fix": "For the spread of one measurement use `plt.hist()`; for two measurements per item, `plt.scatter()`.",
        },
        {
            "mistake": "Passing two separate lists to boxplot: `plt.boxplot(line_a, line_b)`",
            "see": "No error, but only one box, for line_a, with a notch cut in it: the second list was taken as a setting (notch=), not as a group",
            "fix": "Put the groups in one list: `plt.boxplot([line_a, line_b], tick_labels=[\"A\", \"B\"])`.",
        },
        {
            "mistake": "Reading the line in the box as the mean",
            "see": "No error, but the wrong number in a report",
            "fix": "The line is the **median**. Use `statistics.median()` to report it, and `sum()/len()` if you need the mean.",
        },
        {
            "mistake": "Deleting or retesting an outlier until the chart looks clean",
            "see": "A neat box plot and a falsified record: testing into compliance",
            "fix": "Keep every result. Investigate the outlier and record what you found.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Spread of capsule fill weights",
            "md": "Draw a **histogram** of `fill` with **6 bins** and **black edges**. Then print the lightest and heaviest fill weights. The chart must appear, and the output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": T1_SET + "\n" + T1_ASK + "\n",
            "hints": [
                "plt.hist(fill, bins=6, edgecolor=\"black\"), then plt.show().",
                "min(fill) and max(fill) give the lightest and heaviest.",
            ],
            "solution": T1_SOL,
            "solutionNote": "The fills spread from 294.9 to 305.0 mg, about 300 ± 5 mg. For capsules of 300 mg or more the pharmacopoeia allows ± 7.5% of the average, so this batch is comfortably inside.",
            "check": {"type": "exactOutput", "mustContain": ["plt.hist(", "bins=6"], "plot": True},
        },
        {
            "id": "t2",
            "title": "Harder tablets, less friable?",
            "md": "Draw a **scatter plot** of friability (y) against hardness (x), with axis labels. Then print their **correlation**, rounded to 2 decimals. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": T2_SET + "\n" + T2_ASK + "\n",
            "hints": [
                "plt.scatter(trials[\"hardness\"], trials[\"friability\"])",
                "round(trials[\"hardness\"].corr(trials[\"friability\"]), 2)",
            ],
            "solution": T2_SOL,
            "solutionNote": "A correlation of −0.99: as hardness goes up, friability goes down, almost in a straight line. The pharmacopoeia limit for friability is 1%; all eight trials pass, and the softest is closest to failing.",
            "check": {"type": "exactOutput", "mustContain": ["plt.scatter(", ".corr("], "plot": True},
        },
        {
            "id": "t3",
            "title": "Compare three API suppliers",
            "md": "Draw **box plots** of the three suppliers side by side, labelled `S1`, `S2` and `S3`. Then print the **median** of each. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": T3_SET + "\n" + T3_ASK + "\n",
            "hints": [
                "plt.boxplot([s1, s2, s3], tick_labels=[\"S1\", \"S2\", \"S3\"])",
                "statistics.median(s1), and the same for s2 and s3.",
            ],
            "solution": T3_SOL,
            "solutionNote": "The medians are almost the same, but the boxes are not: S2's box is several times taller. Its tablets swing from 95.9 to 103.1%. All are inside 95–105%, but S2 is the supplier to question. Medians alone would have hidden this.",
            "check": {"type": "exactOutput", "mustContain": ["plt.boxplot(", "labels="], "plot": True},
        },
        {
            "id": "t4",
            "title": "Find the under-filled bottle",
            "md": "Work out the quartiles with `statistics.quantiles()`, then the **fences** (1.5 × IQR beyond Q1 and Q3). Draw a **box plot** of `vol`, print the fences rounded to **2** decimals, and print each **outlier**. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": T4_SET + "\n" + T4_ASK + "\n",
            "hints": [
                "q1, q2, q3 = statistics.quantiles(vol, n=4, method=\"inclusive\"); iqr = q3 - q1",
                "low = q1 - 1.5 * iqr and high = q3 + 1.5 * iqr; loop over vol and print each v below low or above high.",
            ],
            "solution": T4_SOL,
            "solutionNote": "97.1 mL is far below the others. One under-filled bottle points at the filling nozzle; the line is checked and the result is recorded, not removed.",
            "check": {"type": "exactOutput", "mustContain": ["plt.boxplot(", "quantiles("], "plot": True},
        },
    ],
    "quiz": [
        {
            "q": "You weighed 20 tablets and want to see how the weights are spread. Which chart?",
            "options": ["Line plot", "Histogram", "Scatter plot", "Pie chart"],
            "answer": 1,
            "why": "A histogram counts how many values fall in each bin, which shows the spread of one measurement.",
        },
        {
            "q": "In a histogram, what does the height of a bar show?",
            "options": ["The value of one tablet", "How many values fall in that bin", "The average of the bin", "The order of measurement"],
            "answer": 1,
            "why": "Each bar counts the values between its two bin edges.",
        },
        {
            "q": "A scatter plot of hardness against disintegration time has a correlation of 0.99. What does that mean?",
            "options": ["Hardness causes 99% of disintegration", "The two rise together, almost in a straight line", "There is no relationship", "One rises as the other falls"],
            "answer": 1,
            "why": "Near +1 means a strong positive straight-line relationship. Correlation alone does not prove cause.",
        },
        {
            "q": "What is the line inside the box of a box plot?",
            "options": ["The mean", "The median", "The maximum", "The limit"],
            "answer": 1,
            "why": "The middle line is the median; the box runs from Q1 to Q3.",
        },
        {
            "q": "Q1 = 80 and Q3 = 84. Above which value is a point an outlier?",
            "options": ["84", "88", "90", "94"],
            "answer": 2,
            "why": "IQR = 4, so the upper fence is 84 + 1.5 × 4 = 90.",
        },
        {
            "q": "Which draws two box plots side by side?",
            "options": ["plt.boxplot(a, b)", "plt.boxplot([a, b], tick_labels=[\"A\", \"B\"])", "plt.box([a, b])", "plt.hist([a, b])"],
            "answer": 1,
            "why": "boxplot takes one list holding the groups; tick_labels names each box.",
            "code": True,
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "What is a histogram? Write the Matplotlib code to draw one.",
                "marks": 2,
                "md": "A **histogram** shows the distribution of one variable: the range is divided into **bins** and the height of each bar is the number of values in that bin.\n\n```python\nimport matplotlib.pyplot as plt\nplt.hist(weights, bins=6, edgecolor=\"black\")\nplt.show()\n```",
            },
            {
                "q": "What is a scatter plot? When is it used?",
                "marks": 2,
                "md": "A **scatter plot** draws one point for each item at (x, y), without joining them. It is used to see whether two variables are related, e.g. tablet hardness and disintegration time: `plt.scatter(x, y)`. The strength of a straight-line relationship is given by the **correlation coefficient**, from −1 to +1.",
            },
            {
                "q": "What does a box plot show?",
                "marks": 2,
                "md": "A **box plot** (box-and-whisker plot) shows the **median** (line in the box), the **first and third quartiles** (ends of the box), the **whiskers** (lowest and highest values that are not outliers) and **outliers** (points beyond 1.5 × IQR from the box). Drawn with `plt.boxplot()`, it is used to compare groups.",
            },
        ],
        "long": [
            {
                "q": "Explain histogram, scatter plot and box plot with suitable pharmaceutical examples and Matplotlib code.",
                "marks": 5,
                "md": "1. **Histogram** — the distribution of one variable. Example: weights of 20 tablets in the weight variation test. `plt.hist(weights, bins=6, edgecolor=\"black\")`. A narrow hill around the average shows a well-controlled process.\n2. **Scatter plot** — the relationship between two variables measured on the same items. Example: hardness and disintegration time of 12 batches. `plt.scatter(hardness, dt)`; the correlation `df[\"hardness\"].corr(df[\"dt\"])` measures its strength (−1 to +1). Correlation does not prove cause.\n3. **Box plot** — compares groups. Example: dissolution of tablets from two production lines. `plt.boxplot([line_a, line_b], tick_labels=[\"Line A\", \"Line B\"])`. The box spans Q1 to Q3 with the median inside; whiskers reach the extreme non-outlier values; points beyond Q1 − 1.5 × IQR or Q3 + 1.5 × IQR are outliers.\n\n**Choosing**: line plot for change over time, histogram for spread, scatter for relationships, box plot for comparing groups.",
            },
            {
                "q": "Write a Python program to draw a histogram of 20 tablet weights with the ±5% weight variation limits marked, and count the tablets outside the limits.",
                "marks": 5,
                "md": "```python\nimport matplotlib.pyplot as plt\n\nweights = [248.2, 251.5, 249.8, 252.3, 247.1, 250.6, 253.9, 249.0, 246.5, 251.1,\n           250.2, 248.7, 255.4, 249.5, 252.8, 250.9, 244.8, 251.7, 249.9, 250.4]\navg = sum(weights) / len(weights)\nlow = avg * 0.95\nhigh = avg * 1.05\n\nplt.hist(weights, bins=6, edgecolor=\"black\")\nplt.axvline(low, color=\"red\", linestyle=\"--\")\nplt.axvline(high, color=\"red\", linestyle=\"--\")\nplt.xlabel(\"Weight (mg)\")\nplt.ylabel(\"Number of tablets\")\nplt.show()\n\noutside = 0\nfor w in weights:\n    if w < low or w > high:\n        outside = outside + 1\nprint(\"Average:\", round(avg, 1), \"mg\")\nprint(\"Outside the limits:\", outside)\n```\n\n**How it works**: the average gives the ±5% limits; the histogram shows the spread with the limits as vertical lines; the loop counts tablets outside them.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 5.2 · Histograms, scatter and box plots",
        "children": [
            {"label": "Histogram", "children": [{"label": "plt.hist(values, bins)"}, {"label": "Bar = count per bin"}, {"label": "Shows the spread"}]},
            {"label": "Scatter", "children": [{"label": "plt.scatter(x, y)"}, {"label": "Dots, not joined"}, {"label": "Correlation −1 to +1"}]},
            {"label": "Box plot", "children": [{"label": "plt.boxplot([a, b], tick_labels)"}, {"label": "Median in the box"}, {"label": "Box = Q1 to Q3"}]},
            {"label": "Outliers", "children": [{"label": "Fences: 1.5 × IQR"}, {"label": "statistics.quantiles()"}, {"label": "Investigate, never delete"}]},
            {"label": "Which chart?", "children": [{"label": "Time → line"}, {"label": "Spread → histogram"}, {"label": "Groups → box plot"}]},
        ],
    },
    "summary": [
        "A **histogram**, `plt.hist(values, bins=...)`, shows how one measurement is spread: each bar counts the values in its bin.",
        "A **scatter plot**, `plt.scatter(x, y)`, shows whether two measurements move together; `.corr()` gives the correlation, from −1 to +1. Correlation is not cause.",
        "A **box plot**, `plt.boxplot([a, b], tick_labels=[...])`, compares groups: the median in the box, the box from Q1 to Q3, whiskers to the extreme normal values.",
        "Points more than 1.5 × IQR beyond the box are drawn as **outliers**. An outlier is investigated, never deleted or retested away.",
        "Choose the chart by the question: change over time → line, spread → histogram, relationship → scatter, groups → box plot.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["matplotlib histogram scatter boxplot tutorial", "how to read a box plot quartiles outliers"],
    },
    "animations": [
        {
            "id": "hist",
            "title": "From weights to bars",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "bins", "type": "card", "title": "bins=range(244, 258, 2)", "icon": "\U0001f4ca", "color": "slate", "mono": True,
                 "lines": ["244–246  ", "246–248  ", "248–250  ", "250–252  ", "252–254  ", "254–256  "],
                 "desktop": {"x": 40, "y": 24, "w": 320, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "cut", "type": "pill", "text": "1 · cut the range into bins", "color": "indigo",
                 "desktop": {"x": 400, "y": 44, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "count", "type": "pill", "text": "2 · count the weights in each bin", "color": "amber",
                 "desktop": {"x": 400, "y": 104, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 236, "w": 328, "h": 30}},
                {"id": "bar", "type": "pill", "text": "3 · bar height = the count", "color": "emerald",
                 "desktop": {"x": 400, "y": 164, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 276, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "The histogram, as text",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 324, "w": 328, "h": 264}},
            ],
            "steps": [
                {"say": "Twenty tablet weights, from two hundred forty four point eight to two hundred fifty five point four milligrams.", "audio": "anim-hist-01.mp3",
                 "actions": [{"do": "show", "target": "out"}, {"do": "appendOutput", "target": "out", "text": "248.2  251.5  249.8  252.3  247.1  250.6  253.9 ... 20 weights"}]},
                {"say": "Step one. The range is cut into equal slices, two milligrams wide. These are the bins.", "audio": "anim-hist-02.mp3",
                 "actions": [{"do": "show", "target": "bins"}, {"do": "show", "target": "cut"}, {"do": "pulse", "target": "cut"}, {"do": "scanLines", "target": "bins"}]},
                {"say": "Step two. Each weight is dropped into its bin. Two hundred forty eight point two goes in the bin from two forty eight to two fifty.", "audio": "anim-hist-03.mp3",
                 "actions": [{"do": "show", "target": "count"}, {"do": "pulse", "target": "count"}, {"do": "highlightLine", "target": "bins", "line": 2}]},
                {"say": "Step three. Each bin's count becomes the height of its bar.", "audio": "anim-hist-04.mp3",
                 "actions": [{"do": "show", "target": "bar"}, {"do": "pulse", "target": "bar"},
                             {"do": "appendOutput", "target": "out", "text": "244–246  █  1"}, {"do": "appendOutput", "target": "out", "text": "246–248  ██  2"},
                             {"do": "appendOutput", "target": "out", "text": "248–250  ██████  6"}, {"do": "appendOutput", "target": "out", "text": "250–252  ███████  7"},
                             {"do": "appendOutput", "target": "out", "text": "252–254  ███  3"}, {"do": "appendOutput", "target": "out", "text": "254–256  █  1"}]},
                {"say": "Tall in the middle, short at the edges: most tablets weigh close to the average. That shape is what the histogram is for.", "audio": "anim-hist-05.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "plt.hist(weights, bins=range(244, 258, 2))  →  a hill around 250 mg"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "5-2", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
