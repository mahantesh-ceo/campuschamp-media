"""Lesson 4.4 (English). Run to write content/bp101t/4-4/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of pandas 1.5.3 in Champ Lab (Pyodide 0.25.1). Every program changes a
# column before drop_duplicates(), or after reassigning qc = qc.drop_duplicates(), so pandas
# never prints a SettingWithCopyWarning into a student's output.
SETUP = '''import pandas as pd

# The QC lab's file, as it arrived
data = """batch,drug,assay,dissolution,hardness
B101,Paracetamol,99.2,92,6.1
B102,paracetamol,94.1,88,5.8
B103,Metformin ,101.5,76,7.4
B104,Metformin,100.3,85,7.0
B104,Metformin,100.3,85,7.0
B105,Paracetamol,103.8,pending,6.3
B106,Amoxicillin,98.7,,5.5
B107,Metformin,97.9,83,
B108,Paracetamol,102.2,90,6.6
"""
with open("qc_raw.csv", "w") as f:
    f.write(data)

qc = pd.read_csv("qc_raw.csv")
'''
COLS = "  batch         drug  assay dissolution  hardness"
ROWS = [
    "0  B101  Paracetamol   99.2          92       6.1",
    "1  B102  paracetamol   94.1          88       5.8",
    "2  B103   Metformin   101.5          76       7.4",
    "3  B104    Metformin  100.3          85       7.0",
    "4  B104    Metformin  100.3          85       7.0",
    "5  B105  Paracetamol  103.8     pending       6.3",
    "6  B106  Amoxicillin   98.7         NaN       5.5",
    "7  B107    Metformin   97.9          83       NaN",
    "8  B108  Paracetamol  102.2          90       6.6",
]


def table(*idx):
    return "\n".join([COLS] + [ROWS[i] for i in idx])


UNIQUE_RAW = "['Paracetamol', 'paracetamol', 'Metformin ', 'Metformin', 'Amoxicillin']"
UNIQUE = "['Paracetamol', 'Metformin', 'Amoxicillin']"
COUNTS = "drug\nParacetamol    4\nMetformin      3\nAmoxicillin    1\nName: count, dtype: int64"
MISSING = "batch          0\ndrug           0\nassay          0\ndissolution    2\nhardness       1\ndtype: int64"
DISSOLUTION = "0    92.0\n1    88.0\n2    76.0\n3    85.0\n4    85.0\n5     NaN\n6     NaN\n7    83.0\n8    90.0\nName: dissolution, dtype: float64"
FILLED = """  batch         drug  assay dissolution  hardness
6  B106  Amoxicillin   98.7         NaN       5.5
7  B107    Metformin   97.9          83       6.3
8  B108  Paracetamol  102.2          90       6.6"""

TO_NUM = "qc[\"dissolution\"] = pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")"
TIDY = "qc[\"drug\"] = qc[\"drug\"].str.strip().str.title()"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


C_LOOK = py(SETUP + "\nprint(qc)\nprint(list(qc[\"drug\"].unique()))")
O_LOOK = out(table(*range(9)) + "\n" + UNIQUE_RAW)
C_DUP = py(SETUP + "\nprint(qc.duplicated().sum())\nqc = qc.drop_duplicates()\nprint(qc.shape)\nprint(qc.tail(3))")
O_DUP = out("1\n(8, 5)\n" + table(6, 7, 8))
C_TEXT = py(SETUP + "\n" + TIDY + "\nprint(list(qc[\"drug\"].unique()))\n\nqc = qc.drop_duplicates()\nprint(qc[\"drug\"].value_counts())")
O_TEXT = out(UNIQUE + "\n" + COUNTS)
C_NUM = py(SETUP + "\nprint(qc[\"dissolution\"].dtype)\n" + TO_NUM + "\nprint(qc[\"dissolution\"].dtype)\nprint(qc[\"dissolution\"])")
O_NUM = out("object\nfloat64\n" + DISSOLUTION)
C_DROP = py(SETUP + "\n" + TO_NUM + "\nqc = qc.drop_duplicates()\nprint(qc.isna().sum())\n\nprint(len(qc.dropna()))\ntested = qc.dropna(subset=[\"dissolution\"])\nprint(len(tested))\nprint(round(tested[\"dissolution\"].mean(), 2))\nprint(round(qc[\"dissolution\"].mean(), 2))")
O_DROP = out(MISSING + "\n5\n6\n85.67\n85.67")
C_FILL = py(SETUP + "\nqc = qc.drop_duplicates()\nmiddle = qc[\"hardness\"].median()\nprint(middle)\nqc[\"hardness\"] = qc[\"hardness\"].fillna(middle)\nprint(qc.tail(3))")
O_FILL = out("6.3\n" + FILLED)

WALK = SETUP + TIDY + "\n" + TO_NUM + "\nqc = qc.drop_duplicates()\nprint(\"Batches:\", len(qc))\nprint(qc[\"drug\"].value_counts())\nprint(qc.isna().sum())\ntested = qc.dropna(subset=[\"dissolution\"])\nprint(\"Tested:\", len(tested), \"Mean:\", round(tested[\"dissolution\"].mean(), 2))\nqc.to_csv(\"qc_clean.csv\", index=False)\n"
WALK_OUT = "Batches: 8\n" + COUNTS + "\n" + MISSING + "\nTested: 6 Mean: 85.67"


def starter(ask, pre=""):
    return SETUP + pre + "\n" + ask + "\n"


L = {
    "id": "4-4",
    "course": "bp101t",
    "unit": "Unit IV",
    "unitTitle": "Data Handling with Pandas",
    "number": "4.4",
    "title": "Cleaning data and missing values",
    "minutes": 25,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "Real files arrive dirty",
        "md": "In 4.3 you inspected the QC lab's file and found what was wrong with it. Today a new file has arrived, and it has every problem a real one has. One batch was typed twice. One drug name is in small letters and another has a space after it, so pandas sees five drugs where there are three. The dissolution column has the word `pending` in it, so pandas read the whole column as text. And two cells are simply empty.\n\nNone of these raises an error. Each one quietly changes the answer: the duplicate counts a batch twice, the spellings split one drug into two, the text stops you taking an average at all.\n\n**Cleaning** is fixing these in code, one line per problem, so the fix is recorded and can be run again on next month's file.",
    },
    "learn": [
        "How to find and remove repeated rows with **duplicated()** and **drop_duplicates()**",
        "How to tidy text with **.str.strip()** and **.str.title()** so every drug has one spelling",
        "How **pd.to_numeric()** turns a column with words in it into numbers, and what becomes of the words",
        "How to handle **missing values** with **dropna()** and **fillna()**, and when filling a value is not allowed",
    ],
    "explanation": [
        {
            "heading": "Four problems in one file",
            "md": "Here is the file as it arrived. It is small enough to print whole, and the second print lists every different drug name in it.\n\n" + C_LOOK + "\n" + O_LOOK + "\n\nCount the problems:\n\n1. **A duplicate.** Rows 3 and 4 are the same batch, B104, typed twice.\n2. **Untidy text.** `paracetamol` has a small p, and `Metformin ` has a space after it — you can only see it inside the quotes of the list. To pandas those are different drugs, so five names stand for three drugs.\n3. **A word in a number column.** B105's dissolution is `pending`: the test has not been done yet. Because of that one word, the whole column is text, and its numbers print without the `.0` that 4.3's float columns had.\n4. **Missing values.** B106 has no dissolution result and B107 no hardness: `NaN`.\n\nThe rest of this lesson fixes them in that order.",
            "callout": {
                "type": "definition",
                "title": "Data cleaning",
                "md": "**Data cleaning** means correcting a dataset's problems — duplicates, inconsistent text, wrong types and missing values — before you analyse it. Doing it in code, not by editing the file by hand, leaves a record of every change, and the same program cleans next month's file.",
            },
        },
        {
            "heading": "Duplicates: duplicated() and drop_duplicates()",
            "md": "`duplicated()` marks each row that is an exact copy of an earlier one with True, so `.sum()` counts the copies. `drop_duplicates()` returns the table without them, keeping the first.\n\n" + C_DUP + "\n" + O_DUP + "\n\nNine rows become eight. Look at the index in the last print: 6, 7, 8 — and if you printed the whole table you would see that label 4 is gone. pandas keeps each row's original label, so the numbers no longer run 0 to 7 without a gap. That is fine; labels are names, not positions.\n\nLike most pandas methods, `drop_duplicates()` does **not** change `qc`. It gives you a new table, and `qc = ...` is what keeps it.",
            "callout": {
                "type": "tip",
                "title": "Exact copies only",
                "md": "`drop_duplicates()` removes a row only if **every** column matches. If B104 had been typed a second time as `metformin`, it would not count as a copy. So tidy the text first, as the walkthrough below does. To treat any repeat of the same batch number as a duplicate, whatever else differs, use `qc.drop_duplicates(subset=[\"batch\"])`.",
            },
        },
        {
            "heading": "Tidy the text: .str.strip() and .str.title()",
            "md": "Python strings have `strip()` and `title()`, from Unit I. A column is not a string, but its `.str` part applies a string method to **every value** in it at once.\n\n" + C_TEXT + "\n" + O_TEXT + "\n\n`.str.strip()` removes spaces at the start and end of each name, so `Metformin ` becomes `Metformin`. `.str.title()` gives each word a capital first letter, so `paracetamol` becomes `Paracetamol`. Five names become the three real drugs, and with the duplicate dropped `value_counts()` now counts what is really there: four Paracetamol batches, three Metformin, one Amoxicillin.\n\nThe result is put back into the same column with `qc[\"drug\"] = ...`; without that, the tidy names would be printed once and lost.",
            "callout": {
                "type": "definition",
                "title": "The .str accessor",
                "md": "`column.str.method()` runs a string method on every value of a text column and returns a new column. `.str.strip()`, `.str.lower()`, `.str.upper()`, `.str.title()` and `.str.replace(\"old\", \"new\")` are the ones you will use most.",
            },
        },
        {
            "heading": "Words in a number column: pd.to_numeric()",
            "md": "`dissolution` is text because of one word. `pd.to_numeric()` converts a column to numbers, and `errors=\"coerce\"` tells it what to do with anything that is not a number: turn it into `NaN`.\n\n" + C_NUM + "\n" + O_NUM + "\n\nThe column is `float64` now, so you can average it. `pending` at label 5 has become `NaN`, and so the column has **two** missing values: B105's, which was not tested yet, and B106's, which was empty in the file.\n\nWithout `errors=\"coerce\"`, `pd.to_numeric()` stops at `pending` with an error, and so does `astype(float)`. That error is useful: it tells you exactly which word was in the way.",
            "callout": {
                "type": "warning",
                "title": "Look before you coerce",
                "md": "`errors=\"coerce\"` turns **every** non-number into `NaN`, including ones that meant something. `pending` means \"test not done\"; `<LOQ` means \"below the limit of quantitation\", which is a real result. Print the column's `unique()` values first, and decide about each word before you let them all become blanks.",
            },
        },
        {
            "heading": "Missing values, choice 1: dropna()",
            "md": "With the dissolution column converted and the duplicate gone, there are three gaps. `dropna()` removes rows that have them.\n\n" + C_DROP + "\n" + O_DROP + "\n\n`qc.dropna()` drops every row with a gap in **any** column, and only 5 of 8 batches survive. B107 is gone too, although its dissolution result, 83, was perfectly good; only its hardness was missing. `dropna(subset=[\"dissolution\"])` looks only at that column and keeps all 6 batches that were tested.\n\nThe last two lines give the same mean. pandas' `mean()` already skips `NaN`, so you do not need to drop anything to average a column. You need `dropna()` when the **count** matters — \"6 batches tested\" — or when every row you keep must be complete.",
            "callout": {
                "type": "tip",
                "title": "Drop as little as you can",
                "md": "Always ask which column you need. `dropna(subset=[\"column\"])` loses only the rows that are missing **that** value; a bare `dropna()` throws away good results because of a gap somewhere else in the row.",
            },
        },
        {
            "heading": "Missing values, choice 2: fillna()",
            "md": "Instead of removing a row, `fillna()` puts a value into its gaps. A common choice is the column's median, the middle value, which an unusual batch cannot drag the way it drags a mean.\n\n" + C_FILL + "\n" + O_FILL + "\n\nThe median hardness of the other seven batches is 6.3 kp, and B107's gap now holds 6.3. The table has no gap in hardness, so every row can go into a calculation that needs a value. Look at B106 above: its dissolution is still `NaN`, because only the hardness column was filled.\n\nYou can fill with any value: `fillna(0)` for a stock count where blank really means none, `fillna(\"not recorded\")` for a text column, or the mean.",
            "callout": {
                "type": "warning",
                "title": "Never fill a result in a QC record",
                "md": "6.3 is an estimate. Nobody measured B107's hardness. In a batch record or a report that a regulator may read, a filled-in number is invented data and a data-integrity failure: the honest entry is missing, and the batch is tested again. Use `fillna()` only on a copy made for analysis, such as a chart or a trend, and say in the report that you filled values and how.",
            },
        },
    ],
    "walkthrough": {
        "intro": "This program cleans the QC lab's file from start to finish — names, numbers, duplicate — then reports what is still missing and saves a clean copy.",
        "filename": "clean_qc.py",
        "code": WALK,
        "output": WALK_OUT,
        "steps": [
            {"line": None, "say": "This program takes the QC lab's untidy file, fixes it one problem per line, and saves a clean copy.", "output": None, "audio": "step-01.mp3"},
            {"line": 4, "say": "The file's text: nine rows, with a duplicate B one oh four, two untidy drug names, the word pending, and two empty cells. Lines fifteen to eighteen save it and read it into q c.", "output": None, "audio": "step-02.mp3", "vars": {"data": "the file's text, 10 lines", "qc": "a DataFrame, 9 rows x 5 columns"}},
            {"line": 19, "say": "First the names. str dot strip removes the stray spaces, str dot title capitalises each word, and the result goes back into the drug column.", "output": None, "audio": "step-03.mp3"},
            {"line": 20, "say": "to numeric with errors coerce makes dissolution a number column. The word pending becomes NaN.", "output": None, "audio": "step-04.mp3"},
            {"line": 21, "say": "drop duplicates removes the second B one oh four. The names were tidied first, so a copy spelt differently could not have slipped through.", "output": None, "audio": "step-05.mp3", "vars": {"qc": "a DataFrame, 8 rows x 5 columns"}},
            {"line": 22, "say": "Eight batches, each counted once.", "output": "Batches: 8", "audio": "step-06.mp3"},
            {"line": 23, "say": "value counts now finds three drugs, not five: four Paracetamol, three Metformin, one Amoxicillin.", "output": COUNTS, "audio": "step-07.mp3"},
            {"line": 24, "say": "Two dissolution results and one hardness result are missing. Cleaning does not make them appear; it makes them visible.", "output": MISSING, "audio": "step-08.mp3"},
            {"line": 25, "say": "dropna with subset dissolution keeps the six batches that have a dissolution result, and nothing else is lost.", "output": None, "audio": "step-09.mp3", "vars": {"tested": "a DataFrame, 6 rows x 5 columns"}},
            {"line": 26, "say": "Six batches tested, with a mean dissolution of eighty five point six seven percent.", "output": "Tested: 6 Mean: 85.67", "audio": "step-10.mp3"},
            {"line": 27, "say": "Finally, to csv saves the clean table under a new name. The raw file stays exactly as the lab sent it.", "output": None, "audio": "step-11.mp3"},
        ],
        "keyTerms": [
            {"term": "df.drop_duplicates()", "meaning": "The table without rows that copy an earlier row exactly."},
            {"term": "s.str.strip() / s.str.title()", "meaning": "Remove spaces at the ends / capitalise each word, for every value in a text column."},
            {"term": "pd.to_numeric(s, errors=\"coerce\")", "meaning": "Convert a column to numbers; anything that is not a number becomes NaN."},
            {"term": "df.dropna(subset=[...])", "meaning": "The table without rows that are missing a value in the listed columns."},
            {"term": "s.fillna(value)", "meaning": "The column with every NaN replaced by the value."},
        ],
    },
    "errors": {
        "intro": "Both errors come from treating a whole column as if it were one value.",
        "examples": [
            {
                "title": "Converting a column that has a word in it",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"dissolution\": [\"92\", \"88\", \"pending\"]})\nqc[\"dissolution\"] = qc[\"dissolution\"].astype(float)",
                "output": "ValueError: could not convert string to float: 'pending'",
                "errorLine": 4,
                "md": "`astype(float)` has to convert every value, and `pending` is not a number. The message names the word that stopped it, which is the first thing to know. Decide what that word means; if it should become a blank, use `pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")`.",
            },
            {
                "title": "Using a string method without .str",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"drug\": [\"Metformin \", \"paracetamol\"]})\nqc[\"drug\"] = qc[\"drug\"].strip()",
                "output": "AttributeError: 'Series' object has no attribute 'strip'",
                "errorLine": 4,
                "md": "`strip()` belongs to a single string, and `qc[\"drug\"]` is a whole column, a Series. Put `.str` in between so the method runs on every value: `qc[\"drug\"].str.strip()`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Writing `qc.dropna()` or `qc.drop_duplicates()` on a line by itself",
            "see": "No error, but `isna().sum()` and `shape` show nothing has changed",
            "fix": "These methods return a **new** table. Keep it: `qc = qc.dropna(subset=[\"dissolution\"])`.",
        },
        {
            "mistake": "Using a bare `dropna()` when only one column matters",
            "see": "No error, but batches with good results disappear: 8 become 5",
            "fix": "Name the column: `dropna(subset=[\"dissolution\"])` drops only the rows missing that value.",
        },
        {
            "mistake": "Tidying with `.str.title()` but not `.str.strip()`",
            "see": "No error, but `value_counts()` still shows `Metformin` twice",
            "fix": "A trailing space is invisible in a table. Strip first, then fix the case: `.str.strip().str.title()`, and check with `list(column.unique())`.",
        },
        {
            "mistake": "Filling missing QC results with the mean or median in a record",
            "see": "No error, and the report looks complete — with numbers nobody measured",
            "fix": "Leave a missing result missing, and retest. Fill only in a copy used for analysis, and say so.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Remove the duplicate",
            "md": "Print **how many** rows are duplicates, then remove them, keeping the result in `qc`, and print the new **shape**. The output must be exactly:",
            "expectedOutput": "1\n(8, 5)",
            "starterCode": starter("# Print the number of duplicate rows\n\n# Remove them\n\n# Print the shape"),
            "hints": [
                "duplicated() gives True for each copy; .sum() counts the Trues.",
                "print(qc.duplicated().sum()), then qc = qc.drop_duplicates(), then print(qc.shape)",
            ],
            "solution": SETUP + "\n# Print the number of duplicate rows\nprint(qc.duplicated().sum())\n# Remove them\nqc = qc.drop_duplicates()\n# Print the shape\nprint(qc.shape)",
            "check": {"type": "exactOutput", "mustContain": ["duplicated()", "drop_duplicates()"]},
        },
        {
            "id": "t2",
            "title": "One spelling per drug",
            "md": "The starter prints the names as they arrived. Tidy the **drug** column so the spaces at the ends are gone and every name starts with a capital letter. Then print the list of different names again. The output must be exactly:",
            "expectedOutput": UNIQUE_RAW + "\n" + UNIQUE,
            "starterCode": starter("# Tidy the drug names\n\n# Print the different names", "\n# The names as they arrived\nprint(list(qc[\"drug\"].unique()))\n"),
            "hints": [
                "Use .str.strip() and .str.title() on qc[\"drug\"], and put the result back in qc[\"drug\"].",
                "qc[\"drug\"] = qc[\"drug\"].str.strip().str.title(), then print(list(qc[\"drug\"].unique()))",
            ],
            "solution": SETUP + "\n# The names as they arrived\nprint(list(qc[\"drug\"].unique()))\n\n# Tidy the drug names\n" + TIDY + "\n# Print the different names\nprint(list(qc[\"drug\"].unique()))",
            "check": {"type": "exactOutput", "mustContain": [".str.strip()", ".str.title()"]},
        },
        {
            "id": "t3",
            "title": "Make dissolution a number",
            "md": "Convert the **dissolution** column to numbers, turning anything that is not a number into `NaN`. Then print the column's **type** and how many values in it are **missing**. The output must be exactly:",
            "expectedOutput": "float64\n2",
            "starterCode": starter("# Convert dissolution to numbers\n\n# Print its type\n\n# Print how many values are missing"),
            "hints": [
                "pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\"), put back into qc[\"dissolution\"].",
                "Then print(qc[\"dissolution\"].dtype) and print(qc[\"dissolution\"].isna().sum())",
            ],
            "solution": SETUP + "\n# Convert dissolution to numbers\n" + TO_NUM + "\n# Print its type\nprint(qc[\"dissolution\"].dtype)\n# Print how many values are missing\nprint(qc[\"dissolution\"].isna().sum())",
            "solutionNote": "Two are missing, not one: the empty cell, and `pending`, which coerce turned into NaN. Knowing which is which matters — B105 still has to be tested.",
            "check": {"type": "exactOutput", "mustContain": ["to_numeric(", "coerce"]},
        },
        {
            "id": "t4",
            "title": "Fill the hardness gap for a chart",
            "md": "You are preparing a hardness chart, and every batch needs a value on it. The duplicate is already removed. Find the **median** hardness, print it, fill the gap with it, and print how many hardness values are still missing. The output must be exactly:",
            "expectedOutput": "6.3\n0",
            "starterCode": starter("# Find and print the median hardness\n\n# Fill the gap with it\n\n# Print how many hardness values are missing", "qc = qc.drop_duplicates()\n"),
            "hints": [
                "middle = qc[\"hardness\"].median()",
                "qc[\"hardness\"] = qc[\"hardness\"].fillna(middle), then print(qc[\"hardness\"].isna().sum())",
            ],
            "solution": SETUP + "qc = qc.drop_duplicates()\n\n# Find and print the median hardness\nmiddle = qc[\"hardness\"].median()\nprint(middle)\n# Fill the gap with it\nqc[\"hardness\"] = qc[\"hardness\"].fillna(middle)\n# Print how many hardness values are missing\nprint(qc[\"hardness\"].isna().sum())",
            "solutionNote": "Remove the duplicate first and the median is 6.3; leave B104 in twice and it becomes 6.45. Cleaning order changes the numbers. And the chart's caption should say that one point is an estimate.",
            "check": {"type": "exactOutput", "mustContain": ["median()", "fillna("]},
        },
    ],
    "quiz": [
        {
            "q": "Which rows does `qc.drop_duplicates()` remove?",
            "options": ["Every row with a missing value", "Rows that match an earlier row in every column", "Rows with the same drug name", "The first copy of each repeated row"],
            "answer": 1,
            "why": "It removes exact copies and keeps the first one. Use subset=[\"batch\"] to compare one column only.",
        },
        {
            "q": "A drug column holds the value `\" paracetamol \"`. What does `.str.strip().str.title()` turn it into?",
            "options": ["\"paracetamol\"", "\"Paracetamol\"", "\" Paracetamol \"", "\"PARACETAMOL\""],
            "answer": 1,
            "why": "strip removes the spaces at both ends; title capitalises the first letter of each word.",
            "code": True,
        },
        {
            "q": "`pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")` meets the word `pending`. What happens?",
            "options": ["It raises a ValueError", "It becomes 0", "It becomes NaN", "The row is deleted"],
            "answer": 2,
            "why": "coerce turns anything that is not a number into NaN, so look at the words before you coerce.",
        },
        {
            "q": "8 batches: two are missing dissolution and a different one is missing hardness. How many rows does `qc.dropna()` keep?",
            "options": ["8", "6", "5", "3"],
            "answer": 2,
            "why": "A bare dropna() removes a row with a gap in any column: three rows go, five stay.",
        },
        {
            "q": "Which line keeps every batch that has a dissolution result, even if its hardness is missing?",
            "options": ["qc.dropna()", "qc.dropna(subset=[\"dissolution\"])", "qc.fillna(\"dissolution\")", "qc[\"dissolution\"].dropna(subset=True)"],
            "answer": 1,
            "why": "subset makes dropna look only at the columns you list.",
            "code": True,
        },
        {
            "q": "B107's hardness was never measured. In the batch record, what should you do?",
            "options": ["Fill it with the median", "Fill it with the mean", "Leave it missing and have the batch tested", "Delete B107 from the record"],
            "answer": 2,
            "why": "A filled value is an estimate. In a record it is invented data; fill only in an analysis copy, and say so.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "Differentiate between dropna() and fillna().",
                "marks": 2,
                "md": "| `dropna()` | `fillna()` |\n|---|---|\n| Removes rows (or columns) that have missing values | Replaces missing values with a given value |\n| The table gets smaller | The table keeps its size |\n| `df.dropna(subset=[\"col\"])` | `df[\"col\"].fillna(df[\"col\"].median())` |\n| Loses data | Adds estimated data |",
            },
            {
                "q": "How do you find and remove duplicate rows in a DataFrame?",
                "marks": 2,
                "md": "```python\nprint(df.duplicated().sum())\ndf = df.drop_duplicates()\n```\n\n`duplicated()` gives True for each row that copies an earlier one, so `.sum()` counts them; `drop_duplicates()` returns the table without them, keeping the first copy. `subset=[\"column\"]` compares only the listed columns.",
            },
            {
                "q": "What is the use of pd.to_numeric() with errors=\"coerce\"?",
                "marks": 2,
                "md": "`pd.to_numeric()` converts a column to numbers. With `errors=\"coerce\"`, any value that cannot be converted, such as the text `pending`, becomes `NaN` instead of raising an error. It is used when a number column was read as text (`object`) because of a few non-numeric entries.",
            },
        ],
        "long": [
            {
                "q": "What are missing values? Explain how to detect and handle them in pandas, with examples.",
                "marks": 5,
                "md": "A **missing value** is a cell with no data, such as a test not performed. pandas shows it as **NaN** (Not a Number).\n\n**Detecting**\n- `df.isna()` — True for each missing cell; `df.isna().sum()` — the count per column.\n- `df.info()` — non-null count of each column; fewer than the number of rows means gaps.\n\n**Handling**\n1. **Removing** — `df.dropna()` removes every row with a gap in any column; `df.dropna(subset=[\"dissolution\"])` only those missing that value. Simple, but data is lost.\n2. **Filling** — `df[\"hardness\"].fillna(value)` replaces gaps with a constant (`fillna(0)`), the mean, or the median (`fillna(df[\"hardness\"].median())`, which outliers affect less).\n3. **Leaving them** — `mean()`, `sum()` and `count()` skip NaN by default.\n\n**Note**: filled values are estimates. In pharmaceutical records, results must not be invented; filling is used only for analysis, and is reported.",
            },
            {
                "q": "Write a Python program to clean a QC dataset `qc_raw.csv`: standardise the drug names, convert dissolution to numbers, remove duplicate rows, report missing values, and save the result.",
                "marks": 5,
                "md": "```python\nimport pandas as pd\n\nqc = pd.read_csv(\"qc_raw.csv\")\n\nqc[\"drug\"] = qc[\"drug\"].str.strip().str.title()\nqc[\"dissolution\"] = pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")\nqc = qc.drop_duplicates()\n\nprint(\"Batches:\", len(qc))\nprint(qc[\"drug\"].value_counts())\nprint(qc.isna().sum())\n\nqc.to_csv(\"qc_clean.csv\", index=False)\n```\n\n**Steps**: `.str.strip().str.title()` gives each drug one spelling; `pd.to_numeric(..., errors=\"coerce\")` makes dissolution numeric and turns text into NaN; `drop_duplicates()` removes repeated rows (after the text is tidied, so differently-typed copies match); `isna().sum()` reports what is still missing; `to_csv` saves a new file and keeps the raw one unchanged.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 4.4 · Cleaning data",
        "children": [
            {"label": "Duplicates", "children": [{"label": "duplicated().sum()"}, {"label": "drop_duplicates()"}, {"label": "subset=[\"batch\"]"}]},
            {"label": "Text", "children": [{"label": ".str.strip()"}, {"label": ".str.title()"}, {"label": "Check unique()"}]},
            {"label": "Numbers", "children": [{"label": "astype fails on words"}, {"label": "to_numeric(errors=\"coerce\")"}, {"label": "Word → NaN"}]},
            {"label": "dropna()", "children": [{"label": "Any gap → row gone"}, {"label": "subset=[\"col\"]"}, {"label": "mean() skips NaN"}]},
            {"label": "fillna()", "children": [{"label": "Value, mean, median"}, {"label": "Analysis copy only"}, {"label": "Never in a record"}]},
        ],
    },
    "summary": [
        "**Cleaning** fixes a table's problems in code, so every change is recorded and can be repeated on the next file.",
        "`duplicated().sum()` counts repeated rows and `drop_duplicates()` removes them; tidy the text first so copies match.",
        "`.str.strip().str.title()` gives every value in a text column one spelling; check with `list(column.unique())`.",
        "`pd.to_numeric(column, errors=\"coerce\")` turns a text column into numbers, and every word into `NaN` — so look at the words first.",
        "`dropna(subset=[...])` removes rows missing the values you need; `fillna()` puts in an estimate, which is allowed in an analysis copy and never in a QC record.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["pandas dropna fillna tutorial", "pandas data cleaning drop_duplicates to_numeric beginners"],
    },
    "animations": [
        {
            "id": "clean",
            "title": "Four problems, four lines",
            "afterExplanation": 5,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "file", "type": "card", "title": "qc_raw.csv", "icon": "\U0001f9f9", "color": "slate", "mono": True,
                 "lines": ["batch,drug,assay,dissolution,hardness", "B102,paracetamol,94.1,88,5.8", "B103,Metformin ,101.5,76,7.4", "B104,Metformin,100.3,85,7.0", "B104,Metformin,100.3,85,7.0", "B105,Paracetamol,103.8,pending,6.3"],
                 "desktop": {"x": 40, "y": 24, "w": 390, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "p1", "type": "pill", "text": ".str.strip().str.title() · one spelling", "color": "indigo",
                 "desktop": {"x": 450, "y": 30, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "p2", "type": "pill", "text": "to_numeric(coerce) · word → NaN", "color": "amber",
                 "desktop": {"x": 450, "y": 76, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 232, "w": 328, "h": 30}},
                {"id": "p3", "type": "pill", "text": "drop_duplicates() · count once", "color": "emerald",
                 "desktop": {"x": 450, "y": 122, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 268, "w": 328, "h": 30}},
                {"id": "p4", "type": "pill", "text": "dropna(subset) · fillna() · the gaps", "color": "rose",
                 "desktop": {"x": 450, "y": 168, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 304, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "Output",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 346, "w": 328, "h": 242}},
            ],
            "steps": [
                {"say": "Inspection found four problems in the QC file. Clean them one at a time, each with one line of code.", "audio": "anim-clean-01.mp3",
                 "actions": [{"do": "show", "target": "file"}, {"do": "show", "target": "out"}, {"do": "scanLines", "target": "file"}]},
                {"say": "First the names. strip removes the space after Metformin, and title gives paracetamol its capital P. Now each drug has one spelling.", "audio": "anim-clean-02.mp3",
                 "actions": [{"do": "show", "target": "p1"}, {"do": "pulse", "target": "p1"}, {"do": "highlightLine", "target": "file", "line": 1}, {"do": "appendOutput", "target": "out", "text": "drug: Paracetamol, Metformin, Amoxicillin"}]},
                {"say": "Next, the word pending in a number column. to numeric with errors coerce turns it into NaN, and dissolution becomes a number column.", "audio": "anim-clean-03.mp3",
                 "actions": [{"do": "show", "target": "p2"}, {"do": "pulse", "target": "p2"}, {"do": "highlightLine", "target": "file", "line": 5}, {"do": "appendOutput", "target": "out", "text": "dissolution: object → float64"}]},
                {"say": "B one oh four was typed twice. drop duplicates keeps the first copy, so the batch is counted once.", "audio": "anim-clean-04.mp3",
                 "actions": [{"do": "show", "target": "p3"}, {"do": "pulse", "target": "p3"}, {"do": "highlightLine", "target": "file", "line": 4}, {"do": "appendOutput", "target": "out", "text": "rows: 9 → 8"}]},
                {"say": "Last, the gaps. dropna with a subset leaves out only the batches missing a result. fillna puts in an estimate, but only in a copy for analysis, never in a record.", "audio": "anim-clean-05.mp3",
                 "actions": [{"do": "show", "target": "p4"}, {"do": "pulse", "target": "p4"}, {"do": "appendOutput", "target": "out", "text": "dissolution tested: 6 of 8"}]},
                {"say": "The table can now be trusted. Save it under a new name, and keep the raw file exactly as it came.", "audio": "anim-clean-06.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "saved qc_clean.csv"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "4-4", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
