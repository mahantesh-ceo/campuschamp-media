"""Lesson 5.6 (English). Run to write content/bp101t/5-6/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of matplotlib 3.5.2 and NumPy 1.26 in Champ Lab (Pyodide 0.25.1). Champ Lab shows
# one figure per run. The dissolution results are illustrative; the vessel values are built so the
# means are whole numbers. The stage S1 rule (each unit >= Q + 5%) and the f2 formula follow the
# pharmacopoeia and regulatory guidance; specifications for a real product come from its monograph.
# The chart images in media/bp101t/5-6/charts/ were drawn by these same programs in Champ Lab.
CHARTS = "media/bp101t/5-6/charts"


def img(name, alt):
    return "![" + alt + "](" + CHARTS + "/" + name + ".png)"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


IMPORT = "import matplotlib.pyplot as plt\n"
LABELS = 'plt.xlabel("Time (min)")\nplt.ylabel("Drug released (%)")\n'
REF_MEAN = '''
# Batch R-21: mean % of drug released from 6 tablets (illustrative data)
times = [0, 5, 10, 15, 20, 30, 45, 60]
released = [0, 30, 55, 72, 82, 91, 96, 98]
'''
REF_VESSELS = '''times = np.array([0, 5, 10, 15, 20, 30, 45, 60])
ref = np.array([
    [0, 26, 51, 68, 80, 89, 94, 97],
    [0, 32, 57, 74, 83, 92, 97, 98],
    [0, 36, 61, 78, 85, 94, 99, 99],
    [0, 28, 53, 70, 81, 90, 95, 98],
    [0, 24, 49, 66, 79, 88, 93, 97],
    [0, 34, 59, 76, 84, 93, 98, 99],
])
'''
TEST_VESSELS = '''test = np.array([
    [0, 26, 49, 67, 79, 90, 96, 99],
    [0, 20, 43, 64, 76, 87, 93, 97],
    [0, 28, 51, 68, 80, 91, 97, 98],
    [0, 22, 45, 65, 77, 88, 94, 98],
    [0, 30, 53, 69, 81, 92, 98, 99],
    [0, 18, 41, 63, 75, 86, 92, 97],
])
'''

S1 = (IMPORT + REF_MEAN + '''
plt.plot(times, released, marker="o")
plt.title("Dissolution profile, batch R-21")
''' + LABELS + '''plt.ylim(0, 105)
plt.xticks(times)
plt.show()

print("At 30 min:", released[times.index(30)], "%")
''')
S2 = (IMPORT + "import numpy as np\n\n# Batch R-21: % released, one row per tablet (vessel), one column per time\n" + REF_VESSELS + '''
mean = ref.mean(axis=0)            # down each column: one mean per time
sd = ref.std(axis=0, ddof=1)       # sample standard deviation per time

plt.errorbar(times, mean, yerr=sd, marker="o", capsize=4)
plt.title("Batch R-21, mean ± SD of 6 tablets")
''' + LABELS + '''plt.ylim(0, 105)
plt.show()

print("Mean at 15 min:", mean[3], "%")
print("SD at 15 min:", round(sd[3], 1), "%")
''')
S3 = (IMPORT + '''
# Batch R-22: % released at 30 min from each of 6 tablets (illustrative data)
vessels = ["V1", "V2", "V3", "V4", "V5", "V6"]
at_30 = [92, 95, 88, 83, 94, 90]
Q = 80                       # the specification: Q = 80% at 30 min

plt.bar(vessels, at_30)
plt.axhline(Q + 5, color="orange", linestyle="--", label="S1 limit: Q + 5 = 85 %")
plt.axhline(Q, color="red", label="Q = 80 %")
plt.title("Batch R-22, 30 min")
plt.ylabel("Drug released (%)")
plt.ylim(0, 115)                         # room above the bars for the legend
plt.legend(loc="upper center", ncol=2)   # ncol=2: the two entries side by side
plt.show()

below = 0
for v in at_30:
    if v < Q + 5:
        below = below + 1
print("Below 85 %:", below)
if below == 0:
    print("Stage S1: pass")
else:
    print("Stage S1: fail, test 6 more tablets (S2)")
''')
S4 = (IMPORT + "import math\n" + '''
times = [0, 5, 10, 15, 20, 30, 45, 60]
ref = [0, 30, 55, 72, 82, 91, 96, 98]     # reference brand, mean of 12 tablets
test = [0, 24, 47, 66, 78, 89, 95, 98]    # generic test batch, mean of 12 tablets

plt.plot(times, ref, marker="o", label="Reference (R)")
plt.plot(times, test, marker="s", label="Test (T)")
plt.title("Reference vs test")
''' + LABELS + '''plt.ylim(0, 105)
plt.legend(loc="lower right")
plt.show()

# f2 uses the points from 5 to 30 min (positions 1 to 5)
r = ref[1:6]
t = test[1:6]
total = 0
for i in range(len(r)):
    total = total + (r[i] - t[i]) ** 2
f2 = 50 * math.log10(100 / math.sqrt(1 + total / len(r)))
print("f2:", round(f2, 1))
print("Similar:", f2 >= 50)
''')
S5 = (IMPORT + '''
# An extended-release tablet, mean of 6 (illustrative data); time in hours
hours = [0, 1, 2, 4, 6, 8, 12]
released = [0, 31, 45, 63, 76, 85, 96]
limits = {1: (20, 40), 4: (50, 75), 12: (80, 100)}   # time: (lowest, highest) %

plt.plot(hours, released, marker="o", label="Released")
for h in limits:
    low, high = limits[h]
    plt.vlines(h, low, high, color="green", linewidth=10, alpha=0.3)
plt.title("Extended-release tablet with its limits")
plt.xlabel("Time (h)")
plt.ylabel("Drug released (%)")
plt.ylim(0, 105)
plt.show()

for h in limits:
    low, high = limits[h]
    value = released[hours.index(h)]
    print(h, "h:", value, "%, limits", low, "to", high, "->", low <= value <= high)
''')

C_PROFILE, O_PROFILE = py(S1), out("At 30 min: 91 %")
C_SPREAD, O_SPREAD = py(S2), out("Mean at 15 min: 72.0 %\nSD at 15 min: 4.7 %")
C_STAGE, O_STAGE = py(S3), out("Below 85 %: 1\nStage S1: fail, test 6 more tablets (S2)")
C_F2, O_F2 = py(S4), out("f2: 62.3\nSimilar: True")
C_ER, O_ER = py(S5), out("1 h: 31 %, limits 20 to 40 -> True\n4 h: 63 %, limits 50 to 75 -> True\n12 h: 96 %, limits 80 to 100 -> True")

I_PROFILE = img("s1", "Dissolution profile rising steeply from 0 to 82% at 20 minutes, then levelling off at 98% by 60 minutes")
I_SPREAD = img("s2", "The same profile drawn as means with vertical error bars; the bars are widest from 5 to 15 minutes")
I_STAGE = img("s3", "Six bars for six tablets at 30 minutes, with a dashed line at 85 and a red line at 80; V4, at 83, is below the dashed line")
I_F2 = img("s4", "Two dissolution profiles; the test curve runs a few percent below the reference until 30 minutes, then they meet")
I_ER = img("s5", "An extended-release profile rising slowly over 12 hours, passing through green bars marking the limits at 1, 4 and 12 hours")

WALK = IMPORT + "import numpy as np\nimport math\n" + '''
# % released from 6 tablets each: reference brand (R) and a generic test batch (T).
# One row per tablet, one column per time point (illustrative data).
''' + REF_VESSELS + TEST_VESSELS + '''
def f2(r, t):
    total = 0
    for i in range(len(r)):
        total = total + (r[i] - t[i]) ** 2
    return 50 * math.log10(100 / math.sqrt(1 + total / len(r)))

ref_mean = ref.mean(axis=0)
test_mean = test.mean(axis=0)
test_sd = test.std(axis=0, ddof=1)

plt.plot(times, ref_mean, marker="o", label="Reference (R), mean")
plt.errorbar(times, test_mean, yerr=test_sd, marker="s", capsize=4, label="Test (T), mean ± SD")
plt.axhline(80, color="red", linestyle="--", label="Q = 80 %")
plt.title("Dissolution, 6 tablets each")
''' + LABELS + '''plt.ylim(0, 105)
plt.legend(loc="lower right")
plt.show()

score = f2(ref_mean[1:6], test_mean[1:6])
print("f2:", round(score, 1))
print("Similar (f2 >= 50):", score >= 50)
print("Lowest test tablet at 30 min:", test[:, 5].min(), "%")
'''
WALK_OUT = "f2: 62.3\nSimilar (f2 >= 50): True\nLowest test tablet at 30 min: 86 %"


def ln(start):
    """1-based number of the walkthrough line that starts with `start`."""
    for n, line in enumerate(WALK.split("\n"), 1):
        if line.startswith(start):
            return n
    raise KeyError(start)


STEPS = [
    {"line": None, "say": "This program compares a generic batch with the reference brand, from six tablets of each, the way a lab reports it.", "output": None},
    {"line": ln("times = np.array("), "say": "The sampling times, in minutes, as a NumPy array.", "output": None},
    {"line": ln("ref = np.array("), "say": "The reference results: a table with one row per tablet and one column per time.", "output": None, "vars": {"ref.shape": "(6, 8)"}},
    {"line": ln("test = np.array("), "say": "The test batch, laid out the same way.", "output": None, "vars": {"test.shape": "(6, 8)"}},
    {"line": ln("def f2("), "say": "A function for the similarity factor, f two.", "output": None},
    {"line": ln("        total = total +"), "say": "It adds up the squared differences between the two profiles, point by point.", "output": None},
    {"line": ln("    return 50"), "say": "Then turns the average difference into a score: one hundred when the profiles are identical, lower as they move apart.", "output": None},
    {"line": ln("ref_mean ="), "say": "The mean at each time point, worked out down each column with axis equals zero.", "output": None, "vars": {"ref_mean": "[0. 30. 55. 72. 82. 91. 96. 98.]", "test_mean": "[0. 24. 47. 66. 78. 89. 95. 98.]"}},
    {"line": ln("test_sd ="), "say": "The test batch's standard deviation at each time, with ddof equals one for a sample of six tablets.", "output": None},
    {"line": ln("plt.plot(times, ref_mean"), "say": "The reference mean, as a line with markers.", "output": None},
    {"line": ln("plt.errorbar("), "say": "The test mean with error bars, one standard deviation up and down, and small caps on the ends.", "output": None},
    {"line": ln("plt.axhline("), "say": "A red dashed line at Q, eighty percent.", "output": None},
    {"line": ln("plt.legend("), "say": "The legend in the lower right, the empty corner of a rising curve.", "output": None},
    {"line": ln("plt.show()"), "say": "The test batch dissolves a little more slowly at first, then matches the reference from thirty minutes on.", "output": None},
    {"line": ln("score ="), "say": "f two from the points between five and thirty minutes, positions one to five.", "output": None, "vars": {"score": "62.30360320760423"}},
    {"line": ln("print(\"f2:"), "say": "f two is sixty two point three.", "output": "f2: 62.3"},
    {"line": ln("print(\"Similar"), "say": "Fifty or more counts as similar, so the profiles are similar.", "output": "Similar (f2 >= 50): True"},
    {"line": ln("print(\"Lowest"), "say": "The slowest test tablet released eighty six percent at thirty minutes. Every tablet is reported, including the lowest.", "output": "Lowest test tablet at 30 min: 86 %"},
]
for n, s in enumerate(STEPS, 1):
    s["audio"] = "step-%02d.mp3" % n
PLOT_STEP = [s["line"] for s in STEPS].index(ln("plt.show()"))


T1_SET = IMPORT + '''
# Batch R-23: mean % released (illustrative data)
times = [0, 5, 10, 15, 20, 30, 45, 60]
released = [0, 22, 41, 58, 71, 84, 93, 97]

'''
T1_ASK = "# Plot the profile, then find the first time at which 80 % or more is released\n"
T1_SOL = (T1_SET + T1_ASK + 'plt.plot(times, released, marker="o")\n' + LABELS + "plt.show()\n\n"
          'for i in range(len(times)):\n    if released[i] >= 80:\n        print("First at or above 80 %:", times[i], "min")\n        break\n')
T1_OUT = "First at or above 80 %: 30 min"

T2_SET = IMPORT + "import numpy as np\n\n# Generic batch T: % released, one row per tablet\ntimes = np.array([0, 5, 10, 15, 20, 30, 45, 60])\n" + TEST_VESSELS
T2_ASK = '''
# Work out the mean and the sample SD at each time (down each column),
# draw them with plt.errorbar(), and print the mean and SD at 10 min (position 2)
'''
T2_SOL = (T2_SET + T2_ASK + "mean = test.mean(axis=0)\nsd = test.std(axis=0, ddof=1)\n\n"
          'plt.errorbar(times, mean, yerr=sd, marker="s", capsize=4)\n' + LABELS + "plt.show()\n\n"
          'print("Mean at 10 min:", mean[2], "%")\nprint("SD at 10 min:", round(sd[2], 1), "%")\n')
T2_OUT = "Mean at 10 min: 47.0 %\nSD at 10 min: 4.7 %"

T3_SET = IMPORT + '''
# Batch R-24: % released at 30 min from each of 6 tablets (illustrative data)
vessels = ["V1", "V2", "V3", "V4", "V5", "V6"]
at_30 = [87, 91, 86, 89, 93, 88]
Q = 80

plt.bar(vessels, at_30)
'''
T3_ASK = '''# Draw a dashed line at Q + 5, then count the tablets below Q + 5
# and print the stage S1 result
'''
T3_SOL = (T3_SET + T3_ASK + 'plt.axhline(Q + 5, linestyle="--")\nplt.show()\n\nbelow = 0\nfor v in at_30:\n    if v < Q + 5:\n        below = below + 1\n'
          'print("Below 85 %:", below)\nif below == 0:\n    print("Stage S1: pass")\nelse:\n    print("Stage S1: fail")\n')
T3_OUT = "Below 85 %: 0\nStage S1: pass"

T4_SET = IMPORT + "import math\n" + '''
# Mean % released at 5, 10, 15, 20 and 30 min (illustrative data)
times = [5, 10, 15, 20, 30]
ref = [30, 55, 72, 82, 91]
test = [12, 28, 45, 60, 80]

plt.plot(times, ref, marker="o", label="Reference")
plt.plot(times, test, marker="s", label="Test")
plt.legend()
plt.show()

'''
T4_ASK = "# Work out f2 for these two profiles, then print it (1 decimal) and whether f2 >= 50\n"
T4_SOL = (T4_SET + T4_ASK + "total = 0\nfor i in range(len(ref)):\n    total = total + (ref[i] - test[i]) ** 2\n"
          "f2 = 50 * math.log10(100 / math.sqrt(1 + total / len(ref)))\n"
          'print("f2:", round(f2, 1))\nprint("Similar:", f2 >= 50)\n')
T4_OUT = "f2: 33.0\nSimilar: False"


L = {
    "id": "5-6",
    "course": "bp101t",
    "unit": "Unit V",
    "unitTitle": "Data Visualization with Matplotlib",
    "number": "5.6",
    "title": "Dissolution profiles",
    "minutes": 35,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "Before a tablet can work, it has to dissolve",
        "md": "A tablet does nothing until its drug dissolves in the stomach or intestine; only dissolved drug can be absorbed. So every batch is tested in a **dissolution apparatus**: six tablets, each in a vessel of warm liquid, stirred, and sampled at fixed times.\n\nYou met the single dissolution result in 3.7 (\"at least 80% in 30 minutes\"). Plot every sample against time and you get a **dissolution profile**: the whole story of how fast the drug comes out.\n\nProfiles decide whether a batch is released, whether a generic behaves like the brand, and whether an extended-release tablet releases slowly enough to be safe. In this lesson you plot them, show the spread between tablets with **error bars**, check a batch against its specification, and compare two products with the **similarity factor f2**.",
    },
    "learn": [
        "How to plot a **dissolution profile** and read the time to reach a level",
        "How to work out the mean and **sample standard deviation** of six tablets with **axis=0** and **ddof=1**, and draw them with **plt.errorbar()**",
        "How to check a batch against its **Q** value with the **stage S1** rule, and why every result must be reported",
        "How to compare two profiles with the **similarity factor f2**, and check an **extended-release** profile against its limits with **plt.vlines()**",
    ],
    "explanation": [
        {
            "heading": "A dissolution profile",
            "md": "Time goes on the x axis, and the **percentage of the labelled dose released** on the y axis. The profile always starts at 0 and rises towards 100%.\n\n" + C_PROFILE + "\n" + O_PROFILE + "\n" + I_PROFILE + "\n\n- `plt.ylim(0, 105)` shows the whole range from 0 to 100%, with a little room above.\n- `plt.xticks(times)` puts a tick at every sampling time, so the reader can see when samples were taken.\n- `times.index(30)` finds the position of 30 min, and `released[...]` gives the value there: 91%.\n\nThis is an **immediate-release** tablet: most of the drug comes out in the first 20 minutes, then the curve levels off as little is left to dissolve.",
            "callout": {
                "type": "definition",
                "title": "The dissolution test",
                "md": "Each tablet goes into a vessel of liquid (often 900 mL) kept at 37 °C, about body temperature, and stirred by a paddle or held in a rotating basket. Samples are drawn at set times and analysed for drug. The pharmacopoeia (IP, USP) sets the apparatus; each product's monograph sets the liquid, speed, times and limits.",
            },
        },
        {
            "heading": "Six tablets: mean ± SD with error bars",
            "md": "One curve hides how much the tablets differ. Keep all six as a 2D NumPy array, one **row** per tablet and one **column** per time, and summarise each column.\n\n" + C_SPREAD + "\n" + O_SPREAD + "\n" + I_SPREAD + "\n\n- `ref.mean(axis=0)` works **down** each column, giving one mean per time point. `axis=1` would work across each row instead: one mean per tablet.\n- `ref.std(axis=0, ddof=1)` is the **sample standard deviation**: it divides by n − 1 (5) rather than n (6), which is right when six tablets stand for a whole batch.\n- `plt.errorbar(times, mean, yerr=sd, capsize=4)` draws the means with a vertical bar one SD up and one SD down at each point; `capsize=` adds the small caps.\n\nThe bars are widest from 5 to 15 minutes, while the tablets are still breaking up, and narrow once most of the drug has dissolved.",
            "callout": {
                "type": "tip",
                "title": "ddof=1 for a sample",
                "md": "NumPy's `std()` divides by n unless told otherwise (`ddof=0`). Pharmacopoeia and lab reports use the **sample** standard deviation, dividing by n − 1: write `ddof=1`. With six tablets the difference is about 10%, enough to change a reported value.",
            },
        },
        {
            "heading": "Does the batch pass? Q and stage S1",
            "md": "A specification such as **Q = 80% at 30 minutes** means 80% of the labelled dose should be dissolved by then. The test runs in stages. At **stage S1**, six tablets are tested and **each one** must release at least **Q + 5%**, here 85%.\n\n" + C_STAGE + "\n" + O_STAGE + "\n" + I_STAGE + "\n\nTablet V4 released 83%: above Q, but below Q + 5. The batch has not failed; it goes to **stage S2**, where six more tablets are tested and the average of all twelve must be at least Q, with no tablet below Q − 15%. A bar chart (5.5) with the two limits drawn makes the decision visible at a glance.",
            "callout": {
                "type": "warning",
                "title": "Report every tablet",
                "md": "It can be tempting to call V4 \"a bad vessel\", drop it, or re-test until a run passes. That is **testing into compliance**, and regulators treat it as falsifying data. A low result is reported, then investigated under the lab's written procedure; the stages exist precisely to handle it. A tablet that releases too little may not work for the patient who takes it.",
            },
        },
        {
            "heading": "Comparing two products: the similarity factor f2",
            "md": "Before a generic is approved, or when a factory changes a process, its dissolution profile is compared with the reference. The usual measure is the **similarity factor f2**:\n\n*f2 = 50 × log₁₀(100 / √(1 + mean of (R − T)²))*\n\n" + C_F2 + "\n" + O_F2 + "\n" + I_F2 + "\n\n- `ref[1:6]` and `test[1:6]` take the points from 5 to 30 minutes. The 0 point is left out, and so are the points after both products have passed 85%: once both are nearly fully dissolved they match anyway and would make any two products look alike.\n- The loop adds up the squared differences; `math.sqrt()` and `math.log10()` finish the formula.\n- Identical profiles give f2 = 100. An average difference of 10% at every point gives about 50.\n\n**f2 of 50 or more** means the profiles are similar. Here f2 is 62.3.",
            "callout": {
                "type": "definition",
                "title": "Similarity factor (f2)",
                "md": "**f2** is a score from 0 to 100 that measures how close two dissolution profiles are; 100 means identical. Regulators, including India's CDSCO, accept **f2 ≥ 50** as similar, with rules on the number of tablets (12 per product) and which time points to use.",
            },
        },
        {
            "heading": "Extended release: limits at several times",
            "md": "An **extended-release** tablet is designed to release its drug slowly, over 12 or 24 hours, so it can be taken once or twice a day. Its specification has limits at several times: not too little early (or it won't work), not too much early (or it is unsafe), and nearly all by the end.\n\n" + C_ER + "\n" + O_ER + "\n" + I_ER + "\n\n- `limits` is a dictionary (3.2): each time maps to a tuple of the lowest and highest allowed %.\n- `low, high = limits[h]` unpacks the tuple into two names.\n- `plt.vlines(h, low, high, linewidth=10, alpha=0.3)` draws a thick, see-through vertical bar from `low` to `high` at time `h`: the allowed window. The profile must pass through every bar.\n\nAll three points are inside their limits.",
            "callout": {
                "type": "warning",
                "title": "Dose dumping",
                "md": "If an extended-release tablet releases too fast, the patient gets a large part of the whole day's dose at once: **dose dumping**. For a strong painkiller or a heart drug that can be dangerous. That is why the early limits have a **highest** value, and why some products are also tested in liquid containing alcohol.",
            },
        },
    ],
    "walkthrough": {
        "intro": "A lab report in one program: six tablets each of the reference brand and a generic batch, the test batch drawn as mean ± SD against the reference, Q marked, and f2 worked out.",
        "filename": "dissolution_report.py",
        "code": WALK,
        "output": WALK_OUT,
        "plot": {"src": CHARTS + "/walk.png", "alt": "Reference mean line and test means with error bars rising from 0 to about 98% over 60 minutes; the test runs slightly below the reference until 30 minutes; a red dashed line at 80%", "step": PLOT_STEP},
        "steps": STEPS,
        "keyTerms": [
            {"term": "arr.mean(axis=0)", "meaning": "The mean down each column of a 2D array: here, one mean per time point."},
            {"term": "arr.std(axis=0, ddof=1)", "meaning": "The sample standard deviation down each column, dividing by n − 1."},
            {"term": "plt.errorbar(x, y, yerr=sd, capsize=4)", "meaning": "Points with a vertical bar one SD above and below each, with small caps."},
            {"term": "def f2(r, t)", "meaning": "A function for the similarity factor: 50 × log₁₀(100 / √(1 + mean squared difference))."},
            {"term": "test[:, 5]", "meaning": "Every row of column 5: all six tablets at 30 minutes."},
            {"term": "f2 >= 50", "meaning": "The usual rule for calling two dissolution profiles similar."},
        ],
    },
    "errors": {
        "intro": "Both errors come from the arithmetic and indexing behind the profiles.",
        "examples": [
            {
                "title": "Subtracting two lists",
                "code": "ref = [30, 55, 72]\ntest = [24, 47, 66]\ndiff = ref - test",
                "output": "TypeError: unsupported operand type(s) for -: 'list' and 'list'",
                "errorLine": 3,
                "md": "Python lists can't be subtracted item by item. Either loop over the positions, `ref[i] - test[i]`, as the f2 code does, or make them NumPy arrays: `np.array(ref) - np.array(test)` gives `[6 8 6]`.",
            },
            {
                "title": "A column that isn't there",
                "code": "import numpy as np\n\ntest = np.array([[0, 26, 49], [0, 20, 43]])\nprint(test[:, 3])",
                "output": "IndexError: index 3 is out of bounds for axis 1 with size 3",
                "errorLine": 4,
                "md": "In `test[:, 3]`, `:` means every row and `3` is the column. *axis 1* is the columns, and there are only 3, numbered 0 to 2. Count columns from 0: the third time point is column 2.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Using `std()` without `ddof=1` for six tablets",
            "see": "An SD about 10% too small, which doesn't match the lab's report",
            "fix": "Write `arr.std(axis=0, ddof=1)` for the sample standard deviation.",
        },
        {
            "mistake": "Plotting only the mean profile",
            "see": "A smooth curve that hides one slow tablet",
            "fix": "Show the spread with `plt.errorbar(..., yerr=sd)`, and check the lowest tablet as well as the mean.",
        },
        {
            "mistake": "Working out f2 with every time point up to 60 min",
            "see": "An f2 that looks better than it is, because the fully-dissolved points always agree",
            "fix": "Leave out 0, and use no more than one point after both products have passed 85%.",
        },
        {
            "mistake": "Dropping a low tablet, or re-testing until the batch passes",
            "see": "A batch that \"passes\" on falsified data",
            "fix": "Report every result. Go to stage S2 as the method says, and investigate the low tablet under the written procedure.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "When does it reach 80%?",
            "md": "Plot the profile, then find the **first time** at which 80% or more is released, and print it. Stop the loop as soon as you find it. The output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": T1_SET + T1_ASK,
            "hints": [
                "plt.plot(times, released, marker=\"o\"), with axis labels and plt.show().",
                "for i in range(len(times)): if released[i] >= 80: print(...) and then break.",
            ],
            "solution": T1_SOL,
            "check": {"type": "exactOutput", "mustContain": ["plt.plot(", "break"], "plot": True},
        },
        {
            "id": "t2",
            "title": "Mean and spread",
            "md": "Work out the **mean** and the **sample SD** at each time point (down each column), draw them with **plt.errorbar()**, and print the values at 10 min. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": T2_SET + T2_ASK,
            "hints": [
                "mean = test.mean(axis=0) and sd = test.std(axis=0, ddof=1)",
                "plt.errorbar(times, mean, yerr=sd, capsize=4); 10 min is position 2: mean[2] and round(sd[2], 1).",
            ],
            "solution": T2_SOL,
            "check": {"type": "exactOutput", "mustContain": ["plt.errorbar(", "axis=0", "ddof=1"], "plot": True},
        },
        {
            "id": "t3",
            "title": "Stage S1",
            "md": "Draw a dashed line at **Q + 5**. Then count the tablets that released less than Q + 5 and print the **stage S1** result: `pass` if there are none, `fail` otherwise. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": T3_SET + T3_ASK,
            "hints": [
                "plt.axhline(Q + 5, linestyle=\"--\"), then plt.show().",
                "below = 0; for v in at_30: if v < Q + 5: below = below + 1. Then if below == 0: print(\"Stage S1: pass\") else ...",
            ],
            "solution": T3_SOL,
            "solutionNote": "The batch passes, but the lowest tablet, 86%, is only 1% above the limit. A trend of batches creeping towards the limit is worth watching before one fails.",
            "check": {"type": "exactOutput", "mustContain": ["plt.axhline(", "for "], "plot": True},
        },
        {
            "id": "t4",
            "title": "Similar or not?",
            "md": "Work out **f2** for the two profiles, then print it rounded to 1 decimal and whether it is at least 50. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": T4_SET + T4_ASK,
            "hints": [
                "total = 0; for i in range(len(ref)): total = total + (ref[i] - test[i]) ** 2",
                "f2 = 50 * math.log10(100 / math.sqrt(1 + total / len(ref)))",
            ],
            "solution": T4_SOL,
            "solutionNote": "The test product dissolves far more slowly: 28% against 55% at 10 minutes. With f2 of 33 it is not similar, and can't be treated as interchangeable. The cause, perhaps harder tablets or a different granule size, has to be found and fixed.",
            "check": {"type": "exactOutput", "mustContain": ["math.log10(", "math.sqrt("], "plot": True},
        },
    ],
    "quiz": [
        {
            "q": "What does a dissolution profile plot?",
            "options": ["Drug in the blood against time", "% of the labelled dose released against time", "Tablet weight against time", "Hardness against time"],
            "answer": 1,
            "why": "Dissolution is measured in a vessel, not in the body: % of the dose dissolved at each time. Blood levels are the concentration–time curve of 5.4.",
        },
        {
            "q": "`arr` holds 6 rows (tablets) and 8 columns (times). What does `arr.mean(axis=0)` give?",
            "options": ["One number", "6 means, one per tablet", "8 means, one per time point", "An error"],
            "answer": 2,
            "why": "axis=0 works down the rows, so each column is averaged: one mean per time.",
            "code": True,
        },
        {
            "q": "Q = 80% at 30 min. At stage S1, what must each of the six tablets release?",
            "options": ["At least 75%", "At least 80%", "At least 85%", "Exactly 80%"],
            "answer": 2,
            "why": "Stage S1 needs every tablet at Q + 5%, here 85%. Otherwise the test goes on to S2.",
        },
        {
            "q": "Two profiles give f2 = 72. What does that mean?",
            "options": ["They are similar (f2 ≥ 50)", "They are different", "72% is released", "The test is 72% as fast"],
            "answer": 0,
            "why": "f2 runs from 0 to 100; 50 or more counts as similar.",
        },
        {
            "q": "What does `plt.errorbar(times, mean, yerr=sd)` draw?",
            "options": ["Bars from 0 to the mean", "The mean at each time with a vertical line one SD above and below", "Only the SD", "A shaded band"],
            "answer": 1,
            "why": "yerr= sets how far each error bar reaches above and below its point.",
            "code": True,
        },
        {
            "q": "One tablet in stage S1 releases 79%, and the analyst suspects the vessel. What is right?",
            "options": ["Drop it and test one more", "Re-run all six until they pass", "Report it, investigate under the written procedure, and continue as the method says", "Average it with the next tablet"],
            "answer": 2,
            "why": "Dropping or re-testing to pass is testing into compliance. Every result is reported and investigated.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "What is a dissolution profile? Why is it plotted?",
                "marks": 2,
                "md": "A **dissolution profile** is the % of the labelled dose released, plotted against time. It shows how fast a drug comes out of a tablet, which affects absorption; it is used for batch release, comparing a generic with the reference, and checking extended-release products.",
            },
            {
                "q": "How are error bars drawn in Matplotlib? Give the code.",
                "marks": 2,
                "md": "```python\nmean = arr.mean(axis=0)\nsd = arr.std(axis=0, ddof=1)\nplt.errorbar(times, mean, yerr=sd, capsize=4)\n```\n\nEach point is drawn at the mean, with a vertical bar one standard deviation above and below.",
            },
            {
                "q": "Write the formula for the similarity factor f2. When are two profiles similar?",
                "marks": 2,
                "md": "**f2 = 50 × log₁₀(100 / √(1 + (1/n) Σ (Rₜ − Tₜ)²))**, where Rₜ and Tₜ are the mean % released at each time point and n is the number of points. Profiles are **similar** when **f2 ≥ 50**.",
            },
        ],
        "long": [
            {
                "q": "Explain the dissolution test and dissolution profile. How are the stage S1 criterion and the similarity factor used? How does Python help?",
                "marks": 5,
                "md": "**Dissolution test**: each tablet is placed in a vessel of medium (often 900 mL) at 37 °C, stirred by a paddle or basket; samples are taken at set times and the % of the labelled dose released is measured.\n\n**Profile**: % released against time; an immediate-release tablet rises quickly and levels off, an extended-release tablet rises slowly over hours.\n\n**Stage S1**: with a specification Q (e.g. 80% at 30 min), each of 6 tablets must release at least Q + 5%. If not, stage S2 tests 6 more.\n\n**f2**: compares a test profile with a reference; f2 ≥ 50 means similar.\n\n**Python**: a 2D NumPy array holds tablets × times; `mean(axis=0)` and `std(axis=0, ddof=1)` summarise each time; `plt.errorbar()` plots mean ± SD; `plt.axhline()` marks Q; a loop checks S1; a function computes f2; `plt.vlines()` marks extended-release limits.\n\nEvery result is reported; dropping or re-testing to pass is testing into compliance.",
            },
            {
                "q": "Write a Python program to plot the mean dissolution profiles of a reference and a test product, and calculate f2.",
                "marks": 5,
                "md": "```python\nimport matplotlib.pyplot as plt\nimport math\n\ntimes = [0, 5, 10, 15, 20, 30, 45, 60]\nref = [0, 30, 55, 72, 82, 91, 96, 98]\ntest = [0, 24, 47, 66, 78, 89, 95, 98]\n\nplt.plot(times, ref, marker=\"o\", label=\"Reference\")\nplt.plot(times, test, marker=\"s\", label=\"Test\")\nplt.xlabel(\"Time (min)\")\nplt.ylabel(\"Drug released (%)\")\nplt.ylim(0, 105)\nplt.legend()\nplt.show()\n\nr = ref[1:6]\nt = test[1:6]\ntotal = 0\nfor i in range(len(r)):\n    total = total + (r[i] - t[i]) ** 2\nf2 = 50 * math.log10(100 / math.sqrt(1 + total / len(r)))\nprint(\"f2:\", round(f2, 1))\n```\n\n**Output**: f2: 62.3, so the profiles are similar.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 5.6 · Dissolution profiles",
        "children": [
            {"label": "The profile", "children": [{"label": "% released vs time"}, {"label": "plt.ylim(0, 105)"}, {"label": "Immediate release"}]},
            {"label": "Six tablets", "children": [{"label": "mean(axis=0)"}, {"label": "std(ddof=1)"}, {"label": "plt.errorbar()"}]},
            {"label": "Specification", "children": [{"label": "Q at 30 min"}, {"label": "S1: each ≥ Q + 5"}, {"label": "Report every tablet"}]},
            {"label": "Comparing", "children": [{"label": "f2 formula"}, {"label": "f2 ≥ 50: similar"}, {"label": "Points up to 85%"}]},
            {"label": "Extended release", "children": [{"label": "Limits at times"}, {"label": "plt.vlines()"}, {"label": "Dose dumping"}]},
        ],
    },
    "summary": [
        "A **dissolution profile** plots the % of the labelled dose released against time; plot it from 0 to 100% with a tick at every sampling time.",
        "Keep six tablets as a 2D array; `mean(axis=0)` and `std(axis=0, ddof=1)` give the mean and sample SD at each time, and `plt.errorbar()` shows them.",
        "With a specification Q, **stage S1** needs every tablet at Q + 5% or more; otherwise the test goes to S2. Every result is reported: re-testing to pass is testing into compliance.",
        "The **similarity factor f2** compares two profiles; **f2 ≥ 50** means similar. Leave out 0 and use at most one point after both pass 85%.",
        "An **extended-release** tablet has limits at several times, drawn with `plt.vlines()`; releasing too fast risks **dose dumping**.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["dissolution profile similarity factor f2", "matplotlib errorbar tutorial"],
    },
    "animations": [
        {
            "id": "dissolution",
            "title": "Six vessels, one profile",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "bath", "type": "card", "title": "Dissolution bath, 37 °C", "icon": "\U0001f9ea", "color": "slate", "mono": True,
                 "lines": ["         V1 V2 V3 V4 V5 V6", "5 min    26 32 36 28 24 34", "15 min   68 74 78 70 66 76", "30 min   89 92 94 90 88 93", "mean at 30 min = 91"],
                 "desktop": {"x": 40, "y": 24, "w": 340, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "sample", "type": "pill", "text": "1 · sample at set times", "color": "indigo",
                 "desktop": {"x": 420, "y": 44, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "summarise", "type": "pill", "text": "2 · mean ± SD per time", "color": "amber",
                 "desktop": {"x": 420, "y": 104, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 236, "w": 328, "h": 30}},
                {"id": "judge", "type": "pill", "text": "3 · compare with Q", "color": "emerald",
                 "desktop": {"x": 420, "y": 164, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 276, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "The lab's numbers",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 324, "w": 328, "h": 264}},
            ],
            "steps": [
                {"say": "Six tablets drop into six vessels of warm liquid, at body temperature, and the paddles start turning.", "audio": "anim-dissolution-01.mp3",
                 "actions": [{"do": "show", "target": "bath"}, {"do": "show", "target": "out"}, {"do": "highlightLine", "target": "bath", "line": 0}]},
                {"say": "At five minutes, a sample from each vessel. Some tablets break up faster than others: twenty four to thirty six percent.", "audio": "anim-dissolution-02.mp3",
                 "actions": [{"do": "show", "target": "sample"}, {"do": "pulse", "target": "sample"}, {"do": "highlightLine", "target": "bath", "line": 1},
                             {"do": "appendOutput", "target": "out", "text": "5 min: 24 to 36 %  (wide spread)"}]},
                {"say": "By fifteen minutes the drug is pouring out. The tablets are still a few percent apart.", "audio": "anim-dissolution-03.mp3",
                 "actions": [{"do": "highlightLine", "target": "bath", "line": 2}, {"do": "appendOutput", "target": "out", "text": "15 min: 66 to 78 %"}]},
                {"say": "Each time point becomes a mean and a standard deviation, and the means make the profile.", "audio": "anim-dissolution-04.mp3",
                 "actions": [{"do": "show", "target": "summarise"}, {"do": "pulse", "target": "summarise"}, {"do": "highlightLine", "target": "bath", "line": 4},
                             {"do": "appendOutput", "target": "out", "text": "30 min: mean 91 %, every tablet 88 % or more"}]},
                {"say": "Then the profile is judged: against the specification Q, and against the reference product.", "audio": "anim-dissolution-05.mp3",
                 "actions": [{"do": "show", "target": "judge"}, {"do": "pulse", "target": "judge"}, {"do": "appendOutput", "target": "out", "text": "Q = 80 %  →  S1 limit 85 %: pass"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "5-6", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
