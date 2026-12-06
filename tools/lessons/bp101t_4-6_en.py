"""Lesson 4.6 (English). Run to write content/bp101t/4-6/en.json."""
import json
import os
import subprocess
import sys

# Outputs are those of pandas 1.5.3 in Champ Lab (Pyodide 0.25.1). Every groupby names the
# column it averages, so pandas never prints its numeric_only FutureWarning.
SETUP = '''import pandas as pd

# QC results for twelve batches, made on two production lines
data = """batch,drug,line,assay,dissolution
B201,Paracetamol,A,99.2,92
B202,Paracetamol,B,94.1,88
B203,Metformin,A,101.5,76
B204,Metformin,B,100.3,85
B205,Paracetamol,A,103.8,90
B206,Amoxicillin,B,98.7,79
B207,Metformin,A,97.9,83
B208,Amoxicillin,A,102.2,91
B209,Paracetamol,B,100.9,87
B210,Amoxicillin,B,96.4,84
B211,Metformin,B,99.6,78
B212,Paracetamol,A,98.5,93
"""
with open("qc_lines.csv", "w") as f:
    f.write(data)

qc = pd.read_csv("qc_lines.csv")
'''
MEAN_DISS = "drug\nAmoxicillin    84.7\nMetformin      80.5\nParacetamol    90.0\nName: dissolution, dtype: float64"
AGG = '             count  mean  min  max\ndrug                              \nAmoxicillin      3  84.7   79   91\nMetformin        4  80.5   76   85\nParacetamol      5  90.0   87   93'
TWO = '             assay  dissolution\ndrug                           \nAmoxicillin   99.1         84.7\nMetformin     99.8         80.5\nParacetamol   99.3         90.0'
SIZE = "line\nA    6\nB    6\ndtype: int64"
FAILS = "drug\nAmoxicillin    1\nMetformin      2\nParacetamol    0\nName: fail, dtype: int64"
FAILS_SORTED = "drug\nMetformin      2\nAmoxicillin    1\nParacetamol    0\nName: fail, dtype: int64"
RATE = "line\nA    16.7\nB    33.3\nName: fail, dtype: float64"
MULTI = 'drug         line\nAmoxicillin  A       91.0\n             B       81.5\nMetformin    A       79.5\n             B       81.5\nParacetamol  A       91.7\n             B       87.5\nName: dissolution, dtype: float64'
PIVOT = 'line            A     B\ndrug                   \nAmoxicillin  91.0  81.5\nMetformin    79.5  81.5\nParacetamol  91.7  87.5'
SUMMARY = '             count  mean  min\ndrug                         \nAmoxicillin      3  84.7   79\nMetformin        4  80.5   76\nParacetamol      5  90.0   87'
SORTED = "drug\nParacetamol    90.0\nAmoxicillin    84.7\nMetformin      80.5\nName: dissolution, dtype: float64"
LOW3 = "   batch         drug  dissolution\n2   B203    Metformin           76\n10  B211    Metformin           78\n5   B206  Amoxicillin           79"
T1_OUT = "drug\nAmoxicillin    99.1\nMetformin      99.8\nParacetamol    99.3\nName: assay, dtype: float64"
T2_OUT = '       min    max\nline             \nA     97.9  103.8\nB     94.1  100.9'
T3_OUT = "line\nA    1\nB    2\nName: fail, dtype: int64"
T4_OUT = 'line             A     B\ndrug                    \nAmoxicillin  102.2  97.6\nMetformin     99.7  99.9\nParacetamol  100.5  97.5'

FAIL = "qc[\"fail\"] = qc[\"dissolution\"] < 80"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


C_GROUP = py(SETUP + "\nprint(qc.groupby(\"drug\")[\"dissolution\"].mean().round(1))")
O_GROUP = out(MEAN_DISS)
C_AGG = py(SETUP + "\nstats = qc.groupby(\"drug\")[\"dissolution\"].agg([\"count\", \"mean\", \"min\", \"max\"])\nprint(stats.round(1))\n\nprint(qc.groupby(\"drug\")[[\"assay\", \"dissolution\"]].mean().round(1))")
O_AGG = out(AGG + "\n" + TWO)
C_COUNT = py(SETUP + "\nprint(qc.groupby(\"line\").size())\n\n" + FAIL + "\nprint(qc.groupby(\"drug\")[\"fail\"].sum())\nprint((qc.groupby(\"line\")[\"fail\"].mean() * 100).round(1))")
O_COUNT = out(SIZE + "\n" + FAILS + "\n" + RATE)
C_PIVOT = py(SETUP + "\nprint(qc.groupby([\"drug\", \"line\"])[\"dissolution\"].mean().round(1))\n\ntable = pd.pivot_table(qc, values=\"dissolution\", index=\"drug\",\n                       columns=\"line\", aggfunc=\"mean\")\nprint(table.round(1))")
O_PIVOT = out(MULTI + "\n" + PIVOT)
C_SORT = py(SETUP + "\nmean_diss = qc.groupby(\"drug\")[\"dissolution\"].mean().round(1)\nprint(mean_diss.sort_values(ascending=False))\nprint(mean_diss.idxmin(), mean_diss.min())\n\nprint(qc.sort_values(\"dissolution\")[[\"batch\", \"drug\", \"dissolution\"]].head(3))")
O_SORT = out(SORTED + "\nMetformin 80.5\n" + LOW3)

WALK = SETUP + FAIL + "\nsummary = qc.groupby(\"drug\")[\"dissolution\"].agg([\"count\", \"mean\", \"min\"])\nprint(summary.round(1))\nfails = qc.groupby(\"drug\")[\"fail\"].sum()\nprint(fails.sort_values(ascending=False))\nrate = qc.groupby(\"line\")[\"fail\"].mean() * 100\nprint(rate.round(1))\n"
WALK_OUT = SUMMARY + "\n" + FAILS_SORTED + "\n" + RATE


def starter(ask, pre=""):
    return SETUP + pre + "\n" + ask + "\n"


L = {
    "id": "4-6",
    "course": "bp101t",
    "unit": "Unit IV",
    "unitTitle": "Data Handling with Pandas",
    "number": "4.6",
    "title": "Grouping and aggregation",
    "minutes": 25,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "One number per drug",
        "md": "The monthly QA meeting does not want twelve rows. It wants answers like: **what is the average dissolution of each drug? Which drug fails most often? Is line B worse than line A?**\n\nEach of those questions has the same shape. Split the batches into groups — by drug, or by production line. Work out one number for each group — a mean, a count, a minimum. Put the answers side by side.\n\nWith what you know from 4.5 you could do it one drug at a time: filter the Paracetamol rows, take the mean, then Metformin, then Amoxicillin. pandas does all the groups in **one** line with `groupby`. Summarising a table this way is called **aggregation**, and it turns a list of batches into a report.",
    },
    "learn": [
        "How **groupby()** splits a table into groups and gives one result per group",
        "How **agg()** works out several statistics per group at once: count, mean, min and max",
        "How to count rows per group with **size()**, and failures per group with the sum of a mask",
        "How to group by two columns, and lay the answer out as a **pivot table** with **pd.pivot_table()**, then rank it with **sort_values()**",
    ],
    "explanation": [
        {
            "heading": "One number per group: groupby()",
            "md": "Twelve batches of three drugs, made on lines A and B. The question: the mean dissolution of each drug.\n\n" + C_GROUP + "\n" + O_GROUP + "\n\nRead the line in three parts. `qc.groupby(\"drug\")` **splits** the rows into one group per drug. `[\"dissolution\"]` picks the column to work on. `.mean()` is **applied** to each group, and the answers are **combined** into one Series, with the drug names as its index, in alphabetical order.\n\nParacetamol averages 90.0%, comfortably above the 80% limit. Metformin's 80.5% is barely above it: a mean that close to the limit means some batches are probably below it. The next sections find out.",
            "callout": {
                "type": "definition",
                "title": "groupby(): split, apply, combine",
                "md": "`df.groupby(\"key\")[\"column\"].mean()` **splits** the rows into groups that share the same key, **applies** a calculation to the column in each group, and **combines** the results, one per group. `.sum()`, `.count()`, `.min()`, `.max()` and `.median()` work the same way.",
            },
        },
        {
            "heading": "Several numbers per group: agg()",
            "md": "A mean alone hides the spread. `agg()` takes a list of statistics and works out all of them for every group.\n\n" + C_AGG + "\n" + O_AGG + "\n\nThe result is a table: one row per drug, one column per statistic. Now Metformin's story is clear: its **min** is 76, below 80, so at least one batch failed. Amoxicillin's 79 fails too. Paracetamol's worst batch, 87, passes easily.\n\n**count** matters as well. Five Paracetamol batches but only three Amoxicillin: a mean of three results is weaker evidence than a mean of five, and a report should show both.\n\nThe second print selects **two** columns with double brackets, as in 4.5, and gets the mean of each per drug. All three drugs average close to 99% assay, so the problem this month is dissolution, not content.",
            "callout": {
                "type": "tip",
                "title": "Always show the count",
                "md": "Put `\"count\"` first in every `agg()` list. A group mean based on two batches and one based on twenty look the same in a report unless the count is next to them.",
            },
        },
        {
            "heading": "Counting per group: size() and the sum of a mask",
            "md": "Two kinds of counting come up all the time: how many batches each group has, and how many of them **failed**.\n\n" + C_COUNT + "\n" + O_COUNT + "\n\n`size()` counts the rows in each group: six batches on each line.\n\nFor failures, first make a mask column, `fail`, True where dissolution is below 80 (4.5). Then group it: `.sum()` counts the Trues in each group, because True counts as 1. Metformin has two failures, Amoxicillin one, Paracetamol none.\n\n`.mean()` of a True/False column is the **fraction** that are True, so multiplying by 100 gives a failure rate in percent. Line A failed 1 batch in 6, 16.7%; line B 2 in 6, 33.3%. Line B's rate is twice line A's, which is worth a question at the meeting.",
            "callout": {
                "type": "definition",
                "title": "size() and count()",
                "md": "`groupby(...).size()` counts the **rows** in each group. `groupby(...)[\"column\"].count()` counts the **filled** values of that column, leaving out NaN. With missing results, the two differ; that difference is the number of missing values per group.",
            },
        },
        {
            "heading": "Two keys at once, and pivot_table()",
            "md": "Is the dissolution problem a drug problem or a line problem? Group by **both**.\n\n" + C_PIVOT + "\n" + O_PIVOT + "\n\nA list of keys, `[\"drug\", \"line\"]`, makes one group for each **combination**: six groups. The first print has a two-level index, drug then line, which is correct but hard to scan.\n\n`pd.pivot_table()` lays the same numbers out as a grid: `index` gives the rows, `columns` the columns, `values` the column to summarise and `aggfunc` the calculation. Now the answer stands out: **Metformin made on line A** averages 79.5%, below the limit. Metformin on line B is fine at 81.5%. The problem is one product on one line — something no overall average would have shown.",
            "callout": {
                "type": "definition",
                "title": "Pivot table",
                "md": "A **pivot table** summarises one column for every combination of two others, with one as rows and the other as columns: `pd.pivot_table(df, values=\"dissolution\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")`. It is the same as a pivot table in Excel.",
            },
        },
        {
            "heading": "Rank the answers: sort_values()",
            "md": "Group results come out in alphabetical order. A report usually wants them ranked.\n\n" + C_SORT + "\n" + O_SORT + "\n\n`sort_values()` sorts a Series by its values, smallest first; `ascending=False` puts the largest first. `idxmin()` gives the **label** of the smallest value and `min()` the value itself: Metformin, at 80.5. (`idxmax()` and `max()` are the partners.)\n\nA DataFrame sorts by the column you name. The last print lists the three batches with the lowest dissolution — B203, B211 and B206, the three failures — with only the columns that explain them. Their index labels, 2, 10 and 5, still point to their rows in `qc`.",
            "callout": {
                "type": "tip",
                "title": "Lead with the worst",
                "md": "For a QC report, sort so the problem is on top: failures in descending order, dissolution in ascending order. The reader should see what needs action before they see what went well.",
            },
        },
    ],
    "walkthrough": {
        "intro": "This program turns twelve batch results into the three answers the QA meeting needs: a dissolution summary per drug, failures per drug, and the failure rate of each line.",
        "filename": "qc_summary.py",
        "code": WALK,
        "output": WALK_OUT,
        "steps": [
            {"line": None, "say": "This program summarises twelve batches by drug and by production line.", "output": None, "audio": "step-01.mp3"},
            {"line": 4, "say": "The QC results: twelve batches of three drugs, each made on line A or line B. Lines eighteen to twenty one save them and read them into q c.", "output": None, "audio": "step-02.mp3", "vars": {"data": "the file's text, 13 lines", "qc": "a DataFrame, 12 rows x 5 columns"}},
            {"line": 22, "say": "A mask column, fail: True for each batch whose dissolution is below eighty.", "output": None, "audio": "step-03.mp3", "vars": {"qc": "a DataFrame, 12 rows x 6 columns"}},
            {"line": 23, "say": "group by drug splits the batches into three groups, and agg works out the count, mean and minimum dissolution of each.", "output": None, "audio": "step-04.mp3", "vars": {"summary": "a DataFrame, 3 rows x 3 columns"}},
            {"line": 24, "say": "One row per drug. Metformin's minimum, seventy six, and Amoxicillin's, seventy nine, are below the limit. Paracetamol's worst batch passes.", "output": SUMMARY, "audio": "step-05.mp3"},
            {"line": 25, "say": "Summing the fail column within each drug counts its failures, because True counts as one.", "output": None, "audio": "step-06.mp3"},
            {"line": 26, "say": "Sorted with the largest first: Metformin two, Amoxicillin one, Paracetamol none.", "output": FAILS_SORTED, "audio": "step-07.mp3"},
            {"line": 27, "say": "The mean of a True or False column is the fraction that are True. Times a hundred, it is the failure rate of each line in percent.", "output": None, "audio": "step-08.mp3"},
            {"line": 28, "say": "Line A failed one batch in six, sixteen point seven percent. Line B failed two in six, thirty three point three. That is the question for the meeting.", "output": RATE, "audio": "step-09.mp3"},
        ],
        "keyTerms": [
            {"term": "df.groupby(\"key\")[\"col\"].mean()", "meaning": "One mean of col for each group of rows that share the same key."},
            {"term": ".agg([\"count\", \"mean\", \"min\"])", "meaning": "Several statistics per group, one column each."},
            {"term": "groupby(...).size()", "meaning": "The number of rows in each group."},
            {"term": "mask.groupby(...).sum() / .mean()", "meaning": "Trues per group / the fraction that are True."},
            {"term": "pd.pivot_table(df, values, index, columns, aggfunc)", "meaning": "A grid of one statistic for every pair of groups."},
            {"term": "s.sort_values(ascending=False)", "meaning": "The values in order, largest first."},
        ],
    },
    "errors": {
        "intro": "Both errors are spelling: a name pandas cannot find.",
        "examples": [
            {
                "title": "Grouping by a column that is not there",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"drug\": [\"Metformin\", \"Metformin\"], \"assay\": [101.5, 97.9]})\nprint(qc.groupby(\"Drug\")[\"assay\"].mean())",
                "output": "KeyError: 'Drug'",
                "errorLine": 4,
                "md": "The column is `drug`, with a small d. Column names match exactly, as in every lesson since 4.1. Copy them from `list(qc.columns)`.",
            },
            {
                "title": "A statistic pandas does not know",
                "code": "import pandas as pd\n\nqc = pd.DataFrame({\"drug\": [\"Metformin\", \"Metformin\"], \"assay\": [101.5, 97.9]})\nprint(qc.groupby(\"drug\")[\"assay\"].agg([\"mean\", \"average\"]))",
                "output": "AttributeError: 'SeriesGroupBy' object has no attribute 'average'",
                "errorLine": 4,
                "md": "Each name in the `agg()` list must be a pandas method. `average` is not one; the mean is `\"mean\"`. The usual names are `count`, `sum`, `mean`, `median`, `min`, `max` and `std`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Printing `qc.groupby(\"drug\")` with no calculation after it",
            "see": "No error, but `<pandas.core.groupby.generic.DataFrameGroupBy object at 0x...>` instead of numbers",
            "fix": "groupby only splits. Say what to calculate: `qc.groupby(\"drug\")[\"dissolution\"].mean()`.",
        },
        {
            "mistake": "Averaging the whole grouped table: `qc.groupby(\"drug\").mean()`",
            "see": "A long `FutureWarning` about `numeric_only`; in pandas 2 and later, a `TypeError`, because `batch` and `line` are text",
            "fix": "Name the columns to average: `qc.groupby(\"drug\")[[\"assay\", \"dissolution\"]].mean()`.",
        },
        {
            "mistake": "Expecting `sort_values()` to put the largest first",
            "see": "No error, but the best drug is at the bottom of the report",
            "fix": "Smallest first is the default. Use `sort_values(ascending=False)` for largest first.",
        },
        {
            "mistake": "Reporting a group mean without its count",
            "see": "No error, but a mean of two batches looks as solid as a mean of twenty",
            "fix": "Use `agg([\"count\", \"mean\", ...])` so the number of batches sits next to every mean.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Mean assay per drug",
            "md": "Print the **mean assay of each drug**, rounded to **1** decimal. The output must be exactly:",
            "expectedOutput": T1_OUT,
            "starterCode": starter("# Mean assay of each drug, to 1 decimal"),
            "hints": [
                "Group by drug, pick the assay column, then take the mean.",
                "print(qc.groupby(\"drug\")[\"assay\"].mean().round(1))",
            ],
            "solution": SETUP + "\n# Mean assay of each drug, to 1 decimal\nprint(qc.groupby(\"drug\")[\"assay\"].mean().round(1))",
            "check": {"type": "exactOutput", "mustContain": ["groupby(\"drug\")", "mean()"]},
        },
        {
            "id": "t2",
            "title": "Assay range of each line",
            "md": "Use **agg()** to print the **lowest and highest assay** on each production **line**. The output must be exactly:",
            "expectedOutput": T2_OUT,
            "starterCode": starter("# Lowest and highest assay on each line"),
            "hints": [
                "agg takes a list of statistic names: [\"min\", \"max\"].",
                "print(qc.groupby(\"line\")[\"assay\"].agg([\"min\", \"max\"]))",
            ],
            "solution": SETUP + "\n# Lowest and highest assay on each line\nprint(qc.groupby(\"line\")[\"assay\"].agg([\"min\", \"max\"]))",
            "solutionNote": "Line B's lowest assay, 94.1, is below 95: B202 fails assay as well. Line B is the one to look at on both tests.",
            "check": {"type": "exactOutput", "mustContain": ["groupby(\"line\")", "agg("]},
        },
        {
            "id": "t3",
            "title": "Failures per line",
            "md": "The `fail` column is made for you: True where dissolution is below 80. Print the **number of failures on each line**. The output must be exactly:",
            "expectedOutput": T3_OUT,
            "starterCode": starter("# Number of failures on each line", FAIL + "\n"),
            "hints": [
                "True counts as 1, so the sum of fail within a group counts its failures.",
                "print(qc.groupby(\"line\")[\"fail\"].sum())",
            ],
            "solution": SETUP + FAIL + "\n\n# Number of failures on each line\nprint(qc.groupby(\"line\")[\"fail\"].sum())",
            "check": {"type": "exactOutput", "mustContain": ["groupby(\"line\")", "sum()"]},
        },
        {
            "id": "t4",
            "title": "Assay by drug and line",
            "md": "Make a **pivot table** of the **mean assay**, with **drugs as rows** and **lines as columns**, rounded to **1** decimal. The output must be exactly:",
            "expectedOutput": T4_OUT,
            "starterCode": starter("# Pivot table of mean assay: drugs as rows, lines as columns"),
            "hints": [
                "pd.pivot_table(qc, values=\"assay\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")",
                "Keep the result in a variable, then print(table.round(1)).",
            ],
            "solution": SETUP + "\n# Pivot table of mean assay: drugs as rows, lines as columns\ntable = pd.pivot_table(qc, values=\"assay\", index=\"drug\",\n                       columns=\"line\", aggfunc=\"mean\")\nprint(table.round(1))",
            "solutionNote": "Every product averages lower on line B than on line A except Metformin. Together with t2, that points at line B's assay as well as its dissolution.",
            "check": {"type": "exactOutput", "mustContain": ["pivot_table(", "aggfunc"]},
        },
    ],
    "quiz": [
        {
            "q": "What does `qc.groupby(\"drug\")[\"dissolution\"].mean()` return?",
            "options": ["The mean dissolution of all batches", "One mean dissolution for each drug", "The dissolution of the first batch of each drug", "A table of every batch, sorted by drug"],
            "answer": 1,
            "why": "groupby splits by drug, mean is applied to each group, and the answers are combined: one per drug.",
        },
        {
            "q": "Which gives count, mean and max of dissolution for each drug in one table?",
            "options": ["qc.groupby(\"drug\")[\"dissolution\"].agg([\"count\", \"mean\", \"max\"])", "qc.groupby(\"drug\")[\"dissolution\"].mean().max()", "qc[\"dissolution\"].agg([\"count\", \"mean\", \"max\"])", "qc.groupby([\"count\", \"mean\", \"max\"])"],
            "answer": 0,
            "why": "agg takes a list of statistics and makes one column for each, one row per group.",
            "code": True,
        },
        {
            "q": "`fail` is True for each failed batch. What does `qc.groupby(\"line\")[\"fail\"].mean()` give?",
            "options": ["The number of failures on each line", "The fraction of each line's batches that failed", "The mean dissolution of each line", "An error, because fail is True/False"],
            "answer": 1,
            "why": "True counts as 1 and False as 0, so the mean is the fraction that are True. sum() would give the count.",
        },
        {
            "q": "What is the difference between `groupby(...).size()` and `groupby(...)[\"col\"].count()`?",
            "options": ["None", "size counts rows; count counts filled values of col, leaving out NaN", "size counts columns; count counts rows", "count works only on numbers"],
            "answer": 1,
            "why": "With missing values, count is smaller than size by the number of NaN in each group.",
        },
        {
            "q": "In `pd.pivot_table(qc, values=\"dissolution\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")`, what are the rows?",
            "options": ["The batches", "The lines", "The drugs", "The dissolution values"],
            "answer": 2,
            "why": "index sets the rows and columns sets the columns; values is the column that is summarised.",
        },
        {
            "q": "How do you list a Series of group means with the largest first?",
            "options": ["s.sort_values()", "s.sort_values(ascending=False)", "s.sort_index()", "s.max()"],
            "answer": 1,
            "why": "sort_values sorts smallest first by default; ascending=False reverses it.",
            "code": True,
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "What is groupby() in pandas? Explain split-apply-combine.",
                "marks": 2,
                "md": "`groupby()` groups the rows of a DataFrame by the values of a column so that a calculation can be done for each group. It works in three steps: **split** the rows into groups with the same key, **apply** a function (mean, sum, count ...) to each group, and **combine** the results into one Series or DataFrame. Example: `df.groupby(\"drug\")[\"dissolution\"].mean()`.",
            },
            {
                "q": "What is the use of agg() with groupby? Give an example.",
                "marks": 2,
                "md": "`agg()` applies several aggregate functions to each group at once and returns a table with one column per function:\n\n```python\ndf.groupby(\"drug\")[\"dissolution\"].agg([\"count\", \"mean\", \"min\", \"max\"])\n```",
            },
            {
                "q": "What is a pivot table? How is it created in pandas?",
                "marks": 2,
                "md": "A pivot table summarises one column for every combination of two others, one shown as rows and the other as columns.\n\n```python\npd.pivot_table(df, values=\"dissolution\", index=\"drug\",\n               columns=\"line\", aggfunc=\"mean\")\n```\n\n`index` gives the rows, `columns` the columns, `values` the column summarised and `aggfunc` the calculation.",
            },
        ],
        "long": [
            {
                "q": "Explain grouping and aggregation in pandas with suitable examples.",
                "marks": 5,
                "md": "**Aggregation** reduces many values to one summary value, such as a mean or a count. **Grouping** does it separately for each group of rows.\n\n1. **groupby with one function** — `df.groupby(\"drug\")[\"dissolution\"].mean()` gives the mean dissolution of each drug (split-apply-combine).\n2. **Common functions** — `sum()`, `mean()`, `median()`, `min()`, `max()`, `count()` (filled values), `size()` (rows), `std()`.\n3. **Several functions** — `.agg([\"count\", \"mean\", \"min\", \"max\"])` gives one column per statistic.\n4. **Several columns** — `df.groupby(\"drug\")[[\"assay\", \"dissolution\"]].mean()`.\n5. **Several keys** — `df.groupby([\"drug\", \"line\"])[\"dissolution\"].mean()` makes one group per combination.\n6. **Pivot table** — `pd.pivot_table(df, values=\"dissolution\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")` shows the same as a grid.\n7. **Counting with a mask** — `df[\"fail\"] = df[\"dissolution\"] < 80`; `df.groupby(\"drug\")[\"fail\"].sum()` counts failures per drug, and `.mean()` gives the failure fraction.\n8. **Sorting results** — `.sort_values(ascending=False)`.\n\n**Use**: turning batch-level data into summaries for reports, such as the mean quality of each product or the failure rate of each production line.",
            },
            {
                "q": "Write a Python program to read QC results from `qc_lines.csv` and display: the count, mean and minimum dissolution of each drug; the number of dissolution failures (below 80%) per drug, largest first; and a pivot table of mean dissolution by drug and production line.",
                "marks": 5,
                "md": "```python\nimport pandas as pd\n\nqc = pd.read_csv(\"qc_lines.csv\")\n\nsummary = qc.groupby(\"drug\")[\"dissolution\"].agg([\"count\", \"mean\", \"min\"])\nprint(summary.round(1))\n\nqc[\"fail\"] = qc[\"dissolution\"] < 80\nfails = qc.groupby(\"drug\")[\"fail\"].sum()\nprint(fails.sort_values(ascending=False))\n\ntable = pd.pivot_table(qc, values=\"dissolution\", index=\"drug\",\n                       columns=\"line\", aggfunc=\"mean\")\nprint(table.round(1))\n```\n\n**How it works**: `groupby` with `agg` gives three statistics per drug; the `fail` mask summed per group counts failures, sorted largest first; `pivot_table` shows mean dissolution for each drug on each line, which shows whether a problem belongs to a product or to a line.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 4.6 · Grouping and aggregation",
        "children": [
            {"label": "groupby()", "children": [{"label": "Split by key"}, {"label": "Apply mean, sum..."}, {"label": "Combine: one per group"}]},
            {"label": "agg()", "children": [{"label": "[\"count\", \"mean\", \"min\"]"}, {"label": "One column each"}, {"label": "Show the count"}]},
            {"label": "Counting", "children": [{"label": "size() = rows"}, {"label": "mask.sum() = failures"}, {"label": "mask.mean() = rate"}]},
            {"label": "Two keys", "children": [{"label": "groupby([\"drug\", \"line\"])"}, {"label": "pd.pivot_table()"}, {"label": "index / columns / values"}]},
            {"label": "Ranking", "children": [{"label": "sort_values()"}, {"label": "ascending=False"}, {"label": "idxmin() / idxmax()"}]},
        ],
    },
    "summary": [
        "`df.groupby(\"key\")[\"col\"].mean()` **splits** the rows by key, **applies** the mean to each group and **combines** the answers: one per group.",
        "`.agg([\"count\", \"mean\", \"min\", \"max\"])` gives several statistics per group; always show the count beside a mean.",
        "`size()` counts rows per group; summing a True/False column per group counts failures, and its mean is the failure fraction.",
        "Group by a list of keys for every combination, or lay it out as a grid with `pd.pivot_table(df, values, index, columns, aggfunc)`.",
        "`sort_values(ascending=False)` ranks the results, largest first; `idxmin()` and `idxmax()` name the group with the smallest or largest value.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["pandas groupby agg tutorial", "pandas pivot_table beginners"],
    },
    "animations": [
        {
            "id": "groupby",
            "title": "Split, apply, combine",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "rows", "type": "card", "title": "qc[[\"drug\", \"dissolution\"]]", "icon": "\U0001f9ea", "color": "slate", "mono": True,
                 "lines": ["Paracetamol   92", "Metformin     76", "Amoxicillin   79", "Paracetamol   88", "Metformin     85", "Amoxicillin   91"],
                 "desktop": {"x": 40, "y": 24, "w": 320, "h": 196}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 172}},
                {"id": "split", "type": "pill", "text": "1 · split: one group per drug", "color": "indigo",
                 "desktop": {"x": 400, "y": 44, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 196, "w": 328, "h": 30}},
                {"id": "apply", "type": "pill", "text": "2 · apply: mean() in each group", "color": "amber",
                 "desktop": {"x": 400, "y": 104, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 236, "w": 328, "h": 30}},
                {"id": "combine", "type": "pill", "text": "3 · combine: one answer per drug", "color": "emerald",
                 "desktop": {"x": 400, "y": 164, "w": 360, "h": 30}, "mobile": {"x": 16, "y": 276, "w": 328, "h": 30}},
                {"id": "out", "type": "terminal", "title": "Output",
                 "desktop": {"x": 40, "y": 244, "w": 720, "h": 196}, "mobile": {"x": 16, "y": 324, "w": 328, "h": 264}},
            ],
            "steps": [
                {"say": "Here are batches of three drugs, mixed together as the lab recorded them. The question is the mean dissolution of each drug.", "audio": "anim-groupby-01.mp3",
                 "actions": [{"do": "show", "target": "rows"}, {"do": "show", "target": "out"}, {"do": "scanLines", "target": "rows"}]},
                {"say": "Step one, split. group by drug sorts the rows into groups that share a drug name. Here are the Metformin rows.", "audio": "anim-groupby-02.mp3",
                 "actions": [{"do": "show", "target": "split"}, {"do": "pulse", "target": "split"}, {"do": "highlightLine", "target": "rows", "line": 1}, {"do": "highlightLine", "target": "rows", "line": 4}]},
                {"say": "Step two, apply. The mean is worked out inside each group separately: seventy six and eighty five give eighty point five for Metformin.", "audio": "anim-groupby-03.mp3",
                 "actions": [{"do": "show", "target": "apply"}, {"do": "pulse", "target": "apply"}, {"do": "appendOutput", "target": "out", "text": "Metformin: (76 + 85) / 2 = 80.5"}]},
                {"say": "The same happens for every other group, at the same time.", "audio": "anim-groupby-04.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "Amoxicillin: (79 + 91) / 2 = 85.0"}, {"do": "appendOutput", "target": "out", "text": "Paracetamol: (92 + 88) / 2 = 90.0"}]},
                {"say": "Step three, combine. The answers are put together into one Series, with the drug names as its labels.", "audio": "anim-groupby-05.mp3",
                 "actions": [{"do": "show", "target": "combine"}, {"do": "pulse", "target": "combine"}, {"do": "appendOutput", "target": "out", "text": "Amoxicillin 85.0 · Metformin 80.5 · Paracetamol 90.0"}]},
                {"say": "Split, apply, combine: one line of pandas, and twelve rows or twelve thousand become one answer per drug.", "audio": "anim-groupby-06.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "qc.groupby(\"drug\")[\"dissolution\"].mean()"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "4-6", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
