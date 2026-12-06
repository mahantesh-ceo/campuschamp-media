"""Lesson 4.5 (English). Run to write content/bp101t/4-5/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of pandas 1.5.3 in Champ Lab (Pyodide 0.25.1). Values are only ever set
# with qc.loc[...] on qc itself, never on a filtered copy, so no SettingWithCopyWarning.
SETUP = '''import pandas as pd

# Cleaned QC results for ten batches
data = """batch,drug,assay,dissolution,hardness
B101,Paracetamol,99.2,92,6.1
B102,Paracetamol,94.1,88,5.8
B103,Metformin,101.5,76,7.4
B104,Metformin,100.3,85,7.0
B105,Paracetamol,103.8,90,6.3
B106,Amoxicillin,98.7,79,5.5
B107,Metformin,97.9,83,7.2
B108,Amoxicillin,106.2,91,6.0
B109,Paracetamol,100.9,87,6.4
B110,Amoxicillin,96.4,84,5.9
"""
with open("qc_batches.csv", "w") as f:
    f.write(data)

qc = pd.read_csv("qc_batches.csv")
'''
COLS = "  batch         drug  assay  dissolution  hardness"
ROWS = {
    1: "1  B102  Paracetamol   94.1           88       5.8",
    2: "2  B103    Metformin  101.5           76       7.4",
    5: "5  B106  Amoxicillin   98.7           79       5.5",
    7: "7  B108  Amoxicillin  106.2           91       6.0",
}


def table(*idx):
    return "\n".join([COLS] + [ROWS[i] for i in idx])


MET_COLS = "  batch       drug  assay  dissolution  hardness"
MET = MET_COLS + "\n3  B104  Metformin  100.3           85       7.0\n6  B107  Metformin   97.9           83       7.2"
MASK = "0    False\n1     True\n2    False\n3    False\n4    False\n5    False\n6    False\n7    False\n8    False\n9    False\nName: assay, dtype: bool"
HOLD = "  batch  assay  dissolution\n1  B102   94.1           88\n2  B103  101.5           76\n5  B106   98.7           79\n7  B108  106.2           91"
RELEASE_COUNTS = "status\nRelease    6\nHold       4\nName: count, dtype: int64"
FAIL_COUNTS = "status\nPass    8\nFail    2\nName: count, dtype: int64"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


C_COLS = py(SETUP + "\nprint(qc[\"assay\"].head(3))\nprint(qc[[\"batch\", \"assay\"]].head(3))")
O_COLS = out("0     99.2\n1     94.1\n2    101.5\nName: assay, dtype: float64\n  batch  assay\n0  B101   99.2\n1  B102   94.1\n2  B103  101.5")
C_MASK = py(SETUP + "\nlow = qc[\"assay\"] < 95\nprint(low)\nprint(low.sum())")
O_MASK = out(MASK + "\n1")
C_FILTER = py(SETUP + "\nprint(qc[qc[\"assay\"] < 95])\nprint(qc[qc[\"dissolution\"] < 80])")
O_FILTER = out(table(1) + "\n" + table(2, 5))
C_BOTH = py(SETUP + "\n# Assay too low OR too high\nprint(qc[(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)])\n\n# Metformin AND dissolution at least 80\nprint(qc[(qc[\"drug\"] == \"Metformin\") & (qc[\"dissolution\"] >= 80)])")
O_BOTH = out(table(1, 7) + "\n" + MET)
C_RANGE = py(SETUP + "\nok = qc[\"assay\"].between(95, 105)\nprint(ok.sum())\nprint(qc[~ok])\n\nwanted = qc[qc[\"drug\"].isin([\"Metformin\", \"Amoxicillin\"])]\nprint(list(wanted[\"batch\"]))")
O_RANGE = out("8\n" + table(1, 7) + "\n['B103', 'B104', 'B106', 'B107', 'B108', 'B110']")
C_LOC = py(SETUP + "\nprint(qc.loc[qc[\"dissolution\"] < 80, [\"batch\", \"dissolution\"]])\n\nqc[\"status\"] = \"Pass\"\nqc.loc[qc[\"dissolution\"] < 80, \"status\"] = \"Fail\"\nprint(qc[\"status\"].value_counts())")
O_LOC = out("  batch  dissolution\n2  B103           76\n5  B106           79\n" + FAIL_COUNTS)

IN_SPEC = "in_spec = qc[\"assay\"].between(95, 105) & (qc[\"dissolution\"] >= 80)"
WALK = SETUP + IN_SPEC + "\nqc[\"status\"] = \"Release\"\nqc.loc[~in_spec, \"status\"] = \"Hold\"\nprint(qc.loc[~in_spec, [\"batch\", \"assay\", \"dissolution\"]])\nprint(qc[\"status\"].value_counts())\npara = qc[(qc[\"drug\"] == \"Paracetamol\") & (qc[\"status\"] == \"Release\")]\nprint(\"Paracetamol to release:\", list(para[\"batch\"]))\n"
WALK_OUT = HOLD + "\n" + RELEASE_COUNTS + "\nParacetamol to release: ['B101', 'B105', 'B109']"


def starter(ask):
    return SETUP + "\n" + ask + "\n"


L = {
    "id": "4-5",
    "course": "bp101t",
    "unit": "Unit IV",
    "unitTitle": "Data Handling with Pandas",
    "number": "4.5",
    "title": "Filtering and selecting data",
    "minutes": 25,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "Which batches can we release?",
        "md": "The QC table is clean now: ten batches, every value a number, nothing typed twice. The QA head asks one question: **which batches can be released, and which must be held?**\n\nThe limits are written in the specification. Assay between 95% and 105%. Dissolution at least 80%. In Unit II you would have answered with a `for` loop, an `if` inside it, and a list to collect the failures, one batch at a time.\n\npandas asks the question of the whole column at once. You write the condition — `assay below 95` — and it hands back exactly the rows where it is true. That is **filtering**, and it is most of what analysing a table means: picking the rows and columns that answer your question.",
    },
    "learn": [
        "How to select one column, or several, with **[\"name\"]** and **[[\"a\", \"b\"]]**",
        "How a condition like **qc[\"assay\"] < 95** becomes a column of True and False, called a **mask**, and how a mask filters rows",
        "How to combine conditions with **&** (and), **|** (or) and **~** (not), and use **between()** and **isin()**",
        "How **.loc** selects rows and columns together, and sets values in the rows you choose",
    ],
    "explanation": [
        {
            "heading": "Columns: one or several",
            "md": "You met single brackets in 4.1. One name in single brackets gives one column, a Series. A **list** of names gives a smaller table.\n\n" + C_COLS + "\n" + O_COLS + "\n\nThe outer brackets are the selection; the inner brackets make the list `[\"batch\", \"assay\"]`. Hence the double brackets. The first print is a Series, with a `Name:` line under it; the second is a DataFrame, with column headings. You choose the columns, in the order you want them.",
            "callout": {
                "type": "tip",
                "title": "Show the columns that answer the question",
                "md": "A report on failed assays needs `batch` and `assay`, not hardness. `qc[[\"batch\", \"assay\"]]` keeps the printout to what the reader has to see.",
            },
        },
        {
            "heading": "A condition is a column of True and False",
            "md": "Compare a whole column with a number and pandas compares **every** value, as NumPy did with arrays in Unit III.\n\n" + C_MASK + "\n" + O_MASK + "\n\n`low` has one True or False for each batch, with the same index as `qc`. Only label 1, B102, is True: its assay, 94.1, is below 95. A True/False column like this is called a **mask**, because you are about to lay it over the table and let only the True rows through.\n\n`low.sum()` counts the Trues — the same trick you used in 4.1 and 4.3 — so one batch has a low assay. Use `.sum()` to count, not `len()`: `len(low)` is 10, the number of batches checked.",
            "callout": {
                "type": "definition",
                "title": "Boolean mask",
                "md": "A **mask** is a Series of True and False values, one per row, made by a condition such as `qc[\"assay\"] < 95`. The comparisons are `<`, `<=`, `>`, `>=`, `==` (equal) and `!=` (not equal).",
            },
        },
        {
            "heading": "Keep the rows where it is True",
            "md": "Put the mask inside the table's brackets and you get back only the rows where it is True.\n\n" + C_FILTER + "\n" + O_FILTER + "\n\nRead `qc[qc[\"assay\"] < 95]` from the inside out: make the mask, then keep the rows it marks. The first print is B102; the second shows the two batches below the 80% dissolution limit, B103 and B106.\n\nThe rows keep their original labels, 1, 2 and 5, so you can always tell which rows of `qc` they were. And `qc` itself is unchanged: filtering hands you a new, smaller table.",
            "callout": {
                "type": "definition",
                "title": "Filtering",
                "md": "**Filtering** means keeping only the rows that meet a condition: `df[condition]`. The result is a new DataFrame with the same columns and fewer rows.",
            },
        },
        {
            "heading": "Two conditions: & and |",
            "md": "Assay has two limits, so failing it means below 95 **or** above 105. Python's `and` and `or` cannot combine whole columns; pandas uses `|` for or and `&` for and.\n\n" + C_BOTH + "\n" + O_BOTH + "\n\n`|` keeps a row if **either** condition is True: B102 is too low, B108 too high. `&` keeps a row only if **both** are True: the Metformin batches that also passed dissolution — B103 is Metformin, but its 76% fails.\n\nEvery condition needs its own **round brackets**. `&` and `|` are worked out before `<` and `==`, so without brackets Python tries `95 | qc[\"assay\"]` first and fails with a confusing TypeError.",
            "callout": {
                "type": "warning",
                "title": "& and |, in brackets",
                "md": "Write `(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)`: `|` and `&`, never `or` and `and`, and each condition in its own brackets. These two rules cover nearly every error you will meet in filtering.",
            },
        },
        {
            "heading": "Limits and lists: between(), ~ and isin()",
            "md": "Specifications are ranges, and pandas has a method for exactly that. It also has a quick way to test against a list.\n\n" + C_RANGE + "\n" + O_RANGE + "\n\n`between(95, 105)` is True when a value is inside the range, **including** 95 and 105 themselves — exactly how a pharmacopoeial limit reads. Eight batches are inside.\n\n`~` turns every True into False and every False into True, so `qc[~ok]` is the batches **outside** the limits: B102 and B108, the same two that the `|` condition found, written more plainly.\n\n`isin([...])` is True when the value is any of the items in the list: here, every Metformin or Amoxicillin batch. It replaces a chain of `==` conditions joined by `|`.",
            "callout": {
                "type": "tip",
                "title": "Name your masks",
                "md": "`ok = qc[\"assay\"].between(95, 105)` reads like the specification, and you can reuse it: `qc[ok]` for the passes, `qc[~ok]` for the failures, `ok.sum()` to count them. A named mask is easier to check than a long condition typed twice.",
            },
        },
        {
            "heading": ".loc: rows and columns together, and setting values",
            "md": "`.loc[rows, columns]` picks rows **and** columns in one step, and it can also **change** the values it picks.\n\n" + C_LOC + "\n" + O_LOC + "\n\nThe first print uses a mask for the rows and a list for the columns: the failed batches, showing only the two columns that matter.\n\nThen a new `status` column is made, `Pass` for everyone. `qc.loc[mask, \"status\"] = \"Fail\"` overwrites it in just the rows where dissolution is below 80. Eight batches pass and two fail.\n\n`.loc` works with labels, so `qc.loc[2, \"assay\"]` is 101.5, the assay of the row labelled 2. Its partner `.iloc` works with positions, like a list; `.loc` is the one to use with masks.",
            "callout": {
                "type": "warning",
                "title": "Change values with .loc on the table itself",
                "md": "`fails = qc[qc[\"dissolution\"] < 80]` makes a new, separate table. Writing `fails[\"status\"] = \"Fail\"` changes that copy, not `qc`, and pandas prints a long `SettingWithCopyWarning`. To change `qc`, use `qc.loc[condition, \"column\"] = value`.",
            },
        },
    ],
    "walkthrough": {
        "intro": "This program checks ten batches against the specification, marks each one Release or Hold, and lists the Paracetamol batches that can go out.",
        "filename": "release_check.py",
        "code": WALK,
        "output": WALK_OUT,
        "steps": [
            {"line": None, "say": "This program applies the specification to every batch at once and decides which can be released.", "output": None, "audio": "step-01.mp3"},
            {"line": 4, "say": "The cleaned QC results: ten batches, with assay, dissolution and hardness. Lines sixteen to nineteen save them and read them into q c.", "output": None, "audio": "step-02.mp3", "vars": {"data": "the file's text, 11 lines", "qc": "a DataFrame, 10 rows x 5 columns"}},
            {"line": 20, "say": "The whole specification in one line. Assay between ninety five and a hundred and five, and, with the ampersand, dissolution at least eighty. in spec is True for each batch that meets both.", "output": None, "audio": "step-03.mp3", "vars": {"in_spec": "a mask: 6 True, 4 False"}},
            {"line": 21, "say": "A new status column, set to Release for every batch to begin with.", "output": None, "audio": "step-04.mp3"},
            {"line": 22, "say": "Tilde turns the mask around. loc picks the batches not in spec and sets their status to Hold.", "output": None, "audio": "step-05.mp3"},
            {"line": 23, "say": "loc again, this time to show the held batches with just the three columns that explain them. B one oh two and B one oh eight fail assay; B one oh three and B one oh six fail dissolution.", "output": HOLD, "audio": "step-06.mp3"},
            {"line": 24, "say": "value counts on the status column: six to release, four on hold.", "output": RELEASE_COUNTS, "audio": "step-07.mp3"},
            {"line": 25, "say": "Two conditions joined by the ampersand, each in its own brackets: Paracetamol, and released.", "output": None, "audio": "step-08.mp3", "vars": {"para": "a DataFrame, 3 rows x 6 columns"}},
            {"line": 26, "say": "Three Paracetamol batches can go out: B one oh one, B one oh five and B one oh nine.", "output": "Paracetamol to release: ['B101', 'B105', 'B109']", "audio": "step-09.mp3"},
        ],
        "keyTerms": [
            {"term": "df[[\"a\", \"b\"]]", "meaning": "A smaller table with only the listed columns."},
            {"term": "df[condition]", "meaning": "Only the rows where the condition is True."},
            {"term": "& / | / ~", "meaning": "and / or / not, for masks. Put each condition in brackets."},
            {"term": "s.between(low, high)", "meaning": "True where the value is inside the range, the ends included."},
            {"term": "s.isin([...])", "meaning": "True where the value is one of the items in the list."},
            {"term": "df.loc[rows, columns]", "meaning": "Select by labels or a mask; with = it sets those values."},
        ],
    },
    "errors": {
        "intro": "Both errors come from writing pandas as if it were plain Python.",
        "examples": [
            {
                "title": "Using and instead of &",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"assay\": [99.2, 94.1, 106.2], \"dissolution\": [92, 88, 76]})\nprint(qc[(qc[\"assay\"] >= 95) and (qc[\"dissolution\"] >= 80)])",
                "output": "ValueError: The truth value of a Series is ambiguous. Use a.empty, a.bool(), a.item(), a.any() or a.all().",
                "errorLine": 4,
                "md": "`and` needs a single True or False on each side, but each side here is a whole column of them, so Python cannot decide. Use `&`, which combines the two masks row by row: `(qc[\"assay\"] >= 95) & (qc[\"dissolution\"] >= 80)`. The same error comes from `or` (use `|`) and `not` (use `~`).",
            },
            {
                "title": "Two column names in single brackets",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"batch\": [\"B101\", \"B102\"], \"assay\": [99.2, 94.1]})\nprint(qc[\"batch\", \"assay\"])",
                "output": "KeyError: ('batch', 'assay')",
                "errorLine": 4,
                "md": "With single brackets, pandas looks for **one** column whose name is the pair `('batch', 'assay')`, and there is none. Several columns need a list inside the brackets: `qc[[\"batch\", \"assay\"]]`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Leaving out the brackets round each condition: `qc[qc[\"assay\"] < 95 | qc[\"assay\"] > 105]`",
            "see": "TypeError: Cannot perform 'ror_' with a dtyped [float64] array and scalar of type [bool]",
            "fix": "`|` is worked out before `<`. Bracket every condition: `(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)`.",
        },
        {
            "mistake": "Filtering for `\"metformin\"` when the table says `Metformin`",
            "see": "No error, but `Empty DataFrame` — no rows",
            "fix": "`==` needs an exact match, capitals included. Check the spelling with `qc[\"drug\"].unique()`, and tidy text first (4.4).",
        },
        {
            "mistake": "Setting values on a filtered table: `fails = qc[mask]` then `fails[\"status\"] = \"Fail\"`",
            "see": "A long `SettingWithCopyWarning`, and `qc` is unchanged",
            "fix": "Change the original with `.loc`: `qc.loc[mask, \"status\"] = \"Fail\"`.",
        },
        {
            "mistake": "Counting the matches with `len(mask)`",
            "see": "No error, but 10 every time, however many batches fail",
            "fix": "`len()` counts all the rows the mask covers. Count the Trues with `mask.sum()`, or the filtered rows with `len(qc[mask])`.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Two columns",
            "md": "Print only the **batch** and **dissolution** columns, for the **first 3** batches. The output must be exactly:",
            "expectedOutput": "  batch  dissolution\n0  B101           92\n1  B102           88\n2  B103           76",
            "starterCode": starter("# Print batch and dissolution for the first 3 batches"),
            "hints": [
                "Several columns need a list inside the brackets: qc[[\"batch\", \"dissolution\"]].",
                "print(qc[[\"batch\", \"dissolution\"]].head(3))",
            ],
            "solution": SETUP + "\n# Print batch and dissolution for the first 3 batches\nprint(qc[[\"batch\", \"dissolution\"]].head(3))",
            "check": {"type": "exactOutput", "mustContain": ["[[\"batch\", \"dissolution\"]]", "head(3)"]},
        },
        {
            "id": "t2",
            "title": "Dissolution failures",
            "md": "The dissolution limit is **at least 80**. Print the rows of the batches that are **below 80**, then **how many** there are. The output must be exactly:",
            "expectedOutput": table(2, 5) + "\n2",
            "starterCode": starter("# Make a mask for dissolution below 80\n\n# Print the failing rows\n\n# Print how many there are"),
            "hints": [
                "low = qc[\"dissolution\"] < 80 makes the mask.",
                "print(qc[low]), then print(low.sum())",
            ],
            "solution": SETUP + "\n# Make a mask for dissolution below 80\nlow = qc[\"dissolution\"] < 80\n# Print the failing rows\nprint(qc[low])\n# Print how many there are\nprint(low.sum())",
            "check": {"type": "exactOutput", "mustContain": ["< 80", ".sum()"]},
        },
        {
            "id": "t3",
            "title": "Outside the assay limits",
            "md": "Use **between()** and **~** to print the list of batch numbers whose assay is **outside 95 to 105**. The output must be exactly:",
            "expectedOutput": "['B102', 'B108']",
            "starterCode": starter("# Make a mask for assay inside 95 to 105\n\n# Print the batch numbers outside the limits"),
            "hints": [
                "ok = qc[\"assay\"].between(95, 105); ~ok is True for the batches outside.",
                "print(list(qc[~ok][\"batch\"]))",
            ],
            "solution": SETUP + "\n# Make a mask for assay inside 95 to 105\nok = qc[\"assay\"].between(95, 105)\n# Print the batch numbers outside the limits\nprint(list(qc[~ok][\"batch\"]))",
            "solutionNote": "`qc.loc[~ok, \"batch\"]` picks the same column in one step. Both give B102, too low at 94.1, and B108, too high at 106.2.",
            "check": {"type": "exactOutput", "mustContain": ["between(95, 105)", "~"]},
        },
        {
            "id": "t4",
            "title": "Flag the hard Metformin tablets",
            "md": "Make a **note** column that says `OK` for every batch. Then, with **.loc**, set it to `Check` for **Metformin** batches whose **hardness is above 7**. Print how many of each note there are. The output must be exactly:",
            "expectedOutput": "note\nOK       8\nCheck    2\nName: count, dtype: int64",
            "starterCode": starter("# A note column, OK for every batch\n\n# Check for Metformin with hardness above 7\n\n# Count the notes"),
            "hints": [
                "hard = (qc[\"drug\"] == \"Metformin\") & (qc[\"hardness\"] > 7)",
                "qc[\"note\"] = \"OK\", then qc.loc[hard, \"note\"] = \"Check\", then print(qc[\"note\"].value_counts())",
            ],
            "solution": SETUP + "\n# A note column, OK for every batch\nqc[\"note\"] = \"OK\"\n# Check for Metformin with hardness above 7\nhard = (qc[\"drug\"] == \"Metformin\") & (qc[\"hardness\"] > 7)\nqc.loc[hard, \"note\"] = \"Check\"\n# Count the notes\nprint(qc[\"note\"].value_counts())",
            "solutionNote": "B103 (7.4) and B107 (7.2) are flagged. B104 is Metformin too, but 7.0 is not above 7: `>` leaves the limit out, `>=` would include it.",
            "check": {"type": "exactOutput", "mustContain": [".loc[", "&"]},
        },
    ],
    "quiz": [
        {
            "q": "What does `qc[[\"batch\", \"assay\"]]` give you?",
            "options": ["The value in row batch, column assay", "A DataFrame with only the batch and assay columns", "A KeyError", "A Series named batch"],
            "answer": 1,
            "why": "The inner brackets make a list of names; a list of columns gives a smaller DataFrame.",
            "code": True,
        },
        {
            "q": "What is `qc[\"assay\"] < 95`?",
            "options": ["The batches with low assay", "One True or False", "A Series of True and False, one per batch", "The number of low batches"],
            "answer": 2,
            "why": "A comparison on a column gives a mask. Putting it inside qc[...] is what keeps the rows.",
        },
        {
            "q": "Which keeps the batches whose assay is below 95 **or** above 105?",
            "options": ["qc[(qc[\"assay\"] < 95) or (qc[\"assay\"] > 105)]", "qc[(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)]", "qc[qc[\"assay\"] < 95 | qc[\"assay\"] > 105]", "qc[(qc[\"assay\"] < 95) & (qc[\"assay\"] > 105)]"],
            "answer": 1,
            "why": "| means or, and each condition needs brackets. & would ask for both at once, which no value can be.",
            "code": True,
        },
        {
            "q": "A batch has an assay of exactly 105.0. Is `qc[\"assay\"].between(95, 105)` True for it?",
            "options": ["Yes, between() includes both ends", "No, 105 is the limit", "Only if it is a float", "It raises an error"],
            "answer": 0,
            "why": "between() includes both ends by default, as a pharmacopoeial range does.",
        },
        {
            "q": "`ok` is a mask of batches inside the limits. Which gives the batches outside them?",
            "options": ["qc[not ok]", "qc[-ok]", "qc[~ok]", "qc[!ok]"],
            "answer": 2,
            "why": "~ flips every True and False in a mask. not works only on a single True or False.",
            "code": True,
        },
        {
            "q": "Which line sets status to Hold for the failing batches in `qc` itself?",
            "options": ["qc[fail][\"status\"] = \"Hold\"", "qc.loc[fail, \"status\"] = \"Hold\"", "qc[\"status\"][fail] == \"Hold\"", "qc.iloc[fail] = \"Hold\""],
            "answer": 1,
            "why": ".loc[rows, column] = value changes the original table in just those rows.",
            "code": True,
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "What is boolean indexing (filtering) in pandas? Give an example.",
                "marks": 2,
                "md": "Boolean indexing selects the rows of a DataFrame where a condition is True. The condition makes a Series of True/False values (a mask), and the mask is placed inside the brackets:\n\n```python\nlow = df[df[\"assay\"] < 95]\n```\n\n`low` holds only the batches with assay below 95."
            },
            {
                "q": "Differentiate between loc and iloc.",
                "marks": 2,
                "md": "| `loc` | `iloc` |\n|---|---|\n| Selects by **label** (index names, column names) | Selects by **position** (0, 1, 2 ...) |\n| Accepts a boolean mask for rows | Works with integer positions |\n| `df.loc[2, \"assay\"]` | `df.iloc[2, 2]` |\n| Slice end is included | Slice end is excluded |",
            },
            {
                "q": "How do you combine two conditions while filtering a DataFrame?",
                "marks": 2,
                "md": "Use `&` for and, `|` for or and `~` for not, with each condition in brackets:\n\n```python\ndf[(df[\"drug\"] == \"Metformin\") & (df[\"dissolution\"] >= 80)]\n```\n\nPython's `and`/`or` cannot be used, because each side is a whole Series.",
            },
        ],
        "long": [
            {
                "q": "Explain the methods of selecting and filtering data in a pandas DataFrame, with examples.",
                "marks": 5,
                "md": "1. **One column** — `df[\"assay\"]` gives a Series.\n2. **Several columns** — `df[[\"batch\", \"assay\"]]` gives a DataFrame with those columns.\n3. **Filtering rows** — a condition makes a boolean mask: `df[\"assay\"] < 95`; `df[df[\"assay\"] < 95]` keeps the rows where it is True.\n4. **Combining conditions** — `&` (and), `|` (or), `~` (not), each condition in brackets: `df[(df[\"assay\"] < 95) | (df[\"assay\"] > 105)]`.\n5. **Ranges and lists** — `df[\"assay\"].between(95, 105)` (ends included); `df[\"drug\"].isin([\"Metformin\", \"Amoxicillin\"])`.\n6. **loc** — rows and columns by label or mask: `df.loc[df[\"dissolution\"] < 80, [\"batch\", \"dissolution\"]]`; also sets values: `df.loc[mask, \"status\"] = \"Fail\"`.\n7. **iloc** — by position: `df.iloc[0:3, 0:2]`.\n\nFiltering returns a new DataFrame; the original is unchanged unless values are set with `loc`.",
            },
            {
                "q": "Write a Python program to read QC results from `qc_batches.csv`, mark each batch Release if its assay is 95–105% and its dissolution is at least 80%, otherwise Hold, and display the held batches and the count of each status.",
                "marks": 5,
                "md": "```python\nimport pandas as pd\n\nqc = pd.read_csv(\"qc_batches.csv\")\n\nin_spec = qc[\"assay\"].between(95, 105) & (qc[\"dissolution\"] >= 80)\nqc[\"status\"] = \"Release\"\nqc.loc[~in_spec, \"status\"] = \"Hold\"\n\nprint(qc.loc[~in_spec, [\"batch\", \"assay\", \"dissolution\"]])\nprint(qc[\"status\"].value_counts())\n```\n\n**How it works**: `between()` and `>=` each make a mask; `&` combines them, so `in_spec` is True only when both limits are met. A new column is set to Release, then `loc` with `~in_spec` changes the failing rows to Hold. The last two lines show the held batches with the columns that explain them, and the number of each status.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 4.5 · Filtering and selecting",
        "children": [
            {"label": "Columns", "children": [{"label": "df[\"a\"] → Series"}, {"label": "df[[\"a\", \"b\"]] → table"}, {"label": "Order as listed"}]},
            {"label": "Mask", "children": [{"label": "df[\"a\"] < 95"}, {"label": "True / False per row"}, {"label": "mask.sum() counts"}]},
            {"label": "Filter", "children": [{"label": "df[mask]"}, {"label": "Labels kept"}, {"label": "Original unchanged"}]},
            {"label": "Combine", "children": [{"label": "& and, | or, ~ not"}, {"label": "Brackets round each"}, {"label": "between(), isin()"}]},
            {"label": ".loc", "children": [{"label": "loc[rows, cols]"}, {"label": "loc[mask, \"col\"] = value"}, {"label": "iloc = positions"}]},
        ],
    },
    "summary": [
        "`df[\"a\"]` selects one column (a Series); `df[[\"a\", \"b\"]]` selects several (a DataFrame).",
        "A condition such as `df[\"assay\"] < 95` makes a **mask**: True or False for every row. `mask.sum()` counts the Trues.",
        "`df[mask]` **filters**: it keeps only the True rows, with their labels, and leaves `df` unchanged.",
        "Combine masks with `&`, `|` and `~`, each condition in brackets; `between(low, high)` tests a range, ends included, and `isin([...])` tests a list.",
        "`df.loc[rows, columns]` selects by label or mask, and `df.loc[mask, \"col\"] = value` changes just those rows of the original table.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["pandas boolean indexing filter rows tutorial", "pandas loc iloc beginners"],
    },
    "animations": [
        {
            "id": "mask",
            "title": "A mask lets the right rows through",
            "afterExplanation": 2,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "col", "type": "card", "title": "qc[\"assay\"]", "icon": "\U0001f4ca", "color": "slate", "mono": True,
                 "lines": ["B101    99.2", "B102    94.1", "B103   101.5", "B108   106.2", "B110    96.4"],
                 "desktop": {"x": 40, "y": 24, "w": 300, "h": 186}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 168}},
                {"id": "m1", "type": "pill", "text": "between(95, 105) → True / False", "color": "indigo",
                 "desktop": {"x": 380, "y": 36, "w": 380, "h": 30}, "mobile": {"x": 16, "y": 192, "w": 328, "h": 30}},
                {"id": "m2", "type": "pill", "text": "~ok → the batches outside", "color": "amber",
                 "desktop": {"x": 380, "y": 84, "w": 380, "h": 30}, "mobile": {"x": 16, "y": 228, "w": 328, "h": 30}},
                {"id": "m3", "type": "pill", "text": "qc[~ok] → keep only those rows", "color": "rose",
                 "desktop": {"x": 380, "y": 132, "w": 380, "h": 30}, "mobile": {"x": 16, "y": 264, "w": 328, "h": 30}},
                {"id": "m4", "type": "pill", "text": "qc.loc[~ok, \"status\"] = \"Hold\"", "color": "emerald",
                 "desktop": {"x": 380, "y": 180, "w": 380, "h": 30}, "mobile": {"x": 16, "y": 300, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "Output",
                 "desktop": {"x": 40, "y": 240, "w": 720, "h": 200}, "mobile": {"x": 16, "y": 344, "w": 328, "h": 244}},
            ],
            "steps": [
                {"say": "Here is the assay column. The specification says ninety five to a hundred and five. Which batches meet it?", "audio": "anim-mask-01.mp3",
                 "actions": [{"do": "show", "target": "col"}, {"do": "show", "target": "out"}, {"do": "scanLines", "target": "col"}]},
                {"say": "between checks every value at once and gives back a True or False for each batch. That column of answers is the mask.", "audio": "anim-mask-02.mp3",
                 "actions": [{"do": "show", "target": "m1"}, {"do": "pulse", "target": "m1"}, {"do": "appendOutput", "target": "out", "text": "ok:  True False True False True"}]},
                {"say": "Tilde turns the mask around, so now True marks the batches outside the limits: B one oh two and B one oh eight.", "audio": "anim-mask-03.mp3",
                 "actions": [{"do": "show", "target": "m2"}, {"do": "pulse", "target": "m2"}, {"do": "highlightLine", "target": "col", "line": 1}, {"do": "appendOutput", "target": "out", "text": "~ok: False True False True False"}]},
                {"say": "Put the mask inside the brackets, and only the True rows come through. The table is filtered.", "audio": "anim-mask-04.mp3",
                 "actions": [{"do": "show", "target": "m3"}, {"do": "pulse", "target": "m3"}, {"do": "highlightLine", "target": "col", "line": 3}, {"do": "appendOutput", "target": "out", "text": "qc[~ok]: B102 94.1, B108 106.2"}]},
                {"say": "And with loc, the same mask chooses which rows to change: those two batches are marked Hold, and the rest stay Release.", "audio": "anim-mask-05.mp3",
                 "actions": [{"do": "show", "target": "m4"}, {"do": "pulse", "target": "m4"}, {"do": "appendOutput", "target": "out", "text": "status: B102 Hold, B108 Hold"}]},
                {"say": "Condition, mask, filter. No loop, no if, and the same three steps work on ten batches or ten thousand.", "audio": "anim-mask-06.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "10 batches checked in one line"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "4-5", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
