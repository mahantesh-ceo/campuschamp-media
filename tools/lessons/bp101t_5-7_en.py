"""Lesson 5.7 (English). Run to write content/bp101t/5-7/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of matplotlib 3.5.2 and NumPy 1.26 in Champ Lab (Pyodide 0.25.1). Champ Lab shows
# one figure per run. All data are illustrative. The trend lines are straight-line fits from np.polyfit;
# a real shelf-life estimate uses the statistical method of ICH Q1E (confidence limits), which this
# lesson only mentions. The chart images in media/bp101t/5-7/charts/ were drawn by these same programs.
CHARTS = "media/bp101t/5-7/charts"


def img(name, alt):
    return "![" + alt + "](" + CHARTS + "/" + name + ".png)"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


IMPORT = "import matplotlib.pyplot as plt\n"
STABILITY = '''
# Assay (% of label claim) of one batch in a stability study (the data from 5.1)
months = [0, 3, 6, 9, 12]
assay = [100.1, 99.6, 99.0, 98.7, 98.1]
'''

S1 = (IMPORT + STABILITY + '''
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(months, assay, marker="o")
ax1.set_title("Automatic axis: looks steep")
ax1.set_xlabel("Month")
ax1.set_ylabel("Assay (%)")

ax2.plot(months, assay, marker="o")
ax2.axhline(95, color="red", linestyle="--", label="Limit 95 %")
ax2.set_ylim(90, 102)
ax2.set_title("With the limit: well inside")
ax2.set_xlabel("Month")
ax2.legend()
plt.show()

print("Drop in 12 months:", round(assay[0] - assay[-1], 1), "%")
print("Room above the limit:", round(assay[-1] - 95, 1), "%")
''')
S2 = (IMPORT + "import numpy as np\n" + STABILITY + '''
slope, start = np.polyfit(months, assay, 1)    # the best straight line
future = np.array([0, 36])                      # draw it out to month 36

plt.plot(months, assay, "o", label="Measured")
plt.plot(future, slope * future + start, "--", label="Trend line")
plt.axhline(95, color="red", label="Limit 95 %")
plt.title("Stability trend")
plt.xlabel("Month")
plt.ylabel("Assay (%)")
plt.ylim(90, 102)
plt.legend()
plt.show()

print("Change per month:", round(slope, 2), "%")
print("Line reaches 95 % at month", round((95 - start) / slope, 1))
''')
S3 = (IMPORT + "import numpy as np\n" + '''
# 8 districts, one monsoon month (illustrative data)
paracetamol = [120, 180, 260, 310, 150, 400, 220, 350]   # strips sold (hundreds)
dengue = [14, 25, 30, 44, 15, 52, 31, 40]                # dengue cases reported

plt.scatter(paracetamol, dengue)
plt.title("Paracetamol sales and dengue cases")
plt.xlabel("Paracetamol strips sold (hundreds)")
plt.ylabel("Dengue cases")
plt.show()

r = np.corrcoef(paracetamol, dengue)[0, 1]
print("r:", round(r, 2))
''')
S4 = (IMPORT + "import numpy as np\n" + '''
# Fall in pain score (0 to 10) after a week, 6 patients per drug (illustrative data)
drug_a = np.array([3, 5, 2, 4, 6, 4])
drug_b = np.array([5, 3, 6, 4, 5, 4])

means = [drug_a.mean(), drug_b.mean()]
sds = [drug_a.std(ddof=1), drug_b.std(ddof=1)]

plt.bar(["Drug A", "Drug B"], means, yerr=sds, capsize=8)
plt.title("Mean fall in pain score ± SD, n = 6 each")
plt.ylabel("Fall in pain score")
plt.show()

print("Drug A: mean", means[0], "SD", round(sds[0], 1))
print("Drug B: mean", means[1], "SD", round(sds[1], 1))
print("Difference:", means[1] - means[0])
''')
S5 = (IMPORT + '''
# A one-year trial, 1000 patients per group (illustrative data)
placebo = 20 / 1000 * 100     # % who had a heart attack
drug = 10 / 1000 * 100

bars = plt.bar(["Placebo", "Drug"], [placebo, drug])
plt.bar_label(bars, fmt="%.1f %%")
plt.title("Heart attacks in one year")
plt.ylabel("Patients (%)")
plt.ylim(0, 2.5)          # the axis starts at 0
plt.show()

relative = (placebo - drug) / placebo * 100
absolute = placebo - drug
print("Relative risk reduction:", round(relative), "%")
print("Absolute risk reduction:", round(absolute, 1), "percentage points")
print("Treat", round(100 / absolute), "patients for a year to prevent 1 heart attack")
''')

C_AXES, O_AXES = py(S1), out("Drop in 12 months: 2.0 %\nRoom above the limit: 3.1 %")
C_TREND, O_TREND = py(S2), out("Change per month: -0.16 %\nLine reaches 95 % at month 31.1")
C_CORR, O_CORR = py(S3), out("r: 0.97")
C_SPREAD, O_SPREAD = py(S4), out("Drug A: mean 4.0 SD 1.4\nDrug B: mean 4.5 SD 1.0\nDifference: 0.5")
C_RISK, O_RISK = py(S5), out("Relative risk reduction: 50 %\nAbsolute risk reduction: 1.0 percentage points\nTreat 100 patients for a year to prevent 1 heart attack")

I_AXES = img("s1", "The same five points drawn twice: on the left the y axis runs from 98 to 100 and the line falls steeply; on the right it runs from 90 to 102 with a red limit at 95 and the line is nearly flat")
I_TREND = img("s2", "Five measured points with a dashed trend line running on to month 36, crossing the red 95% limit at about month 31")
I_CORR = img("s3", "Eight districts as dots rising from bottom left to top right: more paracetamol sold where there are more dengue cases")
I_SPREAD = img("s4", "Two bars, 4.0 and 4.5, with error bars so long that their ranges overlap almost completely")
I_RISK = img("s5", "Two bars on an axis from 0 to 2.5: placebo 2.0% and drug 1.0%")

WALK = IMPORT + "import numpy as np\n" + '''
# Long-term stability: assay (% of label claim) of three batches (illustrative data)
months = np.array([0, 3, 6, 9, 12, 18, 24])
batches = {
    "B1": [100.2, 99.8, 99.3, 99.0, 98.6, 97.9, 97.1],
    "B2": [99.8, 99.2, 98.7, 98.1, 97.6, 96.5, 95.6],
    "B3": [100.5, 100.1, 99.8, 99.3, 99.0, 98.2, 97.6],
}
colors = {"B1": "tab:blue", "B2": "tab:orange", "B3": "tab:green"}
LIMIT = 95
future = np.array([0, 36])

earliest = 1000
for name in batches:
    assay = batches[name]
    slope, start = np.polyfit(months, assay, 1)
    reach = (LIMIT - start) / slope
    plt.plot(months, assay, "o", color=colors[name], label=name)
    plt.plot(future, slope * future + start, "--", color=colors[name])
    print(name, "reaches 95 % at month", round(reach, 1))
    if reach < earliest:
        earliest = reach
        worst = name

plt.axhline(LIMIT, color="red", label="Limit 95 %")
plt.axvline(24, color="gray", linestyle=":", label="Last test: month 24")
plt.title("Stability of three batches")
plt.xlabel("Month")
plt.ylabel("Assay (% of label claim)")
plt.ylim(90, 102)
plt.legend(loc="lower left")
plt.show()

print("Earliest:", worst, "at month", round(earliest, 1))
print("Months beyond the data:", round(earliest - 24, 1))
'''
WALK_OUT = "B1 reaches 95 % at month 40.5\nB2 reaches 95 % at month 26.9\nB3 reaches 95 % at month 44.7\nEarliest: B2 at month 26.9\nMonths beyond the data: 2.9"


def ln(start):
    """1-based number of the walkthrough line that starts with `start`."""
    for n, line in enumerate(WALK.split("\n"), 1):
        if line.startswith(start):
            return n
    raise KeyError(start)


STEPS = [
    {"line": None, "say": "This program reads a stability study the way a quality reviewer would: three batches, a trend line for each, and the question of how long the product stays within its limit.", "output": None},
    {"line": ln("months = np.array("), "say": "The test months, up to twenty four, as a NumPy array so we can do arithmetic on them.", "output": None},
    {"line": ln("batches = {"), "say": "A dictionary: each batch name maps to its list of assay results.", "output": None},
    {"line": ln("colors = {"), "say": "One colour per batch, so a batch's points and its trend line match.", "output": None},
    {"line": ln("future = "), "say": "Two months, zero and thirty six, the ends of each trend line. Thirty six is past the data, on purpose.", "output": None},
    {"line": ln("earliest = "), "say": "A starting value larger than any real answer, so the first batch replaces it.", "output": None},
    {"line": ln("    slope, start ="), "say": "np dot polyfit with degree one finds the best straight line through this batch's points: its slope, and where it starts at month zero.", "output": None, "vars": {"slope (B1)": "-0.127", "start (B1)": "100.15"}},
    {"line": ln("    reach ="), "say": "Where that line meets the limit: ninety five minus the start, divided by the slope.", "output": None},
    {"line": ln("    plt.plot(future"), "say": "The trend line, dashed, drawn out to month thirty six.", "output": None},
    {"line": ln("    print(name"), "say": "Batch B1 is predicted to reach ninety five percent at month forty point five.", "output": "B1 reaches 95 % at month 40.5"},
    {"line": ln("    if reach < earliest"), "say": "If this batch gets there sooner than any so far, remember it.", "output": None},
    {"line": ln("    print(name"), "say": "B2 falls faster: month twenty six point nine. And B3, month forty four point seven.", "output": "B2 reaches 95 % at month 26.9\nB3 reaches 95 % at month 44.7"},
    {"line": ln("plt.axhline("), "say": "The limit as a red line, so every trend can be read against it.", "output": None},
    {"line": ln("plt.axvline("), "say": "A dotted line at month twenty four: everything to its right is prediction, not measurement.", "output": None},
    {"line": ln("plt.ylim("), "say": "The y axis from ninety to one hundred and two, wide enough to show the limit with room to spare.", "output": None},
    {"line": ln("plt.show()"), "say": "Three falling batches. The orange one, B2, crosses the limit first, just past the last test.", "output": None},
    {"line": ln("print(\"Earliest"), "say": "The shelf life is set by the worst batch, not the average: B2, at month twenty six point nine.", "output": "Earliest: B2 at month 26.9"},
    {"line": ln("print(\"Months beyond"), "say": "That point is only two point nine months beyond the data. Close to the edge, and a line is a prediction: the next tests must confirm it.", "output": "Months beyond the data: 2.9"},
]
for n, s in enumerate(STEPS, 1):
    s["audio"] = "step-%02d.mp3" % n
PLOT_STEP = [s["line"] for s in STEPS].index(ln("plt.show()"))


T1_SET = IMPORT + '''
# pH of a syrup in a stability study; the limits are 4.0 to 6.0 (illustrative data)
months = [0, 3, 6, 9, 12]
ph = [4.8, 4.9, 5.0, 5.1, 5.3]

plt.plot(months, ph, marker="o")
plt.xlabel("Month")
plt.ylabel("pH")
'''
T1_ASK = '''# Set the y axis from 3.5 to 6.5, draw both limits, then print the highest pH
# and whether every value is within 4.0 to 6.0
'''
T1_SOL = (T1_SET + T1_ASK + 'plt.ylim(3.5, 6.5)\nplt.axhline(4.0, color="red")\nplt.axhline(6.0, color="red")\nplt.show()\n\n'
          'print("Highest pH:", max(ph))\nprint("Within 4.0 to 6.0:", min(ph) >= 4.0 and max(ph) <= 6.0)\n')
T1_OUT = "Highest pH: 5.3\nWithin 4.0 to 6.0: True"

T2_SET = IMPORT + "import numpy as np\n" + '''
# A degradation impurity (%) in a stability study; the limit is 0.5 % (illustrative data)
months = [0, 3, 6, 9, 12]
impurity = [0.10, 0.16, 0.21, 0.27, 0.34]

plt.plot(months, impurity, "o")
plt.axhline(0.5, color="red")
'''
T2_ASK = '''# Fit a straight line with np.polyfit(), draw it out to month 24,
# then print the predicted impurity at month 24 (2 decimals) and whether it is over 0.5
'''
T2_SOL = (T2_SET + T2_ASK + "slope, start = np.polyfit(months, impurity, 1)\nfuture = np.array([0, 24])\n"
          'plt.plot(future, slope * future + start, "--")\nplt.show()\n\n'
          'at_24 = slope * 24 + start\nprint("Predicted at month 24:", round(at_24, 2), "%")\nprint("Over 0.5 %:", at_24 > 0.5)\n')
T2_OUT = "Predicted at month 24: 0.57 %\nOver 0.5 %: True"

T3_SET = IMPORT + "import numpy as np\n" + '''
# 8 districts: number of pharmacies, and ADR reports sent in one year (illustrative data)
pharmacies = [35, 60, 48, 90, 25, 72, 55, 40]
adr_reports = [21, 40, 30, 55, 12, 47, 33, 28]

'''
T3_ASK = "# Draw a scatter plot, then work out r with np.corrcoef() and print it (2 decimals)\n"
T3_SOL = (T3_SET + T3_ASK + 'plt.scatter(pharmacies, adr_reports)\nplt.xlabel("Pharmacies")\nplt.ylabel("ADR reports")\nplt.show()\n\n'
          'r = np.corrcoef(pharmacies, adr_reports)[0, 1]\nprint("r:", round(r, 2))\n')
T3_OUT = "r: 0.99"

T4_SET = IMPORT + '''
# A trial, 500 patients per group: % who had a stroke in two years (illustrative data)
placebo = 40 / 500 * 100
drug = 30 / 500 * 100

bars = plt.bar(["Placebo", "Drug"], [placebo, drug])
plt.bar_label(bars, fmt="%.1f %%")
plt.ylim(0, 10)
plt.show()

'''
T4_ASK = "# Work out and print the relative risk reduction, the absolute risk reduction and the NNT\n"
T4_SOL = (T4_SET + T4_ASK + "relative = (placebo - drug) / placebo * 100\nabsolute = placebo - drug\n"
          'print("Relative:", round(relative), "%")\nprint("Absolute:", round(absolute, 1), "percentage points")\nprint("NNT:", round(100 / absolute))\n')
T4_OUT = "Relative: 25 %\nAbsolute: 2.0 percentage points\nNNT: 50"


L = {
    "id": "5-7",
    "course": "bp101t",
    "unit": "Unit V",
    "unitTitle": "Data Visualization with Matplotlib",
    "number": "5.7",
    "title": "Interpreting plots scientifically",
    "minutes": 35,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "A chart can be true and still mislead",
        "md": "Every chart in this unit was drawn from real-looking numbers. But a chart is also an argument: the axis range, the line drawn through the points, the comparison chosen, all push the reader towards a conclusion.\n\nIn 5.1 the assay line looked steep until you read the y axis. Pharmacists meet charts like that every day: in stability reports, in clinical papers, and in the brochures that medical representatives bring.\n\nThis lesson is about reading a plot the way a scientist does. You will check the axes against the limit that matters, fit a **trend line** and ask how far to trust it, test a **correlation** without assuming a cause, compare a difference with the spread, and turn a \"50% reduction\" into the number of patients who actually benefit.",
    },
    "learn": [
        "How a **truncated axis** changes what a chart seems to say, and how to judge a change against its limit",
        "How to fit a **trend line** with **np.polyfit()**, and why **extrapolation** beyond the data needs care",
        "How to work out a **correlation coefficient** with **np.corrcoef()**, and why correlation doesn't prove a cause",
        "How to compare a difference with the spread, and turn a relative risk reduction into the **absolute** reduction and the **number needed to treat**",
    ],
    "explanation": [
        {
            "heading": "Read the axes first",
            "md": "Matplotlib fits the y axis to the data. That is helpful for seeing detail, but it can make a tiny change fill the whole chart. Draw the same data twice with `plt.subplots()` (5.4):\n\n" + C_AXES + "\n" + O_AXES + "\n" + I_AXES + "\n\n- On the left, the axis runs only from about 98 to 100: a **truncated axis**. The 2% fall fills the height and looks alarming.\n- On the right, `ax2.set_ylim(90, 102)` widens the range, and `ax2.axhline(95, ...)` draws the specification limit. Now the question a reviewer cares about is visible: the batch is 3.1% above its limit after a year.\n- `assay[-1]` is the last value, here month 12.\n\nNeither chart is wrong. The left one shows the trend clearly; the right one shows whether it matters. Before reading any shape, read the numbers on both axes, and ask: **compared with what?**",
            "callout": {
                "type": "tip",
                "title": "Bars start at zero",
                "md": "For a **line** chart, a narrow y range is fine as long as the reader can see the numbers. For a **bar** chart, the bar's length is the value, so its axis must start at 0: a bar of 98 drawn from 97 looks twice as tall as a bar of 97.5.",
            },
        },
        {
            "heading": "A trend line, and how far to trust it",
            "md": "A stability study asks how long a product stays within its limits. Fit the best straight line through the points and see where it meets the limit.\n\n" + C_TREND + "\n" + O_TREND + "\n" + I_TREND + "\n\n- `np.polyfit(months, assay, 1)` fits a straight line (degree 1) and returns two numbers: the **slope**, the change per month, and the **start**, the value at month 0.\n- `slope * future + start` works out the line's value at months 0 and 36; NumPy does the arithmetic on both at once.\n- Where the line meets 95: `(95 - start) / slope`, month 31.1.\n\nThe data stop at month 12; the line goes on to month 36. Drawing a line beyond the data is **extrapolation**. It assumes nothing changes: the same rate, the same storage, no sudden breakdown. The further from the data, the less it can be trusted. That is why stability studies keep testing, and why a shelf life rests mainly on real data.",
            "callout": {
                "type": "definition",
                "title": "Shelf life from stability data",
                "md": "For a medicine, the **shelf life** is how long it stays within every specification when stored as labelled. Guidelines such as **ICH Q1E** set how it is estimated from stability data, using confidence limits rather than the line itself, and how far beyond the data it may go. A straight line from `np.polyfit()` is the first step, not the whole method.",
            },
        },
        {
            "heading": "Correlation is not causation",
            "md": "A scatter plot (5.2) shows whether two things rise together. The **correlation coefficient**, **r**, puts a number on it: +1 is a perfect rising line, −1 a perfect falling one, and 0 means no straight-line relation.\n\n" + C_CORR + "\n" + O_CORR + "\n" + I_CORR + "\n\n- `np.corrcoef(x, y)` returns a 2 × 2 table of correlations; `[0, 1]` picks the one between x and y.\n- An r of 0.97 is a very strong correlation.\n\nDoes paracetamol cause dengue? Of course not. The arrow runs the other way: dengue causes fever, and fever sends people to buy paracetamol. A strong r says only that two things move together. It can't tell you which causes which, or whether a third thing drives both.",
            "callout": {
                "type": "warning",
                "title": "Look for the confounder",
                "md": "Suppose patients taking a sleeping pill have more falls. The pill may cause them, but sleeping pills are also given more often to older patients, who fall more anyway. Age is a **confounder**: a third factor linked to both. This is why new treatments are tested in **randomised** trials, where chance, not a doctor's choice, decides who gets the drug.",
            },
        },
        {
            "heading": "Is the difference bigger than the spread?",
            "md": "Two means are never exactly equal. Before saying one drug works better, compare the difference with how much the patients vary.\n\n" + C_SPREAD + "\n" + O_SPREAD + "\n" + I_SPREAD + "\n\n- `plt.bar(..., yerr=sds, capsize=8)` adds error bars to bars, as `plt.errorbar()` did to points in 5.6.\n- The difference in means is 0.5, but the patients within each group differ by 1 to 1.4 points (the SD). The error bars overlap almost completely.\n\nWith six patients each and this much spread, the data can't tell the drugs apart. \"Drug B gives a bigger fall in pain\" would be a claim the chart does not support. Deciding properly needs more patients and a statistical test, which you will meet in biostatistics.",
            "callout": {
                "type": "tip",
                "title": "Check n",
                "md": "Always look for **n**, the number of patients or samples behind each mean. A mean of 6 patients can swing a lot when one patient changes; a mean of 600 hardly moves. A chart without n, or without error bars, hides how sure anyone can be.",
            },
        },
        {
            "heading": "Relative and absolute: what \"50% fewer\" means",
            "md": "Trial results are often given as a **relative** change: \"cuts heart attacks by 50%\". That sounds large. Look at the actual rates.\n\n" + C_RISK + "\n" + O_RISK + "\n" + I_RISK + "\n\n- `plt.ylim(0, 2.5)` starts the axis at 0, so the bars' lengths are honest; `plt.bar_label(bars, fmt=\"%.1f %%\")` writes each value on its bar (5.5). In `fmt`, `%.1f` means one decimal and `%%` prints a % sign.\n- **Relative risk reduction**: (2.0 − 1.0) / 2.0 = 50%.\n- **Absolute risk reduction**: 2.0 − 1.0 = 1.0 percentage point, 1 patient in 100.\n- **Number needed to treat (NNT)**: 100 / 1.0 = 100 patients treated for a year to prevent one heart attack.\n\nAll three are true. The 50% is real, but it means 1 patient in 100 benefits, while all 100 take the drug, pay for it, and risk its side effects. A patient deciding needs the absolute numbers.",
            "callout": {
                "type": "warning",
                "title": "Charts in drug promotion",
                "md": "A brochure that shows only the relative reduction, or bars on an axis that starts at 0.9, can turn a small benefit into a big one. India's **Uniform Code for Pharmaceutical Marketing Practices (UCPMP 2024)** requires claims in drug promotion to be accurate, balanced and backed by evidence. As a pharmacist, read the axis, ask for the absolute numbers and n, and give patients both.",
            },
        },
    ],
    "walkthrough": {
        "intro": "A stability review in one program: three batches, a trend line for each drawn past the data, the limit and the last test marked, and the batch that reaches the limit first.",
        "filename": "stability_trend.py",
        "code": WALK,
        "output": WALK_OUT,
        "plot": {"src": CHARTS + "/walk.png", "alt": "Three batches of falling points with dashed trend lines running on to month 36; a red limit at 95 and a dotted line at month 24; the orange batch B2 crosses the limit first, just after month 24", "step": PLOT_STEP},
        "steps": STEPS,
        "keyTerms": [
            {"term": "np.polyfit(x, y, 1)", "meaning": "Fits the best straight line; returns its slope and its value at x = 0."},
            {"term": "slope * future + start", "meaning": "The line's values at the x values in the array future."},
            {"term": "(LIMIT - start) / slope", "meaning": "The x value where the line meets the limit."},
            {"term": "plt.axvline(24, linestyle=\":\")", "meaning": "A dotted vertical line, here marking the end of the real data."},
            {"term": "earliest = 1000", "meaning": "A starting value larger than any real answer, so the first comparison replaces it."},
            {"term": "Worst batch", "meaning": "The shelf life is set by the batch that reaches the limit first, not by the average."},
        ],
    },
    "errors": {
        "intro": "Both errors come from the NumPy functions used to fit and measure.",
        "examples": [
            {
                "title": "x and y of different lengths",
                "code": "import numpy as np\n\nmonths = [0, 3, 6, 9, 12]\nassay = [100.1, 99.6, 99.0, 98.7]\nslope, start = np.polyfit(months, assay, 1)",
                "output": "TypeError: expected x and y to have same length",
                "errorLine": 5,
                "md": "`np.polyfit()` needs one y value for every x value. Here `assay` is missing the month 12 result. Check with `len(months)` and `len(assay)`; a missing result is a gap to report, not a number to invent.",
            },
            {
                "title": "Rounding the whole correlation table",
                "code": "import numpy as np\n\nx = [1, 2, 3, 4]\ny = [2, 4, 5, 8]\nr = np.corrcoef(x, y)\nprint(round(r, 2))",
                "output": "TypeError: type numpy.ndarray doesn't define __round__ method",
                "errorLine": 6,
                "md": "`np.corrcoef()` returns a 2 × 2 array, not one number, and Python's `round()` can't round an array. Pick the one value first: `r = np.corrcoef(x, y)[0, 1]`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Judging a change by the slope of the line",
            "see": "A 2% fall that looks like a collapse, or a real problem that looks flat",
            "fix": "Read the axis numbers, and draw the limit with `plt.axhline()` so the change is judged against what matters.",
        },
        {
            "mistake": "Trusting a trend line far beyond the data",
            "see": "A confident prediction at month 36 from 12 months of tests",
            "fix": "Mark where the data end (`plt.axvline()`), and treat the line beyond it as a prediction to be confirmed.",
        },
        {
            "mistake": "Reading a strong r as proof of cause",
            "see": "\"Paracetamol sales cause dengue\"",
            "fix": "Ask which way the arrow could run, and what third factor could drive both.",
        },
        {
            "mistake": "Quoting only the relative risk reduction",
            "see": "\"50% fewer heart attacks\" for a benefit to 1 patient in 100",
            "fix": "Give the absolute reduction and the NNT as well, from the actual rates.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Against the limits",
            "md": "Set the y axis from **3.5 to 6.5** and draw both limits with **plt.axhline()**. Then print the highest pH and whether every value is within 4.0 to 6.0. The output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": T1_SET + T1_ASK,
            "hints": [
                "plt.ylim(3.5, 6.5), then plt.axhline(4.0, color=\"red\") and plt.axhline(6.0, color=\"red\"), then plt.show().",
                "max(ph) gives the highest. Within the limits: min(ph) >= 4.0 and max(ph) <= 6.0",
            ],
            "solution": T1_SOL,
            "solutionNote": "On the automatic axis the pH seems to climb fast. Against the limits it has risen 0.5 in a year and has 0.7 left before 6.0: inside, and worth watching in later tests.",
            "check": {"type": "exactOutput", "mustContain": ["plt.ylim(", "plt.axhline("], "plot": True},
        },
        {
            "id": "t2",
            "title": "Where is the impurity heading?",
            "md": "Fit a straight line with **np.polyfit()**, draw it out to month 24, and print the predicted impurity at month 24 and whether it is over the 0.5% limit. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": T2_SET + T2_ASK,
            "hints": [
                "slope, start = np.polyfit(months, impurity, 1); future = np.array([0, 24]); plt.plot(future, slope * future + start, \"--\")",
                "at_24 = slope * 24 + start; print(\"Predicted at month 24:\", round(at_24, 2), \"%\")",
            ],
            "solution": T2_SOL,
            "solutionNote": "The line predicts the impurity will pass its limit before month 24, from only 12 months of data. That is a warning, not a result: the month 18 and 24 tests will show whether the rise really continues at this rate.",
            "check": {"type": "exactOutput", "mustContain": ["np.polyfit(", "plt.plot("], "plot": True},
        },
        {
            "id": "t3",
            "title": "A strong correlation",
            "md": "Draw a **scatter plot** of ADR reports against pharmacies, then work out **r** with **np.corrcoef()** and print it to 2 decimals. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": T3_SET + T3_ASK,
            "hints": [
                "plt.scatter(pharmacies, adr_reports), with axis labels and plt.show().",
                "r = np.corrcoef(pharmacies, adr_reports)[0, 1], then print(\"r:\", round(r, 2))",
            ],
            "solution": T3_SOL,
            "solutionNote": "r is 0.99, yet pharmacies don't cause adverse reactions. Bigger districts have more people, so more pharmacies, more patients taking medicines, and more reports. Population is the confounder; compare reports per 1000 people (5.5) instead.",
            "check": {"type": "exactOutput", "mustContain": ["plt.scatter(", "np.corrcoef("], "plot": True},
        },
        {
            "id": "t4",
            "title": "Relative, absolute, NNT",
            "md": "Work out the **relative risk reduction**, the **absolute risk reduction** and the **NNT**, and print them. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": T4_SET + T4_ASK,
            "hints": [
                "relative = (placebo - drug) / placebo * 100 and absolute = placebo - drug",
                "Print round(relative), round(absolute, 1) and round(100 / absolute).",
            ],
            "solution": T4_SOL,
            "check": {"type": "exactOutput", "mustContain": ["placebo - drug"], "plot": True},
        },
    ],
    "quiz": [
        {
            "q": "A line chart of assay falls from 100.1 to 98.1 and fills the whole height. What should you check first?",
            "options": ["The colour of the line", "The numbers on the y axis", "The title", "The number of points"],
            "answer": 1,
            "why": "Matplotlib fits the axis to the data, so a small change can fill the chart. The axis numbers show how big it really is.",
        },
        {
            "q": "What does `slope, start = np.polyfit(months, assay, 1)` give?",
            "options": ["The highest and lowest values", "The slope and the month-0 value of the best straight line", "The mean and the SD", "Two predictions"],
            "answer": 1,
            "why": "Degree 1 means a straight line; polyfit returns its slope first, then its value at x = 0.",
            "code": True,
        },
        {
            "q": "Tests cover 12 months. The trend line predicts the limit is reached at month 40. What is right?",
            "options": ["The shelf life is 40 months", "It is an extrapolation and must be confirmed by later tests", "The line is wrong", "Stop testing"],
            "answer": 1,
            "why": "Beyond the data the line assumes nothing changes. It is a prediction, and real tests must confirm it.",
        },
        {
            "q": "r = 0.95 between ice cream sales and heat stroke cases. What can you conclude?",
            "options": ["Ice cream causes heat stroke", "Heat stroke causes ice cream sales", "They rise together; a third factor, hot weather, may drive both", "Nothing, r is too low"],
            "answer": 2,
            "why": "Correlation shows they move together, not why. Hot weather is a confounder linked to both.",
        },
        {
            "q": "Placebo 4%, drug 2%. What is the number needed to treat?",
            "options": ["2", "25", "50", "100"],
            "answer": 2,
            "why": "The absolute reduction is 2 percentage points, so NNT = 100 / 2 = 50.",
        },
        {
            "q": "A brochure shows \"60% fewer strokes\" with bars on an axis starting at 1.5%. What should a pharmacist do?",
            "options": ["Pass the claim on to patients", "Ask for the actual rates, n and the absolute reduction", "Ignore all trials", "Redraw it with a log scale"],
            "answer": 1,
            "why": "A relative claim and a truncated axis can make a small benefit look large. The absolute numbers show what a patient can expect.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "What is a truncated axis? When is it misleading?",
                "marks": 2,
                "md": "A **truncated axis** does not start at zero; it covers only a narrow range around the data. It makes small changes look large. It is acceptable on a line chart if the reader can see the numbers, but misleading on a **bar chart**, where the bar's length is read as its value.",
            },
            {
                "q": "Differentiate correlation and causation with an example.",
                "marks": 2,
                "md": "**Correlation** means two variables change together, measured by r (−1 to +1). **Causation** means one makes the other change. Paracetamol sales and dengue cases are strongly correlated, but paracetamol does not cause dengue; dengue causes fever, which raises paracetamol sales. A third factor (a **confounder**) can also drive both.",
            },
            {
                "q": "Define relative risk reduction, absolute risk reduction and NNT.",
                "marks": 2,
                "md": "With event rates of 2% (placebo) and 1% (drug): **RRR** = (2 − 1) / 2 = 50%; **ARR** = 2 − 1 = 1 percentage point; **NNT** = 100 / ARR = 100 patients treated to prevent one event.",
            },
        ],
        "long": [
            {
                "q": "Explain how to interpret scientific plots critically. Discuss axes, trend lines and extrapolation, correlation, spread and relative vs absolute risk.",
                "marks": 5,
                "md": "**Axes**: read the numbers on both axes; Matplotlib fits the range to the data, so a small change can fill the chart. Judge a change against its limit, drawn with `plt.axhline()`. Bar charts must start at 0.\n\n**Trend lines**: `np.polyfit(x, y, 1)` fits a straight line; beyond the data it is **extrapolation**, which assumes nothing changes and must be confirmed. Shelf life is set by the worst batch.\n\n**Correlation**: `np.corrcoef(x, y)[0, 1]` gives r; a strong r does not prove a cause; look for reverse causation and **confounders**.\n\n**Spread**: compare a difference in means with the SD (error bars) and n; overlapping spread means the data may not separate the groups.\n\n**Risk**: relative risk reduction can sound large; report the absolute risk reduction and NNT. Drug promotion must be accurate and balanced (UCPMP 2024).",
            },
            {
                "q": "Write a Python program to fit a trend line to stability data and predict when the assay reaches 95%.",
                "marks": 5,
                "md": "```python\nimport matplotlib.pyplot as plt\nimport numpy as np\n\nmonths = [0, 3, 6, 9, 12]\nassay = [100.1, 99.6, 99.0, 98.7, 98.1]\n\nslope, start = np.polyfit(months, assay, 1)\nfuture = np.array([0, 36])\n\nplt.plot(months, assay, \"o\", label=\"Measured\")\nplt.plot(future, slope * future + start, \"--\", label=\"Trend line\")\nplt.axhline(95, color=\"red\", label=\"Limit 95 %\")\nplt.xlabel(\"Month\")\nplt.ylabel(\"Assay (%)\")\nplt.ylim(90, 102)\nplt.legend()\nplt.show()\n\nprint(\"Line reaches 95 % at month\", round((95 - start) / slope, 1))\n```\n\n**Output**: Line reaches 95 % at month 31.1. The data cover 12 months, so this is an extrapolation to be confirmed by later tests.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 5.7 · Interpreting plots",
        "children": [
            {"label": "Axes", "children": [{"label": "Read the numbers"}, {"label": "Compare with the limit"}, {"label": "Bars start at 0"}]},
            {"label": "Trend", "children": [{"label": "np.polyfit(x, y, 1)"}, {"label": "Extrapolation"}, {"label": "Worst batch"}]},
            {"label": "Correlation", "children": [{"label": "np.corrcoef()[0, 1]"}, {"label": "Not causation"}, {"label": "Confounders"}]},
            {"label": "Spread", "children": [{"label": "Error bars"}, {"label": "Check n"}, {"label": "Difference vs SD"}]},
            {"label": "Risk", "children": [{"label": "Relative"}, {"label": "Absolute"}, {"label": "NNT"}]},
        ],
    },
    "summary": [
        "Read the numbers on the axes before the shape: Matplotlib fits the range to the data. Judge a change against its limit, and start bar charts at 0.",
        "`np.polyfit(x, y, 1)` fits a straight **trend line**; beyond the data it is **extrapolation**, a prediction that later tests must confirm.",
        "`np.corrcoef(x, y)[0, 1]` gives **r**; a strong correlation does not show which causes which, or rule out a **confounder**.",
        "Compare a difference in means with the spread and n; when error bars overlap heavily, the data can't separate the groups.",
        "A **relative** risk reduction can sound large: give the **absolute** reduction and the **NNT** too, as balanced promotion requires.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["how to read graphs critically misleading axis", "relative risk absolute risk number needed to treat"],
    },
    "animations": [
        {
            "id": "readplot",
            "title": "Same data, two stories",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "data", "type": "card", "title": "Assay, one batch (%)", "icon": "\U0001f4c8", "color": "slate", "mono": True,
                 "lines": ["month  0    3    6    9   12", "assay 100.1 99.6 99.0 98.7 98.1", "axis A: 98 to 100.5", "axis B: 90 to 102", "limit: 95"],
                 "desktop": {"x": 40, "y": 24, "w": 340, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "axis", "type": "pill", "text": "1 · read the axis numbers", "color": "indigo",
                 "desktop": {"x": 420, "y": 44, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "limit", "type": "pill", "text": "2 · compare with the limit", "color": "amber",
                 "desktop": {"x": 420, "y": 104, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 236, "w": 328, "h": 30}},
                {"id": "ask", "type": "pill", "text": "3 · ask what else could explain it", "color": "emerald",
                 "desktop": {"x": 420, "y": 164, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 276, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "What the reader sees",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 324, "w": 328, "h": 264}},
            ],
            "steps": [
                {"say": "Five assay results from one batch, over a year. The same five numbers will be drawn twice.", "audio": "anim-readplot-01.mp3",
                 "actions": [{"do": "show", "target": "data"}, {"do": "show", "target": "out"}, {"do": "highlightLine", "target": "data", "line": 1}]},
                {"say": "On axis A, from ninety eight to a hundred, the line plunges from top to bottom. It looks like a collapse.", "audio": "anim-readplot-02.mp3",
                 "actions": [{"do": "show", "target": "axis"}, {"do": "pulse", "target": "axis"}, {"do": "highlightLine", "target": "data", "line": 2},
                             {"do": "appendOutput", "target": "out", "text": "Axis A: the line falls the full height"}]},
                {"say": "On axis B, from ninety to a hundred and two, the same line is almost flat.", "audio": "anim-readplot-03.mp3",
                 "actions": [{"do": "highlightLine", "target": "data", "line": 3}, {"do": "appendOutput", "target": "out", "text": "Axis B: the line falls gently"}]},
                {"say": "What decides is the limit. After a year the batch is still three point one percent above ninety five.", "audio": "anim-readplot-04.mp3",
                 "actions": [{"do": "show", "target": "limit"}, {"do": "pulse", "target": "limit"}, {"do": "highlightLine", "target": "data", "line": 4},
                             {"do": "appendOutput", "target": "out", "text": "Drop 2.0 %, still 3.1 % above the limit"}]},
                {"say": "Then ask what else could explain a pattern, and how sure the data let you be.", "audio": "anim-readplot-05.mp3",
                 "actions": [{"do": "show", "target": "ask"}, {"do": "pulse", "target": "ask"}, {"do": "appendOutput", "target": "out", "text": "Shape → numbers → limit → other explanations"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "5-7", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
