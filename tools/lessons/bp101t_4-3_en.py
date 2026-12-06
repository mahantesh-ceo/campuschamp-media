"""Lesson 4.3 (English). Run to write content/bp101t/4-3/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of pandas 1.5.3 in Champ Lab (Pyodide 0.25.1). Only info()'s memory line
# differs on a 64-bit laptop, and the lesson says so where it is shown.
SETUP = '''import pandas as pd

# The QC lab's results for eight batches
data = """batch,drug,assay,dissolution,hardness
B101,Paracetamol,99.2,92,6.1
B102,Paracetamol,94.1,88,5.8
B103,Metformin,101.5,76,7.4
B104,Metformin,100.3,85,7.0
B105,Paracetamol,103.8,90,6.3
B106,Amoxicillin,98.7,,5.5
B107,Metformin,97.9,83,7.2
B108,Amoxicillin,102.2,91,
"""
with open("qc_batches.csv", "w") as f:
    f.write(data)

qc = pd.read_csv("qc_batches.csv")
'''
COLS = "  batch         drug  assay  dissolution  hardness"
ROWS = [
    "0  B101  Paracetamol   99.2         92.0       6.1",
    "1  B102  Paracetamol   94.1         88.0       5.8",
    "2  B103    Metformin  101.5         76.0       7.4",
    "3  B104    Metformin  100.3         85.0       7.0",
    "4  B105  Paracetamol  103.8         90.0       6.3",
    "5  B106  Amoxicillin   98.7          NaN       5.5",
    "6  B107    Metformin   97.9         83.0       7.2",
    "7  B108  Amoxicillin  102.2         91.0       NaN",
]


def table(*idx):
    return "\n".join([COLS] + [ROWS[i] for i in idx])


DTYPES = "batch           object\ndrug            object\nassay          float64\ndissolution    float64\nhardness       float64\ndtype: object"
INFO = """<class 'pandas.DataFrame'>
RangeIndex: 8 entries, 0 to 7
Data columns (total 5 columns):
 #   Column       Non-Null Count  Dtype  
---  ------       --------------  -----  
 0   batch        8 non-null      object 
 1   drug         8 non-null      object 
 2   assay        8 non-null      float64
 3   dissolution  7 non-null      float64
 4   hardness     7 non-null      float64
dtypes: float64(3), object(2)
memory usage: 328.0+ bytes"""
DESCRIBE = """        assay  dissolution  hardness
count    8.00         7.00      7.00
mean    99.71        86.43      6.47
std      2.99         5.62      0.73
min     94.10        76.00      5.50
25%     98.50        84.00      5.95
50%     99.75        88.00      6.30
75%    101.68        90.50      7.10
max    103.80        92.00      7.40"""
ASSAY_DESC = "count      8.00\nmean      99.71\nstd        2.99\nmin       94.10\n25%       98.50\n50%       99.75\n75%      101.68\nmax      103.80\nName: assay, dtype: float64"
COUNTS = "drug\nParacetamol    3\nMetformin      3\nAmoxicillin    2\nName: count, dtype: int64"
MISSING = "batch          0\ndrug           0\nassay          0\ndissolution    1\nhardness       1\ndtype: int64"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


C_HEAD = py(SETUP + "\nprint(qc.head())\nprint(qc.tail(2))")
O_HEAD = out(table(0, 1, 2, 3, 4) + "\n" + table(6, 7))
C_TYPES = py(SETUP + "\nprint(qc.shape)\nprint(list(qc.columns))\nprint(qc.dtypes)")
O_TYPES = out("(8, 5)\n['batch', 'drug', 'assay', 'dissolution', 'hardness']\n" + DTYPES)
C_INFO = py(SETUP + "\nqc.info()")
O_INFO = out(INFO)
C_DESC = py(SETUP + "\nprint(qc.describe().round(2))")
O_DESC = out(DESCRIBE)
C_COUNT = py(SETUP + "\nprint(qc[\"drug\"].value_counts())\nprint(qc[\"drug\"].nunique())\nprint(qc.isna().sum())")
O_COUNT = out(COUNTS + "\n3\n" + MISSING)

WALK = SETUP + "print(\"Rows, columns:\", qc.shape)\nprint(qc.head(3))\nprint(qc[\"drug\"].value_counts())\nprint(qc.isna().sum())\n"
WALK_OUT = "Rows, columns: (8, 5)\n" + table(0, 1, 2) + "\n" + COUNTS + "\n" + MISSING


def starter(ask):
    return SETUP + "\n" + ask + "\n"


L = {
    "id": "4-3",
    "course": "bp101t",
    "unit": "Unit IV",
    "unitTitle": "Data Handling with Pandas",
    "number": "4.3",
    "title": "Inspecting data",
    "minutes": 22,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "Look before you calculate",
        "md": "A pharmacist does not dispense from a bottle without reading the label. The name, the strength, the batch and the expiry come first, and only then the count. A dataset deserves the same respect.\n\nIn 4.2 you learnt to read the QC lab's file in one line. The danger now is that one line makes it easy to jump straight to an average. But the file may have a batch with no dissolution result, a column of numbers that pandas read as text, or a value nobody typed. An average of that is a confident wrong answer.\n\nThis lesson is the label-reading: a handful of commands that tell you, in under a minute, what is in a table and what is wrong with it, **before** you calculate anything.",
    },
    "learn": [
        "How to look at the first and last rows with **head()** and **tail()**",
        "How to read a table's size, column names and column types with **shape**, **columns** and **dtypes**",
        "How **info()** and **describe()** summarise a whole table on one screen, and what their numbers reveal",
        "How to count categories with **value_counts()** and find **missing values** with **isna().sum()**",
    ],
    "explanation": [
        {
            "heading": "First look: head() and tail()",
            "md": "The QC lab has sent results for eight batches: assay, dissolution and tablet hardness. The `data` text is the file's contents, written here so the program has a file to read. Before anything else, look at the top and the bottom.\n\n" + C_HEAD + "\n" + O_HEAD + "\n\n`head()` shows the first five rows, `tail(2)` the last two; put any number in the brackets. The bottom of a file is where problems hide: a half-filled last row, a total someone typed under the data, a blank line. Here it already shows one: B108 has `NaN` for hardness — pandas' mark for a **missing** value.",
            "callout": {
                "type": "tip",
                "title": "Never print the whole table",
                "md": "A real QC export has thousands of rows. `print(qc)` on it shows the first and last few with `...` in between, and it is easy to believe you have seen everything. Make `head()` and `tail()` your habit instead.",
            },
        },
        {
            "heading": "Size, names and types: shape, columns, dtypes",
            "md": "Next, the three facts about the table itself.\n\n" + C_TYPES + "\n" + O_TYPES + "\n\nEight rows, five columns, and their names. `dtypes` gives each column's **type**: `object` means text, `float64` means decimal numbers, `int64` whole numbers.\n\nNow look at `dissolution`. Every value in the file is a whole number — 92, 88, 76 — and yet its type is `float64`, and `head()` printed `92.0`. That is a clue, not a quirk: one cell is empty, and an empty cell can only be held as `NaN`, which is a decimal. A whole-number column that comes back as `float64` usually has a gap in it.",
            "callout": {
                "type": "warning",
                "title": "Numbers that say object",
                "md": "If a column of numbers comes back as `object`, at least one cell is text: `<LOQ`, `NA`, `12,5` with a comma, a stray space. Its mean will fail or be nonsense. Check `dtypes` every time you read a file; lesson 4.4 shows how to fix it. (pandas 3.0 and later print `str` instead of `object` for text columns.)",
            },
        },
        {
            "heading": "The one-screen summary: info()",
            "md": "`info()` puts most of that on one screen, and adds the most useful count of all.\n\n" + C_INFO + "\n" + O_INFO + "\n\nRead it top to bottom: 8 rows, numbered 0 to 7; 5 columns; and for each one, how many cells are **non-null** (actually filled) and its type. `assay` has 8 of 8. `dissolution` and `hardness` have **7** of 8 — each is missing one result. The last line is the memory the table uses; on a 64-bit laptop the number is a little larger than in Champ Lab, which runs inside your browser.\n\nNote that `info()` prints by itself. Do not wrap it in `print()`.",
            "callout": {
                "type": "definition",
                "title": "info()",
                "md": "`df.info()` prints a summary of a DataFrame: the number of rows, and for every column its name, its non-null count and its type. A non-null count smaller than the number of rows means missing values.",
            },
        },
        {
            "heading": "Numbers at a glance: describe()",
            "md": "`describe()` summarises every number column at once: the statistics you calculated one by one with NumPy in Unit III.\n\n" + C_DESC + "\n" + O_DESC + "\n\nThe rows are the **count** of filled values, the **mean**, the **standard deviation**, the **min**, the 25th, 50th (median) and 75th percentiles, and the **max**. `.round(2)` only keeps the printout readable.\n\nNow read it as a QC pharmacist. The assay mean, 99.71%, looks healthy. But the **min** is 94.10, below the 95% limit: at least one batch fails, hiding behind a good average. Dissolution's min, 76, is under 80: another failure. And the counts of 7 repeat what `info()` said: one result missing in each of those columns.",
            "callout": {
                "type": "definition",
                "title": "describe()",
                "md": "`df.describe()` gives count, mean, std, min, quartiles and max for every number column. Read **count** against the number of rows, and **min** and **max** against your limits.",
            },
        },
        {
            "heading": "Text columns and gaps: value_counts() and isna()",
            "md": "`describe()` skips text columns. For those, count the categories. And finally, count the gaps directly.\n\n" + C_COUNT + "\n" + O_COUNT + "\n\n`value_counts()` lists every different value in a column with how often it appears: three Paracetamol batches, three Metformin, two Amoxicillin. The first line, `drug`, is the column that was counted, and `Name: count` at the end says the numbers are counts. It is also how you catch spelling problems — `Paracetamol` and `paracetamol` would appear as two separate rows. `nunique()` gives just the number of different values.\n\n`isna()` marks every missing cell as True, and `.sum()` counts them per column: the same trick of True counting as 1 that you used in 4.1. One dissolution result and one hardness result are missing. Inspection tells you **what** is wrong; lesson 4.4 is about what to do with it.",
            "callout": {
                "type": "tip",
                "title": "The five-line habit",
                "md": "Every time you read a new file: `head()`, `tail()`, `info()`, `describe()`, `isna().sum()`. One minute, and you know the table's size, types, gaps and outliers before you trust a single number from it.",
            },
        },
    ],
    "walkthrough": {
        "intro": "This program reads the QC lab's results for eight batches and inspects them: size, first rows, how many batches of each drug, and what is missing.",
        "filename": "inspect_qc.py",
        "code": WALK,
        "output": WALK_OUT,
        "steps": [
            {"line": None, "say": "This program reads eight batches of QC results and inspects them before anything is calculated.", "output": None, "audio": "step-01.mp3"},
            {"line": 1, "say": "pandas, as pd.", "output": None, "audio": "step-02.mp3", "vars": {"pd": "<the pandas library>"}},
            {"line": 4, "say": "The triple quotes hold the file's text across several lines: a header and eight batches. Look closely at B one oh six, which has no dissolution result, and B one oh eight, which has no hardness.", "output": None, "audio": "step-03.mp3", "vars": {"data": "the file's text, 9 lines"}},
            {"line": 14, "say": "These two lines save the text as a CSV file, standing in for the lab sending it.", "output": None, "audio": "step-04.mp3"},
            {"line": 17, "say": "read csv loads it into a DataFrame called q c.", "output": None, "audio": "step-05.mp3", "vars": {"qc": "a DataFrame, 8 rows x 5 columns"}},
            {"line": 18, "say": "First, the size: eight batches, five columns.", "output": "Rows, columns: (8, 5)", "audio": "step-06.mp3"},
            {"line": 19, "say": "head of three shows the first three rows. Dissolution prints as ninety two point zero, a decimal, although the file has whole numbers. That is a sign of a gap somewhere in the column.", "output": table(0, 1, 2), "audio": "step-07.mp3"},
            {"line": 20, "say": "value counts counts the batches of each drug: three, three and two.", "output": COUNTS, "audio": "step-08.mp3"},
            {"line": 21, "say": "And is n a, summed, counts the missing cells in every column: one dissolution and one hardness result. Now you know what needs fixing before any average can be trusted.", "output": MISSING, "audio": "step-09.mp3"},
        ],
        "keyTerms": [
            {"term": "df.head(n) / df.tail(n)", "meaning": "The first or last n rows (5 if you give no number)."},
            {"term": "df.dtypes", "meaning": "The type of every column: object (text), int64, float64."},
            {"term": "df.info()", "meaning": "Rows, columns, non-null counts and types on one screen. It prints by itself."},
            {"term": "df.describe()", "meaning": "count, mean, std, min, quartiles and max of every number column."},
            {"term": "s.value_counts()", "meaning": "How many times each different value appears in a column."},
            {"term": "df.isna().sum()", "meaning": "The number of missing values in each column."},
        ],
    },
    "errors": {
        "intro": "Both errors come from mixing up the two kinds of things a DataFrame has: values you read, and methods you call.",
        "examples": [
            {
                "title": "Calling shape as if it were a method",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"assay\": [99.2, 94.1, 101.5]})\nprint(qc.shape())",
                "output": "TypeError: 'tuple' object is not callable",
                "errorLine": 4,
                "md": "`shape` is a value that the table already has — the tuple `(3, 1)` — not an action. Brackets `()` mean \"do this\", and you cannot do a tuple. Write `qc.shape`. The same is true of `columns` and `dtypes`.",
            },
            {
                "title": "Forgetting the brackets on describe()",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"assay\": [99.2, 94.1, 101.5]})\nprint(qc.describe[\"assay\"])",
                "output": "TypeError: 'method' object is not subscriptable",
                "errorLine": 4,
                "md": "`describe` is a method, so it has to be called first: `qc.describe()` builds the summary table, and only then can you take a column from it: `qc.describe()[\"assay\"]`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Writing `print(qc.head)` without brackets",
            "see": "No error, but a long line starting `<bound method NDFrame.head` instead of rows",
            "fix": "`head` is a method: call it, `qc.head()`. Without brackets you printed the method itself.",
        },
        {
            "mistake": "Reading `count` in `describe()` as the number of batches",
            "see": "No error, but you report 7 batches when there are 8",
            "fix": "`count` counts only **filled** values. The number of rows is `len(qc)` or `qc.shape[0]`; the difference is the missing values.",
        },
        {
            "mistake": "Judging a batch set by the mean alone",
            "see": "No error, but a failing batch hides behind a good average",
            "fix": "Read `min` and `max` in `describe()` against your limits. A mean of 99.7% says nothing about the batch at 94.1%.",
        },
        {
            "mistake": "Trusting that a column of numbers was read as numbers",
            "see": "No error now; later the mean fails, or 100 sorts before 95",
            "fix": "Check `dtypes` right after reading. A number column showing `object` contains text somewhere; 4.4 shows how to clean it.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Top and bottom",
            "md": "The QC file is read for you into `qc`. Print its **first 2 rows**, then its **last row**. The output must be exactly:",
            "expectedOutput": table(0, 1) + "\n" + table(7),
            "starterCode": starter("# Print the first 2 rows\n\n# Print the last row"),
            "hints": [
                "head and tail take the number of rows you want.",
                "print(qc.head(2)) and print(qc.tail(1))",
            ],
            "solution": SETUP + "\n# Print the first 2 rows\nprint(qc.head(2))\n# Print the last row\nprint(qc.tail(1))",
            "check": {"type": "exactOutput", "mustContain": ["head(", "tail("]},
        },
        {
            "id": "t2",
            "title": "Size and types",
            "md": "Print the table's **shape**, then the **type of every column**. The output must be exactly:",
            "expectedOutput": "(8, 5)\n" + DTYPES,
            "starterCode": starter("# Print the shape\n\n# Print the type of every column"),
            "hints": [
                "shape and dtypes are values, not methods: no brackets after them.",
                "print(qc.shape) and print(qc.dtypes)",
            ],
            "solution": SETUP + "\n# Print the shape\nprint(qc.shape)\n# Print the type of every column\nprint(qc.dtypes)",
            "check": {"type": "exactOutput", "mustContain": [".shape", ".dtypes"]},
        },
        {
            "id": "t3",
            "title": "Summarise the assay",
            "md": "Print the **describe()** summary of the **assay** column only, rounded to **2** decimals. The output must be exactly:",
            "expectedOutput": ASSAY_DESC,
            "starterCode": starter("# Summarise the assay column"),
            "hints": [
                "Take the column first, qc[\"assay\"], then call describe() on it.",
                "print(qc[\"assay\"].describe().round(2))",
            ],
            "solution": SETUP + "\n# Summarise the assay column\nprint(qc[\"assay\"].describe().round(2))",
            "solutionNote": "The mean, 99.71, is inside 95 to 105. The min, 94.10, is not. One line of describe() has already found the batch that fails.",
            "check": {"type": "exactOutput", "mustContain": ["describe()"]},
        },
        {
            "id": "t4",
            "title": "How many drugs, and what is missing",
            "md": "Print how many **different drugs** the file has, then the number of **missing values in each column**. The output must be exactly:",
            "expectedOutput": "3\n" + MISSING,
            "starterCode": starter("# Print the number of different drugs\n\n# Print the missing values in each column"),
            "hints": [
                "nunique() counts the different values in a column.",
                "print(qc[\"drug\"].nunique()) and print(qc.isna().sum())",
            ],
            "solution": SETUP + "\n# Print the number of different drugs\nprint(qc[\"drug\"].nunique())\n# Print the missing values in each column\nprint(qc.isna().sum())",
            "check": {"type": "exactOutput", "mustContain": ["nunique()", "isna()"]},
        },
    ],
    "quiz": [
        {
            "q": "What does `qc.head()` show when you give it no number?",
            "options": ["The first row", "The first 5 rows", "The column names only", "The whole table"],
            "answer": 1,
            "why": "head() shows 5 rows by default. head(3) shows 3.",
        },
        {
            "q": "A column has only whole numbers in the file, but `dtypes` says `float64`. What is the most likely reason?",
            "options": ["pandas always uses decimals", "At least one cell is empty, and a missing value (NaN) needs a decimal type", "The numbers are too large", "The file was saved wrongly"],
            "answer": 1,
            "why": "NaN is a float, so one gap turns a whole-number column into float64.",
        },
        {
            "q": "In `qc.info()`, the dissolution column shows `7 non-null` and the table has 8 rows. What does that tell you?",
            "options": ["One dissolution result is missing", "Seven batches failed", "There are 7 different values", "The column is text"],
            "answer": 0,
            "why": "Non-null means filled. 7 of 8 filled means one value is missing.",
        },
        {
            "q": "`describe()` shows an assay mean of 99.7 and a min of 94.1. The limit is 95 to 105. What do you conclude?",
            "options": ["All batches pass, because the mean is inside the limit", "At least one batch fails, because the min is below 95", "The data is wrong", "Nothing, describe() cannot tell"],
            "answer": 1,
            "why": "The mean can hide a failure. min and max are what you compare with the limits.",
        },
        {
            "q": "Which method tells you how many batches there are of each drug?",
            "options": ["qc[\"drug\"].describe()", "qc[\"drug\"].value_counts()", "qc[\"drug\"].shape", "qc.info()"],
            "answer": 1,
            "why": "value_counts() lists each different value with how often it appears.",
            "code": True,
        },
        {
            "q": "`print(qc.shape())` raises an error. Why?",
            "options": ["qc is empty", "shape is a value (a tuple), not a method, so it cannot be called with ()", "shape needs a number inside the brackets", "print cannot show tuples"],
            "answer": 1,
            "why": "shape, columns and dtypes are values; head(), info() and describe() are methods.",
            "code": True,
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "What is the use of head() and tail() in pandas?",
                "marks": 2,
                "md": "`df.head(n)` shows the first n rows of a DataFrame, and `df.tail(n)` the last n rows; both show 5 rows if n is not given. They are used to look at a large dataset quickly without printing all of it, and to check the start and end of a file for problems.",
            },
            {
                "q": "Differentiate between info() and describe().",
                "marks": 2,
                "md": "| `info()` | `describe()` |\n|---|---|\n| Structure of the table | Statistics of the numbers |\n| Rows, column names, non-null counts, types, memory | count, mean, std, min, quartiles, max |\n| Covers every column | Covers number columns only (by default) |\n| Prints directly | Returns a DataFrame |",
            },
            {
                "q": "How do you find the number of missing values in each column of a DataFrame?",
                "marks": 2,
                "md": "```python\nprint(df.isna().sum())\n```\n\n`isna()` gives True for every missing cell; `.sum()` counts the Trues in each column, because True counts as 1.",
            },
        ],
        "long": [
            {
                "q": "Explain the methods used to inspect a DataFrame in pandas, with examples.",
                "marks": 5,
                "md": "Inspection means understanding a dataset **before** analysing it.\n\n1. **head() / tail()** — first or last rows: `qc.head()`, `qc.tail(3)`.\n2. **shape** — (rows, columns): `qc.shape` gives `(8, 5)`.\n3. **columns** — the column names: `list(qc.columns)`.\n4. **dtypes** — the type of each column: object (text), int64, float64. A number column shown as object contains text.\n5. **info()** — rows, columns, non-null count and type of every column on one screen; fewer non-null than rows means missing values.\n6. **describe()** — count, mean, std, min, 25%, 50%, 75%, max of number columns; min and max reveal values outside limits.\n7. **value_counts()** — frequency of each category in a column: `qc[\"drug\"].value_counts()`.\n8. **isna().sum()** — number of missing values per column.\n\n**Why it matters**: a mean calculated on data with gaps, text in number columns or out-of-range values gives a confident wrong answer. Inspection finds these problems first.",
            },
            {
                "q": "Write a Python program to load a QC dataset `qc_batches.csv` and display its first five rows, its shape, the type of each column, summary statistics and the number of missing values in each column.",
                "marks": 5,
                "md": "```python\nimport pandas as pd\n\nqc = pd.read_csv(\"qc_batches.csv\")\n\nprint(qc.head())\nprint(\"Rows, columns:\", qc.shape)\nprint(qc.dtypes)\nprint(qc.describe())\nprint(qc.isna().sum())\n```\n\n**What each line checks**: `head()` the first rows; `shape` the size; `dtypes` that number columns were read as numbers; `describe()` the count, mean, spread and range of every number column; `isna().sum()` the gaps that must be handled before analysis.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 4.3 · Inspecting data",
        "children": [
            {"label": "Look", "children": [{"label": "head() first 5"}, {"label": "tail() last 5"}, {"label": "Never print it all"}]},
            {"label": "Structure", "children": [{"label": "shape = (rows, cols)"}, {"label": "columns = names"}, {"label": "dtypes: object = text"}]},
            {"label": "info()", "children": [{"label": "Non-null count"}, {"label": "Fewer than rows = gaps"}, {"label": "Prints by itself"}]},
            {"label": "describe()", "children": [{"label": "count, mean, std"}, {"label": "min / max vs limits"}, {"label": "Number columns only"}]},
            {"label": "Count", "children": [{"label": "value_counts()"}, {"label": "nunique()"}, {"label": "isna().sum()"}]},
        ],
    },
    "summary": [
        "Inspect a table **before** calculating anything: problems hide in the data, not in the code.",
        "`head()` and `tail()` show the first and last rows; `shape`, `columns` and `dtypes` give the size, names and types (`object` means text).",
        "`info()` shows every column's non-null count and type; fewer non-null than rows means **missing values**.",
        "`describe()` gives count, mean, std, min, quartiles and max; read **min and max** against your limits, because a good mean can hide a failing batch.",
        "`value_counts()` counts categories, `nunique()` counts different values, and `isna().sum()` counts the gaps in each column.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["pandas head info describe tutorial", "pandas value_counts isna sum beginners"],
    },
    "animations": [
        {
            "id": "inspect",
            "title": "Five questions to ask a new table",
            "afterExplanation": 2,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "file", "type": "card", "title": "qc_batches.csv", "icon": "\U0001f9ea", "color": "slate", "mono": True,
                 "lines": ["batch,drug,assay,dissolution,hardness", "B101,Paracetamol,99.2,92,6.1", "B102,Paracetamol,94.1,88,5.8", "B106,Amoxicillin,98.7,,5.5", "B108,Amoxicillin,102.2,91,"],
                 "desktop": {"x": 40, "y": 24, "w": 380, "h": 170}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 150}},
                {"id": "q1", "type": "pill", "text": "head() · what does it look like?", "color": "indigo",
                 "desktop": {"x": 450, "y": 24, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 172, "w": 328, "h": 30}},
                {"id": "q2", "type": "pill", "text": "shape · how big is it?", "color": "indigo",
                 "desktop": {"x": 450, "y": 64, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 208, "w": 328, "h": 30}},
                {"id": "q3", "type": "pill", "text": "dtypes · numbers or text?", "color": "amber",
                 "desktop": {"x": 450, "y": 104, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 244, "w": 328, "h": 30}},
                {"id": "q4", "type": "pill", "text": "describe() · inside the limits?", "color": "emerald",
                 "desktop": {"x": 450, "y": 144, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 280, "w": 328, "h": 30}},
                {"id": "q5", "type": "pill", "text": "isna().sum() · what is missing?", "color": "rose",
                 "desktop": {"x": 450, "y": 184, "w": 310, "h": 30}, "mobile": {"x": 16, "y": 316, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "Output",
                 "desktop": {"x": 40, "y": 234, "w": 720, "h": 206}, "mobile": {"x": 16, "y": 356, "w": 328, "h": 232}},
            ],
            "steps": [
                {"say": "A new file has arrived from the QC lab. Before calculating anything, ask it five questions.", "audio": "anim-inspect-01.mp3",
                 "actions": [{"do": "show", "target": "file"}, {"do": "show", "target": "out"}, {"do": "scanLines", "target": "file"}]},
                {"say": "One: what does it look like? head shows the first rows, and you check the columns make sense.", "audio": "anim-inspect-02.mp3",
                 "actions": [{"do": "show", "target": "q1"}, {"do": "pulse", "target": "q1"}, {"do": "highlightLine", "target": "file", "line": 0}]},
                {"say": "Two: how big is it? shape says eight batches and five columns.", "audio": "anim-inspect-03.mp3",
                 "actions": [{"do": "show", "target": "q2"}, {"do": "pulse", "target": "q2"}, {"do": "appendOutput", "target": "out", "text": "shape: (8, 5)"}]},
                {"say": "Three: numbers or text? dtypes shows dissolution as a decimal type, although the file has whole numbers. Something is missing in it.", "audio": "anim-inspect-04.mp3",
                 "actions": [{"do": "show", "target": "q3"}, {"do": "pulse", "target": "q3"}, {"do": "appendOutput", "target": "out", "text": "dissolution    float64"}]},
                {"say": "Four: inside the limits? describe shows a healthy mean assay, but a minimum of ninety four point one, below ninety five.", "audio": "anim-inspect-05.mp3",
                 "actions": [{"do": "show", "target": "q4"}, {"do": "pulse", "target": "q4"}, {"do": "highlightLine", "target": "file", "line": 2}, {"do": "appendOutput", "target": "out", "text": "assay  mean 99.71  min 94.10"}]},
                {"say": "Five: what is missing? B one oh six has no dissolution result, and B one oh eight no hardness. Now you know what to fix before trusting any number.", "audio": "anim-inspect-06.mp3",
                 "actions": [{"do": "show", "target": "q5"}, {"do": "pulse", "target": "q5"}, {"do": "highlightLine", "target": "file", "line": 3}, {"do": "appendOutput", "target": "out", "text": "missing: dissolution 1, hardness 1"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "4-3", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
