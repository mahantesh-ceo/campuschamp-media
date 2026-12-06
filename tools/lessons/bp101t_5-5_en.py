"""Lesson 5.5 (English). Run to write content/bp101t/5-5/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of matplotlib 3.5.2, NumPy 1.26 and pandas 1.5.3 in Champ Lab (Pyodide 0.25.1).
# Champ Lab shows one figure per run. The report counts are illustrative, for one hospital's ADR
# monitoring centre; the drugs are named "Antibiotic A" to "E" so no real medicine is misrepresented.
# The chart images in media/bp101t/5-5/charts/ were drawn by these same programs in Champ Lab.
CHARTS = "media/bp101t/5-5/charts"


def img(name, alt):
    return "![" + alt + "](" + CHARTS + "/" + name + ".png)"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


IMPORT = "import matplotlib.pyplot as plt\n"
REACTIONS = '''
# Suspected ADR reports at one hospital in a year, by reaction (illustrative data)
reactions = ["Nausea", "Skin rash", "Headache", "Diarrhoea", "Dizziness", "Itching"]
counts = [38, 46, 12, 21, 9, 17]
'''
ABC = '''
# One year at one hospital (illustrative data)
drugs = ["Antibiotic A", "Antibiotic B", "Antibiotic C"]
reports = [120, 45, 80]
prescriptions = [60000, 9000, 25000]
'''

S1 = (IMPORT + REACTIONS + '''
plt.bar(reactions, counts)
plt.title("Suspected ADR reports by reaction, one year")
plt.xlabel("Reaction")
plt.ylabel("Number of reports")
plt.show()

print("Reports:", sum(counts))
print("Most common:", reactions[counts.index(max(counts))])
''')
S2 = (IMPORT + '''
data = {"Nausea": 38, "Skin rash": 46, "Headache": 12,
        "Diarrhoea": 21, "Dizziness": 9, "Itching": 17}

order = sorted(data, key=data.get)        # names, smallest count first
values = [data[r] for r in order]

bars = plt.barh(order, values)
plt.bar_label(bars)                       # write each count at the end of its bar
plt.title("Suspected ADR reports by reaction, one year")
plt.xlabel("Number of reports")
plt.show()

print("Smallest to largest:", order)
''')
S3 = (IMPORT + ABC + '''
rates = []
for i in range(len(drugs)):
    rates.append(reports[i] / prescriptions[i] * 1000)
    print(drugs[i] + ":", reports[i], "reports,", round(rates[i], 1), "per 1000")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.bar(drugs, reports)
ax1.set_title("Reports")
ax1.set_ylabel("Number of reports")
ax2.bar(drugs, rates, color="orange")
ax2.set_title("Reports per 1000 prescriptions")
ax2.set_ylabel("Rate per 1000")
plt.tight_layout()
plt.show()
''')
S4 = (IMPORT + "import numpy as np\n" + '''
# Suspected ADR reports per quarter at one hospital (illustrative data)
quarters = ["Q1", "Q2", "Q3", "Q4"]
y2023 = [28, 31, 35, 30]
y2024 = [36, 40, 44, 41]

x = np.arange(len(quarters))   # 0, 1, 2, 3: one position per quarter
width = 0.4

plt.bar(x - width / 2, y2023, width=width, label="2023")
plt.bar(x + width / 2, y2024, width=width, label="2024")
plt.xticks(x, quarters)
plt.title("Suspected ADR reports per quarter")
plt.ylabel("Number of reports")
plt.legend()
plt.show()

print("2023:", sum(y2023))
print("2024:", sum(y2024))
print("Change:", round((sum(y2024) - sum(y2023)) / sum(y2023) * 100, 1), "%")
''')
S5 = (IMPORT + '''
drugs = ["Antibiotic A", "Antibiotic B", "Antibiotic C"]
serious = [6, 9, 4]
non_serious = [114, 36, 76]

plt.bar(drugs, non_serious, label="Non-serious")
plt.bar(drugs, serious, bottom=non_serious, label="Serious", color="red")
plt.title("Suspected ADR reports by seriousness")
plt.ylabel("Number of reports")
plt.legend()
plt.show()

for i in range(len(drugs)):
    total = serious[i] + non_serious[i]
    print(drugs[i] + ":", round(serious[i] / total * 100, 1), "% serious")
''')

C_BAR, O_BAR = py(S1), out("Reports: 143\nMost common: Skin rash")
C_SORT, O_SORT = py(S2), out("Smallest to largest: ['Dizziness', 'Headache', 'Itching', 'Diarrhoea', 'Nausea', 'Skin rash']")
C_RATE, O_RATE = py(S3), out("Antibiotic A: 120 reports, 2.0 per 1000\nAntibiotic B: 45 reports, 5.0 per 1000\nAntibiotic C: 80 reports, 3.2 per 1000")
C_GROUP, O_GROUP = py(S4), out("2023: 124\n2024: 161\nChange: 29.8 %")
C_STACK, O_STACK = py(S5), out("Antibiotic A: 5.0 % serious\nAntibiotic B: 20.0 % serious\nAntibiotic C: 5.0 % serious")

I_BAR = img("s1", "Bar chart of six reaction types; skin rash is tallest at 46, dizziness shortest at 9")
I_SORT = img("s2", "Horizontal bars sorted from dizziness, 9, at the bottom to skin rash, 46, at the top, each with its count written at its end")
I_RATE = img("s3", "Two bar charts: by number of reports Antibiotic A is tallest; by reports per 1000 prescriptions Antibiotic B is tallest")
I_GROUP = img("s4", "Pairs of bars for each quarter, 2023 and 2024 side by side; every 2024 bar is taller")
I_STACK = img("s5", "Stacked bars for three antibiotics: a large non-serious part with a small red serious part on top; Antibiotic B's red part is the largest share")

WALK = IMPORT + "import pandas as pd\n" + '''
# One year of suspected ADR reports for five antibiotics at a hospital (illustrative data)
df = pd.DataFrame({
    "drug": ["Antibiotic A", "Antibiotic B", "Antibiotic C", "Antibiotic D", "Antibiotic E"],
    "reports": [120, 45, 80, 30, 64],
    "prescriptions": [60000, 9000, 25000, 20000, 16000],
})
df["rate"] = df["reports"] / df["prescriptions"] * 1000
df = df.sort_values("rate")
overall = df["reports"].sum() / df["prescriptions"].sum() * 1000

bars = plt.barh(df["drug"], df["rate"])
plt.bar_label(bars, fmt="%.1f")
plt.xlim(0, 6)                      # room for the labels
plt.axvline(overall, color="red", linestyle="--", label="All five: " + str(round(overall, 1)))
plt.title("Suspected ADR reports per 1000 prescriptions, one year")
plt.xlabel("Reports per 1000 prescriptions")
plt.legend(loc="lower right")
plt.show()

top = df.iloc[-1]
print("Highest rate:", top["drug"], round(top["rate"], 1))
print("Overall rate:", round(overall, 1))
print("Above overall:", list(df[df["rate"] > overall]["drug"]))
'''
WALK_OUT = "Highest rate: Antibiotic B 5.0\nOverall rate: 2.6\nAbove overall: ['Antibiotic C', 'Antibiotic E', 'Antibiotic B']"


def ln(start):
    """1-based number of the walkthrough line that starts with `start`."""
    for n, line in enumerate(WALK.split("\n"), 1):
        if line.startswith(start):
            return n
    raise KeyError(start)


T1_SET = IMPORT + '''
# Suspected ADR reports in one year, by age group (illustrative data)
ages = ["0-17", "18-40", "41-60", "61+"]
counts = [14, 38, 47, 52]

'''
T1_ASK = "# Draw a bar chart of counts by age group, with axis labels\n"
READ_BARS = '\n# Count the bars on the chart, and name the biggest group\nprint("Bars:", len(plt.gca().patches))\n'
T1_SOL = (T1_SET + T1_ASK + 'plt.bar(ages, counts)\nplt.xlabel("Age group")\nplt.ylabel("Number of reports")\nplt.show()\n'
          + READ_BARS + 'print("Most reports:", ages[counts.index(max(counts))])\n')
T1_STARTER = T1_SET + T1_ASK + READ_BARS + 'print("Most reports:", ages[counts.index(max(counts))])\n'
T1_OUT = "Bars: 4\nMost reports: 61+"

T2_SET = IMPORT + '''
# Suspected ADR reports and patients treated in one year, by ward (illustrative data)
wards = ["Medicine", "Surgery", "Paediatrics"]
reports = [42, 18, 9]
patients = [3500, 3000, 600]

'''
T2_ASK = "# Work out each ward's reports per 1000 patients, print it, and draw a bar chart of the rates\n"
T2_SOL = (T2_SET + T2_ASK + "rates = []\nfor i in range(len(wards)):\n    rate = reports[i] / patients[i] * 1000\n    rates.append(rate)\n"
          '    print(wards[i] + ":", round(rate, 1))\n\nplt.bar(wards, rates)\nplt.ylabel("Reports per 1000 patients")\nplt.show()\n')
T2_OUT = "Medicine: 12.0\nSurgery: 6.0\nPaediatrics: 15.0"

T3_SET = IMPORT + "import numpy as np\n" + '''
# Suspected ADR reports in one year at two hospitals, by reaction (illustrative data)
reactions = ["Rash", "Nausea", "Diarrhoea", "Dizziness"]
hosp1 = [46, 38, 21, 9]
hosp2 = [30, 41, 15, 12]

x = np.arange(len(reactions))
width = 0.4
'''
T3_ASK = '''# Draw grouped bars: Hospital 1 to the left of each position, Hospital 2 to the right,
# with labels "Hospital 1" and "Hospital 2", the reaction names under the pairs, and a legend
'''
READ_GROUP = '\n# Read the chart back\nprint("Bars:", len(plt.gca().patches))\nprint("Legend:", plt.gca().get_legend_handles_labels()[1])\n'
T3_SOL = (T3_SET + "\n" + T3_ASK + 'plt.bar(x - width / 2, hosp1, width=width, label="Hospital 1")\n'
          'plt.bar(x + width / 2, hosp2, width=width, label="Hospital 2")\nplt.xticks(x, reactions)\nplt.legend()\nplt.show()\n' + READ_GROUP)
T3_OUT = "Bars: 8\nLegend: ['Hospital 1', 'Hospital 2']"

T4_SET = IMPORT + '''
drugs = ["Antibiotic D", "Antibiotic E"]
serious = [3, 8]
non_serious = [27, 56]

'''
T4_ASK = '''# Draw stacked bars: non-serious at the bottom, serious on top of it.
# Then print each drug's percentage of serious reports, rounded to 1 decimal
'''
T4_SOL = (T4_SET + T4_ASK + 'plt.bar(drugs, non_serious, label="Non-serious")\nplt.bar(drugs, serious, bottom=non_serious, label="Serious")\n'
          'plt.legend()\nplt.show()\n\nfor i in range(len(drugs)):\n    total = serious[i] + non_serious[i]\n'
          '    print(drugs[i] + ":", round(serious[i] / total * 100, 1), "% serious")\n')
T4_OUT = "Antibiotic D: 10.0 % serious\nAntibiotic E: 12.5 % serious"


L = {
    "id": "5-5",
    "course": "bp101t",
    "unit": "Unit V",
    "unitTitle": "Data Visualization with Matplotlib",
    "number": "5.5",
    "title": "ADR reporting rates",
    "minutes": 35,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "More reports, more danger?",
        "md": "A hospital's ADR monitoring centre looks at its year. Antibiotic A has 120 suspected **adverse drug reaction** reports; Antibiotic B has 45. A quick bar chart makes A look nearly three times as risky.\n\nThen a pharmacist asks one question: how many patients took each drug? A was prescribed 60,000 times, B only 9,000. Per 1000 prescriptions, A has 2 reports and B has 5. The ranking flips.\n\nThat question — *out of how many?* — is the heart of **pharmacovigilance**, the work of watching medicines for harm after they reach patients. This lesson teaches **bar charts**, the usual chart for comparing groups, and how to turn counts into **rates** so the bars tell the truth.",
    },
    "learn": [
        "How to draw **bar charts** with **plt.bar()** and **plt.barh()**, sort them, and write values on them with **plt.bar_label()**",
        "Why a **reporting rate** (reports per 1000 prescriptions) is fairer than a count, and how to work it out",
        "How to compare two groups with **grouped bars** and show parts of a whole with **stacked bars** (**bottom=**)",
        "What an **ADR** is, what makes one **serious**, and how India's **Pharmacovigilance Programme (PvPI)** collects reports",
    ],
    "explanation": [
        {
            "heading": "Bar charts: plt.bar()",
            "md": "Line plots (5.1) show change over time. When the x axis is a set of separate **categories** — reactions, drugs, wards — use a **bar chart**: one bar per category, its height the value.\n\n" + C_BAR + "\n" + O_BAR + "\n" + I_BAR + "\n\n`plt.bar(reactions, counts)` takes the category names and the heights, in the same order. Matplotlib spaces the names evenly along the x axis. `sum(counts)` is the total, and `counts.index(max(counts))` finds the position of the biggest count, as in 5.4.\n\nSkin rash is the most common reaction reported here, 46 of 143 reports.",
            "callout": {
                "type": "definition",
                "title": "ADR and PvPI",
                "md": "An **adverse drug reaction (ADR)** is a harmful, unintended response to a medicine at a normal dose. In India, suspected ADRs are reported to the **Pharmacovigilance Programme of India (PvPI)**, run by the Indian Pharmacopoeia Commission through ADR monitoring centres in hospitals and medical colleges. Doctors, pharmacists, nurses and patients can all report. A report is a **suspicion**: it says the reaction followed the drug, not that the drug certainly caused it.",
            },
        },
        {
            "heading": "Sorted, horizontal bars with labels",
            "md": "Bars in random order make the reader hunt. Sort them, turn them sideways so long names fit, and write the value on each bar.\n\n" + C_SORT + "\n" + O_SORT + "\n" + I_SORT + "\n\n- `sorted(data, key=data.get)` sorts the dictionary's names by their values: `key=` tells `sorted()` what to compare, and `data.get` looks up each name's count.\n- `[data[r] for r in order]` builds the counts in the same sorted order.\n- `plt.barh()` draws **horizontal** bars: names on the y axis, values along x. It draws the first name at the bottom, so smallest-first puts the biggest bar on top.\n- `plt.bar()` and `plt.barh()` return the bars; `plt.bar_label(bars)` writes each value at the end of its bar.",
            "callout": {
                "type": "tip",
                "title": "Bars start at zero",
                "md": "A bar shows its value by its **length**, so the axis must start at 0. If a bar axis starts at 40, a count of 46 looks eight times as long as 41. Matplotlib starts bars at 0 by itself: don't change it with `plt.ylim()` or `plt.xlim()`.",
            },
        },
        {
            "heading": "Counts or rates?",
            "md": "A drug that is prescribed more will collect more reports even if it is no more harmful. To compare fairly, divide by how many times it was used: the **reporting rate**.\n\n*rate per 1000 = reports / prescriptions × 1000*\n\n" + C_RATE + "\n" + O_RATE + "\n" + I_RATE + "\n\nThe two charts tell opposite stories. By count, Antibiotic A looks worst. By rate, A is the lowest: 2 reports per 1000 prescriptions, against 5 for B.\n\n`× 1000` turns a tiny fraction (0.005) into a number people can read (5 per 1000). Small rates are often given per 10,000 or per 100,000 instead; always say which.",
            "callout": {
                "type": "warning",
                "title": "Reports are not cases",
                "md": "Most ADRs are never reported, so a reporting rate is not the true rate of harm. Reporting also rises when a drug is new, in the news, or watched closely. Rates help a pharmacovigilance team spot a **signal** — a possible link worth investigating — but a chart of reports alone cannot prove that one drug is more dangerous than another.",
            },
        },
        {
            "heading": "Grouped bars: two years side by side",
            "md": "To compare two groups in each category, put their bars side by side. Each pair shares one position on the x axis, shifted half a bar left and right.\n\n" + C_GROUP + "\n" + O_GROUP + "\n" + I_GROUP + "\n\n- `np.arange(len(quarters))` gives the positions 0, 1, 2, 3, as a NumPy array (3.4), so `x - width / 2` shifts every position at once.\n- `width=0.4` makes each bar 0.4 wide; two of them fill 0.8 of the space, leaving a gap between quarters.\n- `plt.xticks(x, quarters)` puts the quarter names under the pairs.\n\nReports rose by about 30% in 2024, in every quarter.",
            "callout": {
                "type": "tip",
                "title": "More reports can be good news",
                "md": "If the hospital trained its staff to report ADRs at the start of 2024, a rise in reports most likely means **better reporting**, not more harm. Before reading a change in reports as a change in safety, ask what changed in how people report.",
            },
        },
        {
            "heading": "Stacked bars: parts of a whole",
            "md": "Not all reactions are equal. A stacked bar splits each bar into parts — here **serious** and **non-serious** reports — so the reader sees both the total and the mix.\n\n" + C_STACK + "\n" + O_STACK + "\n" + I_STACK + "\n\nThe second `plt.bar()` has `bottom=non_serious`: each serious bar starts where the non-serious bar ends, so the two stack up to the total. A different `color=` makes the serious part stand out.\n\nAntibiotic B has fewer reports than A, but one in five of them is serious, four times A's share. With its higher rate (section 3), B is the drug the centre would look at first.",
            "callout": {
                "type": "definition",
                "title": "Serious ADR",
                "md": "An ADR is **serious** if it results in death, is life-threatening, needs hospital admission or a longer stay, causes lasting disability, or causes a birth defect. Serious reports are sent on quickly and reviewed first. *Serious* is about the outcome; *severe* only describes intensity: a severe headache is not usually serious.",
            },
        },
    ],
    "walkthrough": {
        "intro": "A year of ADR reports for five antibiotics, turned into reporting rates with pandas (Unit IV), sorted, and drawn as labelled horizontal bars with the overall rate marked.",
        "filename": "adr_rates.py",
        "code": WALK,
        "output": WALK_OUT,
        "plot": {"src": CHARTS + "/walk.png", "alt": "Horizontal bars of reports per 1000 prescriptions, sorted from Antibiotic D, 1.5, at the bottom to Antibiotic B, 5.0, at the top, each labelled, with a red dashed line at 2.6 for all five", "step": 10},
        "steps": [
            {"line": None, "say": "This program turns a year of ADR reports into rates, so the five antibiotics can be compared fairly.", "output": None, "audio": "step-01.mp3"},
            {"line": ln("df = pd.DataFrame("), "say": "A DataFrame: one row per antibiotic, with its reports and how many times it was prescribed.", "output": None, "audio": "step-02.mp3"},
            {"line": ln("df[\"rate\"]"), "say": "A new column: reports divided by prescriptions, times one thousand. Pandas works it out for every row at once.", "output": None, "audio": "step-03.mp3", "vars": {"df[\"rate\"]": "[2.0, 5.0, 3.2, 1.5, 4.0]"}},
            {"line": ln("df = df.sort_values("), "say": "Sorted by rate, smallest first, so the biggest bar ends up on top.", "output": None, "audio": "step-04.mp3"},
            {"line": ln("overall ="), "say": "The overall rate for all five together: total reports over total prescriptions, times one thousand.", "output": None, "audio": "step-05.mp3", "vars": {"overall": "2.6076923076923078"}},
            {"line": ln("bars ="), "say": "Horizontal bars: drug names on the y axis, rates along x.", "output": None, "audio": "step-06.mp3"},
            {"line": ln("plt.bar_label("), "say": "Each rate written at the end of its bar, with one decimal place, and room on the right so the labels fit.", "output": None, "audio": "step-07.mp3"},
            {"line": ln("plt.axvline("), "say": "A red dashed vertical line at the overall rate, labelled for the legend.", "output": None, "audio": "step-08.mp3"},
            {"line": ln("plt.title("), "say": "The title and the x axis say exactly what the rate is: reports per thousand prescriptions.", "output": None, "audio": "step-09.mp3"},
            {"line": ln("plt.legend("), "say": "The legend, in the lower right, away from the long bars.", "output": None, "audio": "step-10.mp3"},
            {"line": ln("plt.show()"), "say": "Antibiotic B has the highest rate, five per thousand, although it had one of the fewest reports. Three drugs sit above the red line.", "output": None, "audio": "step-11.mp3"},
            {"line": ln("top ="), "say": "The last row after sorting: the drug with the highest rate.", "output": None, "audio": "step-12.mp3"},
            {"line": ln("print(\"Highest"), "say": "Antibiotic B, five point zero.", "output": "Highest rate: Antibiotic B 5.0", "audio": "step-13.mp3"},
            {"line": ln("print(\"Overall"), "say": "Overall, two point six reports per thousand prescriptions.", "output": "Overall rate: 2.6", "audio": "step-14.mp3"},
            {"line": ln("print(\"Above"), "say": "The drugs above the overall rate: C, E and B. These are signals to look into, not proof that they are less safe.", "output": "Above overall: ['Antibiotic C', 'Antibiotic E', 'Antibiotic B']", "audio": "step-15.mp3"},
        ],
        "keyTerms": [
            {"term": "df[\"rate\"] = df[\"reports\"] / df[\"prescriptions\"] * 1000", "meaning": "A new column of reporting rates, worked out for every row at once."},
            {"term": "df.sort_values(\"rate\")", "meaning": "The rows sorted by rate, smallest first."},
            {"term": "plt.barh(names, values)", "meaning": "Horizontal bars: names on the y axis, values along x."},
            {"term": "plt.bar_label(bars, fmt=\"%.1f\")", "meaning": "Writes each bar's value at its end; fmt=\"%.1f\" shows 1 decimal place."},
            {"term": "plt.axvline(x)", "meaning": "A vertical line across the chart at one x value: here, the overall rate."},
            {"term": "df.iloc[-1]", "meaning": "The last row of the DataFrame: after sorting, the highest rate."},
        ],
    },
    "errors": {
        "intro": "Both errors come from the numbers behind the bars.",
        "examples": [
            {
                "title": "Names and values of different lengths",
                "code": "import matplotlib.pyplot as plt\n\ndrugs = [\"A\", \"B\", \"C\", \"D\"]\nreports = [120, 45, 80]\nplt.bar(drugs, reports)\nplt.show()",
                "output": "ValueError: shape mismatch: objects cannot be broadcast to a single shape.  Mismatch is between arg 0 with shape (4,) and arg 1 with shape (3,).",
                "errorLine": 5,
                "md": "Four names but three values: Matplotlib can't pair them. *arg 0* is the first argument, the names (4 items); *arg 1* is the values (3). Give every category exactly one value.",
            },
            {
                "title": "Dividing by zero prescriptions",
                "code": "reports = [120, 45, 3]\nprescriptions = [60000, 9000, 0]\nfor i in range(3):\n    print(reports[i] / prescriptions[i] * 1000)",
                "output": "ZeroDivisionError: division by zero",
                "errorLine": 4,
                "md": "The loop prints 2.0 and 5.0, then stops: the third drug has 0 prescriptions recorded, and nothing can be divided by 0. A drug with reports but no prescriptions points to missing data: check the records. In the loop, skip it with `if prescriptions[i] == 0: continue`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Ranking drugs by the number of ADR reports",
            "see": "The most-used drug always looks the most dangerous",
            "fix": "Divide by use: reports per 1000 prescriptions or patients, and say which.",
        },
        {
            "mistake": "Starting a bar chart's axis above zero",
            "see": "Small differences look huge, because bar lengths no longer match the values",
            "fix": "Leave bar axes starting at 0. If differences are small, say so with the numbers.",
        },
        {
            "mistake": "Grouped bars drawn at the same positions",
            "see": "The second set of bars hides the first",
            "fix": "Shift them: `x - width / 2` and `x + width / 2`, with `width=` on both, then `plt.xticks(x, names)`.",
        },
        {
            "mistake": "Reading an ADR report as proof that the drug caused the reaction",
            "see": "A wrong conclusion, and an unfair one about a medicine",
            "fix": "A report is a suspicion. Rates point to signals; causality is judged case by case, by trained assessors.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Reports by age",
            "md": "Draw a **bar chart** of the reports by age group, with axis labels. The last lines count the bars and name the biggest group. The output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": T1_STARTER,
            "hints": [
                "plt.bar(ages, counts)",
                "plt.xlabel(\"Age group\") and plt.ylabel(\"Number of reports\"), before the lines that read the chart back.",
            ],
            "solution": T1_SOL,
            "check": {"type": "exactOutput", "mustContain": ["plt.bar("], "plot": True},
        },
        {
            "id": "t2",
            "title": "Count or rate?",
            "md": "Work out each ward's **reports per 1000 patients**, print it rounded to 1 decimal, and draw a **bar chart** of the rates. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": T2_SET + T2_ASK,
            "hints": [
                "for i in range(len(wards)): rate = reports[i] / patients[i] * 1000",
                "print(wards[i] + \":\", round(rate, 1)), add each rate to a list, then plt.bar(wards, rates).",
            ],
            "solution": T2_SOL,
            "solutionNote": "Paediatrics has the fewest reports, 9, but the highest rate, 15 per 1000 patients. Children are a small group that reacts differently to many medicines, so a high rate there deserves a close look, which the raw count would have hidden.",
            "check": {"type": "exactOutput", "mustContain": ["plt.bar(", "/"], "plot": True},
        },
        {
            "id": "t3",
            "title": "Two hospitals, side by side",
            "md": "Draw **grouped bars**: Hospital 1 shifted half a bar left, Hospital 2 half a bar right, labelled `Hospital 1` and `Hospital 2`, with the reaction names under each pair and a **legend**. The last lines read the chart back. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": T3_SET + "\n" + T3_ASK + READ_GROUP,
            "hints": [
                "plt.bar(x - width / 2, hosp1, width=width, label=\"Hospital 1\"), and the same with + for hosp2.",
                "plt.xticks(x, reactions), then plt.legend(), before the lines that read the chart back.",
            ],
            "solution": T3_SOL,
            "check": {"type": "exactOutput", "mustContain": ["width=", "plt.xticks("], "plot": True},
        },
        {
            "id": "t4",
            "title": "How many are serious?",
            "md": "Draw **stacked bars**: non-serious at the bottom, serious on top of them. Then print each drug's percentage of serious reports, rounded to 1 decimal. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": T4_SET + T4_ASK,
            "hints": [
                "plt.bar(drugs, non_serious), then plt.bar(drugs, serious, bottom=non_serious).",
                "In a loop: total = serious[i] + non_serious[i]; print(drugs[i] + \":\", round(serious[i] / total * 100, 1), \"% serious\")",
            ],
            "solution": T4_SOL,
            "solutionNote": "Antibiotic E has both more reports and a higher serious share. Before concluding anything, the centre would check how many prescriptions each had, and review the eight serious reports one by one.",
            "check": {"type": "exactOutput", "mustContain": ["bottom="], "plot": True},
        },
    ],
    "quiz": [
        {
            "q": "Which chart suits the number of ADR reports for each of six reaction types?",
            "options": ["A line plot", "A bar chart", "A histogram", "A scatter plot"],
            "answer": 1,
            "why": "Separate categories are compared with bars. Line plots are for change over time; histograms for the spread of one measurement.",
        },
        {
            "q": "Drug X: 200 reports, 100,000 prescriptions. Drug Y: 60 reports, 10,000 prescriptions. Which has the higher reporting rate?",
            "options": ["X, 2 per 1000", "Y, 6 per 1000", "They are equal", "Can't tell without a chart"],
            "answer": 1,
            "why": "X: 200 / 100,000 × 1000 = 2. Y: 60 / 10,000 × 1000 = 6. Y has fewer reports but a three times higher rate.",
        },
        {
            "q": "What does `bottom=non_serious` do in `plt.bar(drugs, serious, bottom=non_serious)`?",
            "options": ["Draws the bars upside down", "Starts each serious bar on top of the non-serious bar", "Puts the bars at the bottom of the chart", "Sorts the bars"],
            "answer": 1,
            "why": "bottom= sets where each bar starts, so the serious part stacks on the non-serious part.",
            "code": True,
        },
        {
            "q": "Why are grouped bars drawn at `x - width / 2` and `x + width / 2`?",
            "options": ["To make them thinner", "So the two bars of each pair sit side by side instead of on top of each other", "To sort them", "To start them at zero"],
            "answer": 1,
            "why": "Both sets share the positions in x; shifting by half a bar width each way places them next to each other.",
        },
        {
            "q": "ADR reports at a hospital rose 30% after a reporting workshop. What is the most likely explanation?",
            "options": ["The drugs became more harmful", "Staff are reporting more of the reactions that were happening anyway", "The data are wrong", "Patients took more medicine"],
            "answer": 1,
            "why": "Most ADRs go unreported. Training increases reporting; it doesn't change the drugs.",
        },
        {
            "q": "Which of these makes an ADR **serious**?",
            "options": ["A very itchy rash", "It needed hospital admission", "It was reported by a doctor", "It happened twice"],
            "answer": 1,
            "why": "Serious means death, a threat to life, hospital admission or a longer stay, lasting disability, or a birth defect. Intensity alone is severity, not seriousness.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "How is a bar chart drawn in Matplotlib? Give the code.",
                "marks": 2,
                "md": "```python\nplt.bar(categories, values)      # vertical bars\nplt.barh(categories, values)     # horizontal bars\n```\n\nEach category gets one bar whose length is its value. `plt.bar_label(bars)` writes the values on the bars. The value axis must start at 0.",
            },
            {
                "q": "What is an ADR reporting rate? Why is it better than a count?",
                "marks": 2,
                "md": "**Reporting rate** = reports / number of prescriptions (or patients) × 1000, i.e. reports per 1000. A count grows with how much a drug is used; a rate allows a fair comparison between drugs used by different numbers of patients.",
            },
            {
                "q": "What is the difference between grouped and stacked bar charts?",
                "marks": 2,
                "md": "**Grouped** bars put two or more bars side by side in each category, to compare groups (`x - width / 2`, `x + width / 2`). **Stacked** bars put parts on top of each other with `bottom=`, to show a total and how it splits.",
            },
        ],
        "long": [
            {
                "q": "What is pharmacovigilance? Explain how bar charts help in analysing ADR reports, and the care needed in reading them.",
                "marks": 5,
                "md": "**Pharmacovigilance** is the science of detecting, assessing and preventing adverse effects of medicines after they reach patients. In India, suspected **ADRs** are reported to the **Pharmacovigilance Programme of India (PvPI)**, run by the Indian Pharmacopoeia Commission through ADR monitoring centres.\n\n**Bar charts** compare categories:\n- reports by reaction type, sorted, with `plt.barh()` and `plt.bar_label()`;\n- **reporting rates** (reports per 1000 prescriptions) by drug, which allow for how much each drug is used;\n- **grouped bars** to compare years or hospitals;\n- **stacked bars** (`bottom=`) to show serious and non-serious reports.\n\n**Care**: most ADRs are never reported; reports rise with new drugs, publicity and training; a report is a suspicion, not proof of cause; bar axes start at 0; rates must state their denominator. Charts point to **signals** to investigate, not conclusions. Patient and reporter details stay confidential.",
            },
            {
                "q": "Write a Python program to work out ADR reporting rates per 1000 prescriptions for five drugs and draw them as sorted, labelled horizontal bars.",
                "marks": 5,
                "md": "```python\nimport matplotlib.pyplot as plt\nimport pandas as pd\n\ndf = pd.DataFrame({\n    \"drug\": [\"A\", \"B\", \"C\", \"D\", \"E\"],\n    \"reports\": [120, 45, 80, 30, 64],\n    \"prescriptions\": [60000, 9000, 25000, 20000, 16000],\n})\ndf[\"rate\"] = df[\"reports\"] / df[\"prescriptions\"] * 1000\ndf = df.sort_values(\"rate\")\n\nbars = plt.barh(df[\"drug\"], df[\"rate\"])\nplt.bar_label(bars, fmt=\"%.1f\")\nplt.title(\"ADR reports per 1000 prescriptions\")\nplt.xlabel(\"Reports per 1000 prescriptions\")\nplt.show()\n\nprint(\"Highest rate:\", df.iloc[-1][\"drug\"])\n```\n\n**How it works**: the rate column divides reports by prescriptions; sorting puts the highest rate at the top; `bar_label` writes each value. **Output**: Highest rate: B.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 5.5 · ADR reporting rates",
        "children": [
            {"label": "Bar charts", "children": [{"label": "plt.bar() / plt.barh()"}, {"label": "plt.bar_label()"}, {"label": "Start at 0"}]},
            {"label": "Sorting", "children": [{"label": "sorted(d, key=d.get)"}, {"label": "df.sort_values()"}, {"label": "Biggest on top"}]},
            {"label": "Rates", "children": [{"label": "Reports / use × 1000"}, {"label": "Fair comparison"}, {"label": "State the denominator"}]},
            {"label": "Grouped & stacked", "children": [{"label": "x ± width / 2"}, {"label": "plt.xticks(x, names)"}, {"label": "bottom="}]},
            {"label": "Pharmacovigilance", "children": [{"label": "ADR · PvPI"}, {"label": "Serious ADR"}, {"label": "Signal, not proof"}]},
        ],
    },
    "summary": [
        "A **bar chart**, `plt.bar()` or `plt.barh()`, compares separate categories; sort the bars, label them with `plt.bar_label()`, and keep the axis starting at 0.",
        "A **reporting rate**, reports / prescriptions × 1000, allows for how much each drug is used; counts alone make the most-used drug look worst.",
        "**Grouped bars** sit side by side at `x - width / 2` and `x + width / 2`, with `plt.xticks(x, names)`; **stacked bars** use `bottom=` to show a total and its parts.",
        "An **ADR** is a harmful, unintended response to a medicine at a normal dose; it is **serious** if it causes death, threatens life, needs hospital care, or causes disability or a birth defect.",
        "In India, suspected ADRs go to **PvPI**. Reports are suspicions and most ADRs go unreported, so ADR charts point to **signals** to investigate, not proof.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["matplotlib bar chart grouped stacked tutorial", "pharmacovigilance programme of India ADR reporting"],
    },
    "animations": [
        {
            "id": "rates",
            "title": "Counts or rates?",
            "afterExplanation": 2,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "a", "type": "card", "title": "Antibiotic A", "icon": "\U0001f48a", "color": "indigo", "mono": True,
                 "lines": ["reports          120", "prescriptions  60000", "per 1000         2.0"],
                 "desktop": {"x": 40, "y": 24, "w": 340, "h": 150}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 130}},
                {"id": "b", "type": "card", "title": "Antibiotic B", "icon": "\U0001f48a", "color": "amber", "mono": True,
                 "lines": ["reports           45", "prescriptions   9000", "per 1000         5.0"],
                 "desktop": {"x": 420, "y": 24, "w": 340, "h": 150}, "mobile": {"x": 16, "y": 154, "w": 328, "h": 130}},
                {"id": "flip", "type": "pill", "text": "the ranking flips", "color": "emerald",
                 "desktop": {"x": 240, "y": 194, "w": 320, "h": 30}, "mobile": {"x": 16, "y": 296, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "Working it out",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 338, "w": 328, "h": 250}},
            ],
            "steps": [
                {"say": "Antibiotic A has one hundred and twenty ADR reports. Antibiotic B has forty five. Which looks riskier?", "audio": "anim-rates-01.mp3",
                 "actions": [{"do": "show", "target": "a"}, {"do": "show", "target": "b"}, {"do": "show", "target": "out"},
                             {"do": "highlightLine", "target": "a", "line": 0}, {"do": "highlightLine", "target": "b", "line": 0}]},
                {"say": "Now ask: out of how many? A was prescribed sixty thousand times. B only nine thousand.", "audio": "anim-rates-02.mp3",
                 "actions": [{"do": "highlightLine", "target": "a", "line": 1}, {"do": "highlightLine", "target": "b", "line": 1}]},
                {"say": "Divide reports by prescriptions, and multiply by a thousand. A has two reports per thousand prescriptions.", "audio": "anim-rates-03.mp3",
                 "actions": [{"do": "highlightLine", "target": "a", "line": 2}, {"do": "appendOutput", "target": "out", "text": "A: 120 / 60000 * 1000 = 2.0 per 1000"}]},
                {"say": "B has five per thousand. Two and a half times A's rate.", "audio": "anim-rates-04.mp3",
                 "actions": [{"do": "highlightLine", "target": "b", "line": 2}, {"do": "pulse", "target": "b"}, {"do": "appendOutput", "target": "out", "text": "B: 45 / 9000 * 1000 = 5.0 per 1000"}]},
                {"say": "By count, A looked worse. By rate, B does. Always ask out of how many before you compare.", "audio": "anim-rates-05.mp3",
                 "actions": [{"do": "show", "target": "flip"}, {"do": "pulse", "target": "flip"}, {"do": "appendOutput", "target": "out", "text": "→ compare rates, not counts"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "5-5", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
