"""Lesson 5.4 (English). Run to write content/bp101t/5-4/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of matplotlib 3.5.2 and NumPy 1.26 in Champ Lab (Pyodide 0.25.1). Champ Lab shows
# one figure per run. The concentrations are illustrative, shaped like a real oral dose (first-order
# absorption and elimination, half-life 4 h), and round to clean numbers on purpose.
# The chart images in media/bp101t/5-4/charts/ were drawn by these same programs in Champ Lab.
CHARTS = "media/bp101t/5-4/charts"


def img(name, alt):
    return "![" + alt + "](" + CHARTS + "/" + name + ".png)"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


IMPORT = "import matplotlib.pyplot as plt\n"
DATA = '''
# Volunteer V-03: plasma concentration after one 500 mg tablet (illustrative data)
times = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 24]
conc = [0.0, 4.9, 6.8, 7.2, 7.1, 6.7, 6.0, 4.2, 3.0, 1.5, 0.2]
'''
LABELS = 'plt.xlabel("Time after dose (h)")\nplt.ylabel("Plasma concentration (µg/mL)")\n'

S1 = (IMPORT + DATA + '\nplt.plot(times, conc, marker="o")\nplt.title("Volunteer V-03, 500 mg tablet")\n' + LABELS
      + 'plt.show()\n\nprint("Samples:", len(times))\nprint("Last sample:", times[-1], "h")\n')
S2 = (IMPORT + DATA + '''
cmax = max(conc)          # the highest concentration
i = conc.index(cmax)      # its position in the list
tmax = times[i]           # the time at that position

plt.plot(times, conc, marker="o")
plt.annotate("Cmax " + str(cmax), xy=(tmax, cmax), xytext=(5, 7.8),
             arrowprops={"arrowstyle": "->"})
''' + LABELS + '''plt.ylim(0, 9)
plt.show()

print("Cmax:", cmax, "µg/mL")
print("Tmax:", tmax, "h")
''')
S3 = (IMPORT + DATA + '''MEC = 2    # minimum effective concentration (µg/mL)
MTC = 10   # minimum toxic concentration (µg/mL)

plt.plot(times, conc, marker="o", label="Plasma concentration")
plt.axhspan(MEC, MTC, color="green", alpha=0.15, label="Therapeutic window")
''' + LABELS + '''plt.ylim(0, 12)
plt.legend()
plt.show()

above = []
for i in range(len(times)):
    if conc[i] >= MEC:
        above.append(times[i])
print("Above MEC from", above[0], "h to", above[-1], "h")
print("Peak below MTC:", max(conc) < MTC)
''')
S4 = (IMPORT + "import numpy as np\n" + DATA + '''
auc = 0
for i in range(len(times) - 1):
    width = times[i + 1] - times[i]
    auc = auc + width * (conc[i] + conc[i + 1]) / 2

plt.plot(times, conc, marker="o")
plt.fill_between(times, conc, alpha=0.3)
''' + LABELS + '''plt.show()

print("AUC (0-24 h):", round(auc, 1), "µg·h/mL")
print("np.trapezoid:", round(np.trapezoid(conc, times), 1))
''')
S5 = (IMPORT + "import math\n" + DATA + '''
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(times, conc, marker="o")
ax1.set_title("Linear scale")
ax1.set_xlabel("Time after dose (h)")
ax1.set_ylabel("Plasma concentration (µg/mL)")

ax2.plot(times[1:], conc[1:], marker="o")   # skip 0 h: a log axis cannot show 0
ax2.set_yscale("log")
ax2.set_yticks([0.2, 0.5, 1, 2, 5])
ax2.set_yticklabels(["0.2", "0.5", "1", "2", "5"])
ax2.set_title("Log scale")
ax2.set_xlabel("Time after dose (h)")

plt.tight_layout()
plt.show()

# Two points on the straight part: 4 h (index 6) and 12 h (index 9)
k = (math.log(conc[6]) - math.log(conc[9])) / (times[9] - times[6])
print("k:", round(k, 3), "per h")
print("Half-life:", round(math.log(2) / k, 1), "h")
''')

C_CURVE, O_CURVE = py(S1), out("Samples: 11\nLast sample: 24 h")
C_PEAK, O_PEAK = py(S2), out("Cmax: 7.2 µg/mL\nTmax: 1.5 h")
C_WINDOW, O_WINDOW = py(S3), out("Above MEC from 0.5 h to 8 h\nPeak below MTC: True")
C_AUC, O_AUC = py(S4), out("AUC (0-24 h): 61.1 µg·h/mL\nnp.trapezoid: 61.1")
C_HALF, O_HALF = py(S5), out("k: 0.173 per h\nHalf-life: 4.0 h")

I_CURVE = img("s1", "Concentration-time curve rising from 0 to a peak of 7.2 at 1.5 hours, then falling to 0.2 by 24 hours")
I_PEAK = img("s2", "The same curve with an arrow from a note reading Cmax 7.2 pointing at the peak at 1.5 hours")
I_WINDOW = img("s3", "The curve with a green band from 2 to 10; the curve is inside the band from 0.5 to 8 hours")
I_AUC = img("s4", "The curve with the area under it shaded blue from 0 to 24 hours")
I_HALF = img("s5", "Two charts: on the left the curve on a normal axis; on the right on a log axis, where the falling part is a straight line")

WALK = IMPORT + '''
# Volunteer V-03: plasma concentration (µg/mL) after a 500 mg tablet of
# the reference product (R) and, on another day, a generic test product (T).
times = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 24]
ref = [0.0, 4.9, 6.8, 7.2, 7.1, 6.7, 6.0, 4.2, 3.0, 1.5, 0.2]
test = [0.0, 3.6, 5.6, 6.5, 6.9, 6.6, 5.9, 4.1, 2.9, 1.5, 0.2]

def auc(t, c):
    total = 0
    for i in range(len(t) - 1):
        total = total + (t[i + 1] - t[i]) * (c[i] + c[i + 1]) / 2
    return total

plt.plot(times, ref, marker="o", label="Reference (R)")
plt.plot(times, test, marker="s", label="Test (T)")
plt.axhline(2, color="red", linestyle="--", label="MEC 2 µg/mL")
plt.title("Volunteer V-03: test vs reference, 500 mg")
plt.xlabel("Time after dose (h)")
plt.ylabel("Plasma concentration (µg/mL)")
plt.legend()
plt.show()

cmax_ratio = max(test) / max(ref) * 100
auc_ratio = auc(times, test) / auc(times, ref) * 100
print("Cmax T/R:", round(cmax_ratio, 1), "%")
print("AUC T/R:", round(auc_ratio, 1), "%")
print("Inside 80-125%:", 80 <= cmax_ratio <= 125 and 80 <= auc_ratio <= 125)
'''
WALK_OUT = "Cmax T/R: 95.8 %\nAUC T/R: 95.9 %\nInside 80-125%: True"


def ln(start):
    """1-based number of the walkthrough line that starts with `start`."""
    for n, line in enumerate(WALK.split("\n"), 1):
        if line.startswith(start):
            return n
    raise KeyError(start)


# Tasks 1-3 use one capsule (illustrative data)
CAPSULE = IMPORT + '''
# Volunteer V-11: plasma concentration (µg/mL) after one capsule (illustrative data)
times = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8]
conc = [0.0, 2.9, 5.8, 7.4, 6.9, 4.8, 3.1, 1.3, 0.5]
'''
PLOT_CAP = 'plt.plot(times, conc, marker="o")\n' + LABELS

T1_ASK = "\n# Find Cmax and Tmax, then print them\n"
T1_STARTER = CAPSULE + "\n" + PLOT_CAP + "plt.show()\n" + T1_ASK
T1_SOL = (CAPSULE + "\n" + PLOT_CAP + "plt.show()\n" + T1_ASK
          + 'cmax = max(conc)\ntmax = times[conc.index(cmax)]\nprint("Cmax:", cmax, "µg/mL")\nprint("Tmax:", tmax, "h")\n')
T1_OUT = "Cmax: 7.4 µg/mL\nTmax: 1.5 h"

T2_SET = CAPSULE + '''MEC = 1.5   # µg/mL
MTC = 6     # µg/mL

'''
T2_ASK = '''# Shade the therapeutic window from MEC to MTC with plt.axhspan(),
# then count the samples inside the window (MEC to MTC) and the samples above MTC
'''
T2_STARTER = T2_SET + PLOT_CAP + T2_ASK + "\nplt.show()\n"
T2_SOL = (T2_SET + PLOT_CAP + T2_ASK + 'plt.axhspan(MEC, MTC, color="green", alpha=0.15)\nplt.show()\n\n'
          "inside = 0\nabove = 0\nfor c in conc:\n    if MEC <= c <= MTC:\n        inside = inside + 1\n    elif c > MTC:\n        above = above + 1\n"
          'print("Samples in the window:", inside)\nprint("Samples above MTC:", above)\n')
T2_OUT = "Samples in the window: 4\nSamples above MTC: 2"

T3_ASK = '''# Shade the area under the curve with plt.fill_between(),
# then work out the AUC with the trapezoidal rule and print it, rounded to 1 decimal
'''
T3_STARTER = CAPSULE + "\n" + PLOT_CAP + T3_ASK + "\nplt.show()\n"
T3_SOL = (CAPSULE + "\n" + PLOT_CAP + T3_ASK + "plt.fill_between(times, conc, alpha=0.3)\nplt.show()\n\n"
          "auc = 0\nfor i in range(len(times) - 1):\n    auc = auc + (times[i + 1] - times[i]) * (conc[i] + conc[i + 1]) / 2\n"
          'print("AUC:", round(auc, 1), "µg·h/mL")\n')
T3_OUT = "AUC: 25.8 µg·h/mL"

T4_SET = IMPORT + "import math\n" + '''
# Patient P-022: plasma concentration (µg/mL) of a drug given as one tablet (illustrative data)
times = [1, 2, 4, 8, 12, 16, 24]
conc = [6.1, 9.0, 8.0, 5.0, 3.2, 2.0, 0.8]

plt.plot(times, conc, marker="o")
''' + LABELS
T4_ASK = '''# Make the y axis a log scale.
# Then work out the half-life from the samples at 4 h (index 2) and 16 h (index 5).
print(plt.gca().get_yscale())
'''
T4_STARTER = T4_SET + "\n" + T4_ASK
T4_SOL = (T4_SET + 'plt.yscale("log")\nplt.show()\n\n' + T4_ASK
          + "k = (math.log(conc[2]) - math.log(conc[5])) / (times[5] - times[2])\n"
          'print("Half-life:", round(math.log(2) / k, 1), "h")\n')
T4_OUT = "log\nHalf-life: 6.0 h"


L = {
    "id": "5-4",
    "course": "bp101t",
    "unit": "Unit V",
    "unitTitle": "Data Visualization with Matplotlib",
    "number": "5.4",
    "title": "Concentration–time curves",
    "minutes": 35,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "One curve, the whole story of a dose",
        "md": "A volunteer swallows a 500 mg tablet at 8 a.m. A nurse takes small blood samples at fixed times for the next 24 hours, and the lab measures how much drug is in each one.\n\nPlotted against time, the readings make a **concentration–time curve**. It rises as the tablet is absorbed, peaks, then falls as the body removes the drug. From that one curve a pharmacist reads how high the drug goes (**Cmax**), when (**Tmax**), how long it stays in the useful range, the total exposure (**AUC**), and how fast it leaves the body (**half-life**).\n\nThese numbers decide how often a medicine is taken, and whether a generic is approved as equal to the original brand. In this lesson you draw the curve and read each number from it with Python.",
    },
    "learn": [
        "How to plot a **concentration–time curve** and read its rise, peak and fall",
        "How to find **Cmax** and **Tmax** with **max()** and **list.index()**, and mark the peak",
        "How to show the **therapeutic window** with **plt.axhspan()** and find how long the drug stays in it",
        "How to work out the **AUC** with the **trapezoidal rule**, shade it with **plt.fill_between()**, and find the **half-life** from a **log scale** plot",
    ],
    "explanation": [
        {
            "heading": "A concentration–time curve",
            "md": "Time goes on the x axis and the drug's **plasma concentration** (the amount in the liquid part of the blood) on the y axis. Join the samples with a line and mark each one.\n\n" + C_CURVE + "\n" + O_CURVE + "\n" + I_CURVE + "\n\nThe curve has three parts:\n\n- **Rising**, 0 to 1.5 h: the tablet dissolves and the drug is absorbed faster than the body removes it.\n- **The peak**, at 1.5 h: absorption and removal are equal for a moment.\n- **Falling**, after 1.5 h: absorption is nearly over, and the liver and kidneys remove the drug.\n\nThe samples are close together early (every 30 minutes) and far apart later (every 4 to 12 hours). The curve changes fast near the peak, so that is where samples are needed. Each line between two samples is a straight-line guess; the real curve is smooth.",
            "callout": {
                "type": "warning",
                "title": "Volunteers, not data points",
                "md": "Every point is a blood sample from a person. In India, studies like this need approval from an ethics committee and the drug regulator, and each volunteer's written informed consent, under the New Drugs and Clinical Trials Rules, 2019. The volunteer is named by a code, *V-03*, and the number of samples is kept to what the study needs.",
            },
        },
        {
            "heading": "Cmax and Tmax",
            "md": "**Cmax** is the highest concentration measured; **Tmax** is the time it was reached. `max()` finds the highest value, and `list.index()` gives its position, which points to the matching time.\n\n" + C_PEAK + "\n" + O_PEAK + "\n" + I_PEAK + "\n\n`conc.index(7.2)` is 3, and `times[3]` is 1.5: the two lists line up position by position. `str(cmax)` turns the number into text so it can be joined to `\"Cmax \"` for the note.\n\nCmax matters for safety, because side effects often follow the peak. Tmax tells you how fast the drug acts: a painkiller with a Tmax of 30 minutes works sooner than one with a Tmax of 3 hours.",
            "callout": {
                "type": "tip",
                "title": "The highest sample, not the true peak",
                "md": "Cmax is the highest **measured** value. The true peak may fall between two samples, at 1.3 h or 1.8 h. That is why studies sample often around the expected Tmax, and why Cmax is reported as measured, never read off a smooth line drawn by eye.",
            },
        },
        {
            "heading": "The therapeutic window",
            "md": "A drug works only above its **minimum effective concentration (MEC)**, and may become toxic above its **minimum toxic concentration (MTC)**. The band between them is the **therapeutic window**. `plt.axhspan()` (from 5.3) shades it.\n\n" + C_WINDOW + "\n" + O_WINDOW + "\n" + I_WINDOW + "\n\nThe loop keeps the time of every sample at or above MEC. `above[0]` is the first, `above[-1]` the last. The drug is in the window from about 0.5 h to 8 h, and the peak, 7.2, stays below the toxic level.\n\nThat is the idea behind dosing intervals: after about 8 hours this dose falls below the useful level, so a drug like this would be taken every 8 hours, three times a day. The MEC and MTC here are illustrative; each real drug has its own.",
            "callout": {
                "type": "tip",
                "title": "Narrow windows need monitoring",
                "md": "For a few drugs the window is narrow: the toxic level is not far above the effective one. Digoxin, lithium, phenytoin and theophylline are examples. Hospitals measure their levels in patients' blood and adjust the dose, which is called **therapeutic drug monitoring**. A chart like this one, with the window shaded, is how the results are read.",
            },
        },
        {
            "heading": "AUC: the area under the curve",
            "md": "The **AUC** (area under the curve) measures the total amount of drug the body was exposed to over time. Its unit is concentration × time: µg·h/mL.\n\nThe usual way to work it out from samples is the **trapezoidal rule**. Join each pair of neighbouring samples with a straight line, and the strip under it is a trapezium: its area is *width × (left height + right height) / 2*. Add up all the strips.\n\n" + C_AUC + "\n" + O_AUC + "\n" + I_AUC + "\n\n- `range(len(times) - 1)` gives 0 to 9: ten strips between eleven samples.\n- `width` is the time between two samples. It changes, 0.5 h at the start and 12 h at the end, so each strip uses its own width.\n- `plt.fill_between(times, conc, alpha=0.3)` shades the area between the curve and 0: the AUC you can see.\n- `np.trapezoid(conc, times)` from NumPy does the same sum in one line, and agrees: 61.1.",
            "callout": {
                "type": "warning",
                "title": "Generics are approved on these numbers",
                "md": "A generic is approved as equal to the original brand mainly through a **bioequivalence** study: volunteers take both products, and their AUC and Cmax are compared. Those numbers go to the regulator, so they must be exactly what was measured. Dropping an awkward sample, or changing a value to make the products match, is data fabrication: it can put an unsafe medicine on the market, and regulators reject studies and products when they find it.",
            },
        },
        {
            "heading": "Half-life on a log scale",
            "md": "The **half-life** (t½) is the time it takes the concentration to fall by half. On a normal axis the falling part is a curve. On a **log scale**, where equal distances on the axis mean equal ratios (1 to 2 is as far as 2 to 4), it becomes a straight line, and the half-life can be read from its slope.\n\n" + C_HALF + "\n" + O_HALF + "\n" + I_HALF + "\n\n- `ax2.set_yscale(\"log\")` makes the y axis logarithmic. With one chart, it is `plt.yscale(\"log\")`. `set_yticks()` and `set_yticklabels()` put plain numbers on it instead of powers of 10.\n- `times[1:]` and `conc[1:]` skip the sample at 0 h: the log of 0 does not exist, so a log axis cannot show it.\n- `math.log()` is the natural logarithm (ln). The elimination rate constant is *k = (ln C₁ − ln C₂) / (t₂ − t₁)*, using two samples from the straight part.\n- The half-life is *ln 2 / k*, about *0.693 / k*: 0.693 / 0.173 = 4.0 h.\n\nCheck it on the data: 6.0 at 4 h, 3.0 at 8 h, 1.5 at 12 h. It halves every 4 hours. After about five half-lives, 20 h here, almost all of the drug is gone.",
            "callout": {
                "type": "definition",
                "title": "Half-life",
                "md": "The **half-life** (t½) is the time for the plasma concentration to fall to half. For most drugs it is the same at any concentration, which is why the falling part is a straight line on a log scale. Work it out as *t½ = 0.693 / k*, where *k* is the elimination rate constant.",
            },
        },
    ],
    "walkthrough": {
        "intro": "One volunteer took the original brand (the reference) and, on another day, a generic (the test). This program plots both curves and compares their Cmax and AUC, the two numbers a bioequivalence study is judged on.",
        "filename": "bioequivalence.py",
        "code": WALK,
        "output": WALK_OUT,
        "plot": {"src": CHARTS + "/walk.png", "alt": "Two concentration-time curves: the reference peaks at 7.2 at 1.5 hours, the test rises more slowly to 6.9 at 2 hours; they match from 3 hours on; a red dashed line marks the MEC at 2", "step": 9},
        "steps": [
            {"line": None, "say": "This program compares a generic tablet with the original brand, from one volunteer's blood samples.", "output": None, "audio": "step-01.mp3"},
            {"line": ln("times ="), "say": "The sampling times in hours: every half hour at first, then further apart.", "output": None, "audio": "step-02.mp3", "vars": {"times": "[0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 24]"}},
            {"line": ln("ref ="), "say": "The concentrations for the reference product and the test product, sample by sample.", "output": None, "audio": "step-03.mp3", "vars": {"ref": "a list of 11 readings", "test": "a list of 11 readings"}},
            {"line": ln("def auc("), "say": "A function for the area under the curve, so the same rule is used for both products.", "output": None, "audio": "step-04.mp3"},
            {"line": ln("        total = total +"), "say": "The trapezoidal rule: each strip's width times the average of its two heights, added up.", "output": None, "audio": "step-05.mp3"},
            {"line": ln("plt.plot(times, ref"), "say": "Both curves, each with its own marker and label.", "output": None, "audio": "step-06.mp3"},
            {"line": ln("plt.axhline("), "say": "A red dashed line at two micrograms per millilitre, the minimum effective concentration.", "output": None, "audio": "step-07.mp3"},
            {"line": ln("plt.title("), "say": "The title, with the volunteer's code, and both axes with units.", "output": None, "audio": "step-08.mp3"},
            {"line": ln("plt.legend("), "say": "The legend names the three lines.", "output": None, "audio": "step-09.mp3"},
            {"line": ln("plt.show()"), "say": "The chart. The test product rises more slowly and peaks a little lower and later, at two hours. From three hours on, the curves almost match.", "output": None, "audio": "step-10.mp3"},
            {"line": ln("cmax_ratio ="), "say": "The test Cmax as a percentage of the reference Cmax: six point nine over seven point two.", "output": None, "audio": "step-11.mp3", "vars": {"cmax_ratio": "95.83333333333334"}},
            {"line": ln("auc_ratio ="), "say": "The same for AUC, using the function for both products.", "output": None, "audio": "step-12.mp3", "vars": {"auc_ratio": "95.90667212443718"}},
            {"line": ln("print(\"Cmax T/R"), "say": "Cmax ratio, ninety five point eight percent.", "output": "Cmax T/R: 95.8 %", "audio": "step-13.mp3"},
            {"line": ln("print(\"AUC T/R"), "say": "AUC ratio, ninety five point nine percent.", "output": "AUC T/R: 95.9 %", "audio": "step-14.mp3"},
            {"line": ln("print(\"Inside"), "say": "Both ratios are inside eighty to one hundred and twenty five percent. That is one volunteer: a real study needs many, and a statistical test on all of them.", "output": "Inside 80-125%: True", "audio": "step-15.mp3"},
        ],
        "keyTerms": [
            {"term": "max(conc) / conc.index(cmax)", "meaning": "The highest concentration, and its position in the list, which gives Tmax."},
            {"term": "def auc(t, c)", "meaning": "A function for the trapezoidal rule, used the same way for both products."},
            {"term": "plt.axhline(2, linestyle=\"--\")", "meaning": "A dashed horizontal line at one level: here, the MEC."},
            {"term": "Cmax T/R", "meaning": "The test product's Cmax as a percentage of the reference product's."},
            {"term": "AUC T/R", "meaning": "The test product's AUC as a percentage of the reference product's."},
            {"term": "80–125%", "meaning": "The range a bioequivalence study's result must fall inside, judged across all volunteers."},
        ],
    },
    "errors": {
        "intro": "Both errors come from the calculations behind the curve, not the chart.",
        "examples": [
            {
                "title": "Calling .index() on a NumPy array",
                "code": "import numpy as np\n\nconc = np.array([0.0, 4.9, 6.8, 7.2, 7.1])\ni = conc.index(conc.max())",
                "output": "AttributeError: 'numpy.ndarray' object has no attribute 'index'",
                "errorLine": 4,
                "md": "`index()` belongs to lists. A NumPy array finds the position of its largest value with `np.argmax(conc)`, which here gives 3. Or keep the data in a list and use `conc.index(max(conc))`.",
            },
            {
                "title": "Taking the log of 0",
                "code": "import math\n\ntimes = [0, 4, 12]\nconc = [0.0, 6.0, 1.5]\nk = (math.log(conc[0]) - math.log(conc[2])) / (times[2] - times[0])",
                "output": "ValueError: expected a positive input, got 0.0",
                "errorLine": 5,
                "md": "The sample at 0 h is 0, and the log of 0 does not exist. Work out *k* from two samples on the falling part, after the peak: `math.log(conc[1])` and `math.log(conc[2])`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Plotting the 0 h sample on a log scale",
            "see": "No error, but the first point silently disappears from the chart",
            "fix": "Plot from the first sample above 0, `times[1:]` and `conc[1:]`, and say so.",
        },
        {
            "mistake": "Mixing ng/mL and µg/mL in one dataset",
            "see": "Numbers 1000 times too big or too small, and a wrong Cmax and AUC",
            "fix": "Convert every value to one unit before plotting (1 µg/mL = 1000 ng/mL), and put the unit in the axis label.",
        },
        {
            "mistake": "Working out AUC as `sum(conc) * 0.5`",
            "see": "A wrong AUC: the samples are not evenly spaced",
            "fix": "Use the trapezoidal rule, with each strip's own width: `times[i + 1] - times[i]`.",
        },
        {
            "mistake": "Calling one volunteer's T/R ratio \"bioequivalent\"",
            "see": "A claim the data can't support",
            "fix": "A bioequivalence study needs many volunteers and a statistical test on all of them. One volunteer's ratio is an example, not proof.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Find the peak",
            "md": "Find **Cmax** and **Tmax** for this capsule and print them with their units. The output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": T1_STARTER,
            "hints": [
                "cmax = max(conc)",
                "conc.index(cmax) gives the position; times[...] at that position is Tmax. print(\"Cmax:\", cmax, \"µg/mL\")",
            ],
            "solution": T1_SOL,
            "check": {"type": "exactOutput", "mustContain": ["max(", ".index("], "plot": True},
        },
        {
            "id": "t2",
            "title": "Inside the window?",
            "md": "Shade the **therapeutic window** from MEC to MTC with `plt.axhspan()`. Then count the samples **inside** the window (MEC to MTC, both included) and the samples **above MTC**. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": T2_STARTER,
            "hints": [
                "plt.axhspan(MEC, MTC, color=\"green\", alpha=0.15), before plt.show().",
                "Two counters at 0, then for c in conc: if MEC <= c <= MTC add 1 to one; elif c > MTC add 1 to the other.",
            ],
            "solution": T2_SOL,
            "solutionNote": "Two samples, at 1.5 h and 2 h, are above the toxic level. This dose peaks too high for this window: a smaller dose given more often, or a slow-release form that flattens the peak, would keep the patient inside it.",
            "check": {"type": "exactOutput", "mustContain": ["plt.axhspan(", "for "], "plot": True},
        },
        {
            "id": "t3",
            "title": "The area under the curve",
            "md": "Shade the area under the curve with `plt.fill_between()`. Then work out the **AUC** with the **trapezoidal rule** in a loop, and print it rounded to 1 decimal. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": T3_STARTER,
            "hints": [
                "plt.fill_between(times, conc, alpha=0.3), before plt.show().",
                "auc = 0, then for i in range(len(times) - 1): auc = auc + (times[i + 1] - times[i]) * (conc[i] + conc[i + 1]) / 2",
            ],
            "solution": T3_SOL,
            "check": {"type": "exactOutput", "mustContain": ["plt.fill_between(", "range("], "plot": True},
        },
        {
            "id": "t4",
            "title": "How long does it last?",
            "md": "Make the y axis a **log scale**. Then work out the **half-life** from the samples at 4 h and 16 h, and print it rounded to 1 decimal. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": T4_STARTER,
            "hints": [
                "plt.yscale(\"log\") after the plot, then plt.show().",
                "k = (math.log(conc[2]) - math.log(conc[5])) / (times[5] - times[2]); the half-life is math.log(2) / k.",
            ],
            "solution": T4_SOL,
            "solutionNote": "From 8.0 at 4 h to 2.0 at 16 h is two halvings in 12 hours: a half-life of 6 hours. Five half-lives, 30 hours, after the last dose almost all of the drug is gone, which matters when a patient switches to another medicine.",
            "check": {"type": "exactOutput", "mustContain": ["yscale(", "math.log("], "plot": True},
        },
    ],
    "quiz": [
        {
            "q": "On a concentration–time curve, what is **Tmax**?",
            "options": ["The highest concentration", "The time the highest concentration was reached", "The time the drug is fully removed", "The half-life"],
            "answer": 1,
            "why": "Cmax is the highest concentration; Tmax is when it was reached.",
        },
        {
            "q": "`times = [0, 1, 2, 4]` and `conc = [0.0, 5.1, 6.3, 4.0]`. What does `times[conc.index(max(conc))]` give?",
            "options": ["6.3", "2", "4", "1"],
            "answer": 1,
            "why": "max(conc) is 6.3, at position 2; times[2] is 2, so Tmax is 2 h.",
            "code": True,
        },
        {
            "q": "What does the **AUC** of a concentration–time curve measure?",
            "options": ["How fast the drug is absorbed", "The total exposure of the body to the drug over time", "The highest concentration", "The dose in the tablet"],
            "answer": 1,
            "why": "AUC adds up concentration over time, so it measures total exposure, in units like µg·h/mL.",
        },
        {
            "q": "Two samples: 8.0 µg/mL at 2 h and 2.0 µg/mL at 10 h, both on the falling part. What is the half-life?",
            "options": ["2 h", "4 h", "8 h", "10 h"],
            "answer": 1,
            "why": "8 → 4 → 2 is two halvings in 8 hours, so each takes 4 hours.",
        },
        {
            "q": "Why plot the falling part of the curve on a log scale?",
            "options": ["It makes the curve look smoother", "It turns it into a straight line, whose slope gives the half-life", "A log scale shows the 0 h sample better", "It increases the AUC"],
            "answer": 1,
            "why": "Most drugs lose the same fraction per hour, which is a straight line on a log axis. A log axis cannot show 0.",
        },
        {
            "q": "In a bioequivalence study, one volunteer's sample makes the generic look worse. What should the analyst do?",
            "options": ["Drop the sample", "Replace it with the average of its neighbours", "Report it as measured, and investigate it under the study's written rules", "Change the volunteer's code"],
            "answer": 2,
            "why": "Regulators approve generics on these numbers. Removing or changing data is fabrication; unusual results are investigated and reported.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "Define Cmax and Tmax. How are they found in Python?",
                "marks": 2,
                "md": "**Cmax** is the highest plasma concentration measured after a dose; **Tmax** is the time it was reached.\n\n```python\ncmax = max(conc)\ntmax = times[conc.index(cmax)]\n```",
            },
            {
                "q": "What is AUC? State the trapezoidal rule.",
                "marks": 2,
                "md": "**AUC** (area under the concentration–time curve) measures the total exposure of the body to a drug, in units like µg·h/mL. **Trapezoidal rule**: the area of each strip between two samples is *(t₂ − t₁) × (C₁ + C₂) / 2*; the AUC is the sum of all strips. In Python, `np.trapezoid(conc, times)`.",
            },
            {
                "q": "How is the half-life found from a semi-log plot?",
                "marks": 2,
                "md": "Plot concentration on a log axis (`plt.yscale(\"log\")`); the falling part becomes a straight line. From two points on it, *k = (ln C₁ − ln C₂) / (t₂ − t₁)*, and **t½ = 0.693 / k**.",
            },
        ],
        "long": [
            {
                "q": "Explain a plasma concentration–time curve after an oral dose. Mark Cmax, Tmax, MEC, MTC, the therapeutic window and AUC, and describe how each is shown in Matplotlib.",
                "marks": 5,
                "md": "After an oral dose the concentration **rises** while the drug is absorbed faster than it is removed, reaches a **peak**, then **falls** as it is eliminated.\n\n- **Cmax** — the highest concentration; **Tmax** — when it occurs. Found with `max()` and `list.index()`; marked with `plt.annotate()`.\n- **MEC** — minimum effective concentration; **MTC** — minimum toxic concentration. The band between them is the **therapeutic window**, shaded with `plt.axhspan(MEC, MTC, alpha=0.15)`; a single level with `plt.axhline()`.\n- **Duration of action** — the time the curve stays above MEC.\n- **AUC** — total exposure, by the trapezoidal rule or `np.trapezoid()`, shaded with `plt.fill_between(times, conc)`.\n- **Half-life** — from the slope of the falling part on a log axis, `plt.yscale(\"log\")`; t½ = 0.693 / k.\n\nThe chart needs a title, axis labels with units (h, µg/mL) and a legend.",
            },
            {
                "q": "Write a Python program to compare the concentration–time curves of a test and a reference product, and print the Cmax and AUC ratios.",
                "marks": 5,
                "md": "```python\nimport matplotlib.pyplot as plt\n\ntimes = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 24]\nref = [0.0, 4.9, 6.8, 7.2, 7.1, 6.7, 6.0, 4.2, 3.0, 1.5, 0.2]\ntest = [0.0, 3.6, 5.6, 6.5, 6.9, 6.6, 5.9, 4.1, 2.9, 1.5, 0.2]\n\ndef auc(t, c):\n    total = 0\n    for i in range(len(t) - 1):\n        total = total + (t[i + 1] - t[i]) * (c[i] + c[i + 1]) / 2\n    return total\n\nplt.plot(times, ref, marker=\"o\", label=\"Reference (R)\")\nplt.plot(times, test, marker=\"s\", label=\"Test (T)\")\nplt.title(\"Test vs reference, 500 mg\")\nplt.xlabel(\"Time after dose (h)\")\nplt.ylabel(\"Plasma concentration (µg/mL)\")\nplt.legend()\nplt.show()\n\nprint(\"Cmax T/R:\", round(max(test) / max(ref) * 100, 1), \"%\")\nprint(\"AUC T/R:\", round(auc(times, test) / auc(times, ref) * 100, 1), \"%\")\n```\n\n**Output**: Cmax T/R 95.8 %, AUC T/R 95.9 %. Both are within 80–125%, but bioequivalence is decided on many volunteers with a statistical test, not on one.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 5.4 · Concentration–time curves",
        "children": [
            {"label": "The curve", "children": [{"label": "Rise: absorption"}, {"label": "Peak"}, {"label": "Fall: elimination"}]},
            {"label": "Peak", "children": [{"label": "Cmax = max(conc)"}, {"label": "Tmax = times[index]"}, {"label": "plt.annotate()"}]},
            {"label": "Window", "children": [{"label": "MEC and MTC"}, {"label": "plt.axhspan()"}, {"label": "Dosing interval"}]},
            {"label": "AUC", "children": [{"label": "Trapezoidal rule"}, {"label": "np.trapezoid()"}, {"label": "plt.fill_between()"}]},
            {"label": "Half-life", "children": [{"label": "plt.yscale(\"log\")"}, {"label": "k from math.log()"}, {"label": "t½ = 0.693 / k"}]},
        ],
    },
    "summary": [
        "A **concentration–time curve** plots plasma concentration against time after a dose: it rises during absorption, peaks, then falls during elimination.",
        "**Cmax** is `max(conc)` and **Tmax** is `times[conc.index(cmax)]`; Cmax is the highest measured value, not a guess between samples.",
        "The **therapeutic window**, from MEC to MTC, is shaded with `plt.axhspan()`; the time the curve stays above MEC guides the dosing interval.",
        "**AUC**, the total exposure, is worked out with the **trapezoidal rule** (or `np.trapezoid()`) and shaded with `plt.fill_between()`.",
        "On a **log scale** the falling part is a straight line; *k* comes from two points with `math.log()`, and **t½ = 0.693 / k**. Bioequivalence compares AUC and Cmax, and its data must be reported exactly as measured.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["plasma concentration time curve Cmax Tmax AUC", "matplotlib fill_between log scale tutorial"],
    },
    "animations": [
        {
            "id": "ctcurve",
            "title": "The life of a dose",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "log", "type": "card", "title": "Volunteer V-03, 500 mg", "icon": "\U0001f489", "color": "slate", "mono": True,
                 "lines": ["0 h     0.0   tablet swallowed", "1 h     6.8   absorbing", "1.5 h   7.2   peak", "4 h     6.0   falling", "8 h     3.0   half of 6.0"],
                 "desktop": {"x": 40, "y": 24, "w": 320, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "rise", "type": "pill", "text": "1 · rise: absorption wins", "color": "indigo",
                 "desktop": {"x": 400, "y": 44, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "peak", "type": "pill", "text": "2 · peak: Cmax at Tmax", "color": "amber",
                 "desktop": {"x": 400, "y": 104, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 236, "w": 328, "h": 30}},
                {"id": "fall", "type": "pill", "text": "3 · fall: halves every half-life", "color": "emerald",
                 "desktop": {"x": 400, "y": 164, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 276, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "What the curve tells you",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 324, "w": 328, "h": 264}},
            ],
            "steps": [
                {"say": "A volunteer swallows a tablet. At first there is no drug in the blood at all.", "audio": "anim-ctcurve-01.mp3",
                 "actions": [{"do": "show", "target": "log"}, {"do": "show", "target": "out"}, {"do": "highlightLine", "target": "log", "line": 0}]},
                {"say": "The tablet dissolves, and the drug enters the blood faster than the body removes it. The curve rises.", "audio": "anim-ctcurve-02.mp3",
                 "actions": [{"do": "show", "target": "rise"}, {"do": "pulse", "target": "rise"}, {"do": "highlightLine", "target": "log", "line": 1},
                             {"do": "appendOutput", "target": "out", "text": "rising: absorption > elimination"}]},
                {"say": "For a moment, drug in and drug out are equal. That is the peak: Cmax, seven point two, at Tmax, one and a half hours.", "audio": "anim-ctcurve-03.mp3",
                 "actions": [{"do": "show", "target": "peak"}, {"do": "pulse", "target": "peak"}, {"do": "highlightLine", "target": "log", "line": 2},
                             {"do": "appendOutput", "target": "out", "text": "Cmax = max(conc) = 7.2    Tmax = 1.5 h"}]},
                {"say": "Then the body wins. The concentration falls, and halves every four hours: six at four hours, three at eight.", "audio": "anim-ctcurve-04.mp3",
                 "actions": [{"do": "show", "target": "fall"}, {"do": "pulse", "target": "fall"}, {"do": "highlightLine", "target": "log", "line": 4},
                             {"do": "appendOutput", "target": "out", "text": "half-life = 4 h"}]},
                {"say": "Add up the whole area under the curve, and you have the AUC: the total exposure to the drug.", "audio": "anim-ctcurve-05.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "AUC = 61.1 µg·h/mL  (total exposure)"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "5-4", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
