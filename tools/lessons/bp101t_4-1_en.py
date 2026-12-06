"""Lesson 4.1 (English). Run to write content/bp101t/4-1/en.json."""
import json
import os
import subprocess
import sys

STOCK = ('stock = pd.Series(\n'
         '    [120, 45, 0, 310],\n'
         '    index=["Paracetamol", "Amoxicillin", "Metformin", "Cetirizine"],\n'
         ')\n')

SETUP = "import pandas as pd\n\n" + STOCK
REG = 'register = pd.DataFrame({"stock": stock, "price": [10.5, 85.0, 24.0, 34.5]})\n'

C_SERIES = "```python\n" + SETUP + "print(stock)\n```"
O_SERIES = "```\nParacetamol    120\nAmoxicillin     45\nMetformin        0\nCetirizine     310\ndtype: int64\n```"
C_INDEX = "```python\n" + SETUP + "\nprint(stock[\"Metformin\"])\nprint(list(stock.index))\n```"
O_INDEX = "```\n0\n['Paracetamol', 'Amoxicillin', 'Metformin', 'Cetirizine']\n```"
C_FRAME = "```python\n" + SETUP + "\n" + REG + "print(register)\n```"
O_FRAME = "```\n             stock  price\nParacetamol    120   10.5\nAmoxicillin     45   85.0\nMetformin        0   24.0\nCetirizine     310   34.5\n```"
C_LOOK = "```python\n" + SETUP + REG + "\nprint(register.shape)\nprint(list(register.columns))\nprint(register[\"price\"])\n```"
O_LOOK = "```\n(4, 2)\n['stock', 'price']\nParacetamol    10.5\nAmoxicillin    85.0\nMetformin      24.0\nCetirizine     34.5\nName: price, dtype: float64\n```"
C_OLD = ("```python\n# Unit III: a list of dictionaries\n"
         "rows = [\n"
         "    {\"name\": \"Paracetamol\", \"stock\": 120},\n"
         "    {\"name\": \"Amoxicillin\", \"stock\": 45},\n"
         "    {\"name\": \"Metformin\", \"stock\": 0},\n"
         "    {\"name\": \"Cetirizine\", \"stock\": 310},\n"
         "]\n"
         "total = 0\n"
         "for r in rows:\n"
         "    total = total + r[\"stock\"]\n"
         "print(total)\n```")
O_OLD = "```\n475\n```"
C_NEW = "```python\n# Unit IV: the same question, asked of a column\n" + SETUP + REG + "\nprint(register[\"stock\"].sum())\n```"
O_NEW = "```\n475\n```"

WALK = (
    "import pandas as pd\n"
    "\n"
    "# Stock in the pharmacy, in strips of 10 tablets\n"
    + STOCK +
    "print(stock)\n"
    "print(\"Metformin strips:\", stock[\"Metformin\"])\n"
    "\n"
    "# The same four medicines, now with price as well\n"
    "register = pd.DataFrame({\"stock\": stock, \"price\": [10.5, 85.0, 24.0, 34.5]})\n"
    "print(register)\n"
    "print(\"Rows, columns:\", register.shape)\n"
    "print(\"Columns:\", list(register.columns))\n"
)
WALK_OUT = (
    "Paracetamol    120\n"
    "Amoxicillin     45\n"
    "Metformin        0\n"
    "Cetirizine     310\n"
    "dtype: int64\n"
    "Metformin strips: 0\n"
    "             stock  price\n"
    "Paracetamol    120   10.5\n"
    "Amoxicillin     45   85.0\n"
    "Metformin        0   24.0\n"
    "Cetirizine     310   34.5\n"
    "Rows, columns: (4, 2)\n"
    "Columns: ['stock', 'price']"
)

ASSAY = 'assay = pd.Series([99.2, 94.1, 101.5, 100.3], index=["B101", "B102", "B103", "B104"])\n'
REG3 = ('register = pd.DataFrame({"stock": [60, 0, 150], "price": [12.0, 45.5, 8.0]},\n'
        '                        index=["Ibuprofen", "Azithromycin", "ORS"])\n')

L = {
    "id": "4-1",
    "course": "bp101t",
    "unit": "Unit IV",
    "unitTitle": "Data Handling with Pandas",
    "number": "4.1",
    "title": "Series and DataFrames",
    "minutes": 20,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "The register that knows its own medicines",
        "md": "A pharmacy's stock register has a row for every medicine and a column for stock, price and expiry. In Unit III you could already hold that in Python: a list for each column, or a list of dictionaries for the rows. It worked, but every single question needed its own loop.\n\nThis unit changes the container. **pandas** keeps the whole register as **one object**, where every value knows which medicine it belongs to. Total stock becomes one line. Medicines out of stock becomes one line. The loops do not disappear; pandas has already written them for you.\n\nIt starts with two words you will use for the rest of your working life: **Series** and **DataFrame**.",
    },
    "learn": [
        "What a **Series** is: one column of values where every value carries a **label**",
        "How the **index** lets you ask by name, like `stock[\"Metformin\"]`, instead of by position",
        "What a **DataFrame** is: many columns sharing one index, which is a **table**",
        "How to look at a table: its **shape**, its **columns**, and one column on its own",
    ],
    "explanation": [
        {
            "heading": "A Series: one column, with a label for every value",
            "md": "A list keeps values **in order**, and you reach them by position: `stock[0]`, `stock[1]`. Nothing in the list says what each number counts.\n\nA pandas **Series** keeps the same values, and puts a **label** beside each one.\n\n" + C_SERIES + "\n" + O_SERIES + "\n\nTwo things to notice. First, the labels are printed on the left: the medicine names. Second, the last line, `dtype: int64`, is pandas telling you what kind of value the column holds: whole numbers. A column has **one** type, which is exactly what a real register column is like.",
            "callout": {
                "type": "definition",
                "title": "Series",
                "md": "A **Series** is a single column of data in which every value has a label. The labels together are called the **index**. Picture one column of the pharmacy's stock register: the medicine name on the left, its number on the right.",
            },
        },
        {
            "heading": "The index: ask by name, not by position",
            "md": "The labels are not decoration. They are how you reach a value.\n\n" + C_INDEX + "\n" + O_INDEX + "\n\n`stock[\"Metformin\"]` is `0`: the shelf is empty, not the value missing. And the labels must match **exactly** — `\"metformin\"` with a small m, or a stray space from a file, is a different label and pandas will refuse it.\n\nWith four medicines you could have counted positions yourself. With the two hundred medicines of a real pharmacy, asking by name is the whole difference.",
            "callout": {
                "type": "tip",
                "title": "Why labels win",
                "md": "In a list you have to remember that Metformin was the third medicine, and renumber everything the day a medicine is added. In a Series you ask for `\"Metformin\"` and pandas finds it, wherever it sits.",
            },
        },
        {
            "heading": "A DataFrame: many columns, one table",
            "md": "A register is not one column. It is stock **and** price **and** expiry, lined up so that each row is one medicine. In pandas that is a **DataFrame**: several columns that share one index.\n\n" + C_FRAME + "\n" + O_FRAME + "\n\nYou built it from a dictionary: each **key** became a column name, each **value** became the column. The medicine names were not repeated — `stock` already carried them, so the DataFrame took its index from there.\n\nA DataFrame is the shape of everything that follows. The CSV file in the next lesson, the cleaned dataset in 4.4, the grouped summary in 4.6: all of them are DataFrames.",
            "callout": {
                "type": "definition",
                "title": "DataFrame",
                "md": "A **DataFrame** is a table: rows labelled by the index, columns labelled by name. Each column is a Series, and they all share the same index, which is what keeps a row together.",
            },
        },
        {
            "heading": "Looking at a table: shape, columns, one column",
            "md": "Before you analyse a table, you look at it. Three habits, used by every data scientist, every time.\n\n" + C_LOOK + "\n" + O_LOOK + "\n\n`shape` gives **(rows, columns)** — four medicines, two columns. `columns` gives the column names. And `register[\"price\"]` pulls one column out, which comes back as a **Series**, with the medicine names still attached. That is why a Series was worth learning first: every column you take out of a table is one.",
            "callout": {
                "type": "warning",
                "title": "One bracket or two",
                "md": "`register[\"stock\"]` gives you one column as a **Series**. `register[[\"stock\"]]`, with two brackets, gives you a **DataFrame** with one column in it. The same numbers, a different shape — and the error you will hit in 4.5 when you ask for several columns with one bracket.",
            },
        },
        {
            "heading": "So was Unit III wasted?",
            "md": "No. pandas is written **in** the loops and dictionaries you have been learning, and you can see it in the two versions of one question — the total stock in the pharmacy.\n\n" + C_OLD + "\n" + O_OLD + "\n\nThe same question, asked of a column:\n\n" + C_NEW + "\n" + O_NEW + "\n\nThe second one is not cleverer. It is the same loop, already written, already tested, and it reads like the question. That is the whole bargain of this unit: you give up writing the loop, and in exchange you must know exactly what shape your data is in.\n\nLists and dictionaries are still the right tool for a handful of values. From a few dozen rows upward, with real columns of real types, a DataFrame is the honest answer.",
        },
    ],
    "walkthrough": {
        "intro": "This program builds the stock column of a pharmacy register as a Series, then puts it next to a price column to make a DataFrame, and looks at the table it has made.",
        "filename": "stock_register.py",
        "code": WALK,
        "output": WALK_OUT,
        "steps": [
            {"line": None, "say": "This program builds a pharmacy's stock register: first one column as a Series, then the whole table as a DataFrame.", "output": None, "audio": "step-01.mp3"},
            {"line": 1, "say": "pandas is the library for tables. Everyone imports it as pd, so almost every pandas program you will ever read starts with this line.", "output": None, "audio": "step-02.mp3", "vars": {"pd": "<the pandas library>"}},
            {"line": 4, "say": "pd dot Series takes the values, and index takes a label for each one. Four stock counts, four medicine names.", "output": None, "audio": "step-03.mp3", "vars": {"stock": "a Series of 4 values"}},
            {"line": 8, "say": "Printing a Series shows the labels on the left and the values on the right. The last line says the column holds whole numbers.", "output": "Paracetamol    120\nAmoxicillin     45\nMetformin        0\nCetirizine     310\ndtype: int64", "audio": "step-04.mp3"},
            {"line": 9, "say": "Now ask by name. Metformin's stock is zero, so that shelf is empty.", "output": "Metformin strips: 0", "audio": "step-05.mp3"},
            {"line": 12, "say": "pd dot DataFrame takes a dictionary: each key becomes a column name. The stock column already carries the medicine names, so the table takes its index from there.", "output": None, "audio": "step-06.mp3", "vars": {"register": "a DataFrame, 4 rows x 2 columns"}},
            {"line": 13, "say": "Printed, it is the register: one row per medicine, one column per thing you know about it.", "output": "             stock  price\nParacetamol    120   10.5\nAmoxicillin     45   85.0\nMetformin        0   24.0\nCetirizine     310   34.5", "audio": "step-07.mp3"},
            {"line": 14, "say": "shape is rows first, then columns: four medicines, two columns.", "output": "Rows, columns: (4, 2)", "audio": "step-08.mp3"},
            {"line": 15, "say": "And columns gives their names. Four lines of code, and the whole register is one object you can ask questions of.", "output": "Columns: ['stock', 'price']", "audio": "step-09.mp3"},
        ],
        "keyTerms": [
            {"term": "import pandas as pd", "meaning": "Loads the pandas library and gives it the short name pd. The convention everywhere."},
            {"term": "pd.Series(values, index=labels)", "meaning": "Makes one labelled column from a list of values and a list of labels."},
            {"term": "index", "meaning": "The labels of a Series or of a DataFrame's rows."},
            {"term": "pd.DataFrame({...})", "meaning": "Makes a table from a dictionary: each key is a column name, each value is that column."},
            {"term": "df.shape", "meaning": "(number of rows, number of columns)."},
            {"term": "df[\"name\"]", "meaning": "Takes one column out of the table, as a Series."},
        ],
    },
    "errors": {
        "intro": "Both of these come from the two things pandas is strict about: labels, and lengths.",
        "examples": [
            {
                "title": "A label that is not in the index",
                "code": "import pandas as pd\n\nstock = pd.Series(\n    [120, 45, 0, 310],\n    index=[\"Paracetamol\", \"Amoxicillin\", \"Metformin\", \"Cetirizine\"],\n)\nprint(stock[\"Paracetmol\"])",
                "output": "KeyError: 'Paracetmol'",
                "errorLine": 7,
                "md": "`Paracetmol` is missing an a. pandas does not guess: a label either matches exactly or it is a `KeyError`. Print `list(stock.index)` to see the labels you really have. When the labels came from a file, the usual culprit is an invisible space, like `\"Paracetamol \"`.",
            },
            {
                "title": "Columns of different lengths",
                "code": "import pandas as pd\n\nregister = pd.DataFrame({\n    \"medicine\": [\"Paracetamol\", \"Amoxicillin\", \"Metformin\"],\n    \"stock\": [120, 45],\n})\nprint(register)",
                "output": "ValueError: All arrays must be of the same length",
                "errorLine": 3,
                "md": "Three medicines, two stock counts. A table cannot have a row with a name and no stock, so pandas refuses to build it. Count your lists, or leave the value as `None` to say the number is genuinely unknown.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Pairing a column with a plain list in a different order",
            "see": "No error, but every price is attached to the wrong medicine",
            "fix": "A plain list is matched **by position**; a Series is matched **by label**. Either keep the list in the same order as the index, or build the second column as a Series with its own labels.",
        },
        {
            "mistake": "Reading `len(register)` as the number of columns",
            "see": "No error, but the count is wrong in every report that uses it",
            "fix": "`len()` on a DataFrame counts **rows**. For both numbers use `register.shape`.",
        },
        {
            "mistake": "Reaching a column as `register.stock` because it is shorter",
            "see": "No error now; it breaks the day a column is named `unit price` or `class`",
            "fix": "Write `register[\"stock\"]`. Brackets work for every column name, including names with spaces.",
        },
        {
            "mistake": "Reading a `0` in the stock column as missing data",
            "see": "No error, but 'out of stock' is counted as 'not recorded'",
            "fix": "`0` is a measurement: zero strips on the shelf. Unknown is `NaN`, which lesson 4.4 is about. The two must never be mixed in a register.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "A Series of assay values",
            "md": "Four batches were assayed. Make a **Series** named `assay` from the values `99.2`, `94.1`, `101.5`, `100.3`, labelled `\"B101\"`, `\"B102\"`, `\"B103\"`, `\"B104\"`, in that order. Print it. The output must be exactly:",
            "expectedOutput": "B101     99.2\nB102     94.1\nB103    101.5\nB104    100.3\ndtype: float64",
            "starterCode": "import pandas as pd\n\n# Make the Series assay here\n\n\n# Print it\n",
            "hints": [
                "pd.Series(values, index=labels) — both are lists.",
                "assay = pd.Series([99.2, 94.1, 101.5, 100.3], index=[\"B101\", \"B102\", \"B103\", \"B104\"])",
            ],
            "solution": "import pandas as pd\n\n# Make the Series assay here\n" + ASSAY + "\n# Print it\nprint(assay)",
            "check": {"type": "exactOutput", "mustContain": ["pd.Series", "index="]},
        },
        {
            "id": "t2",
            "title": "Ask for one batch by name",
            "md": "The Series is made for you. Print the assay of batch **B103** by its label, then print how many batches there are. The output must be exactly:",
            "expectedOutput": "101.5\n4",
            "starterCode": "import pandas as pd\n\n" + ASSAY + "\n# Print the assay of B103\n\n# Print how many batches there are\n",
            "hints": [
                "Use the label inside square brackets, as a string.",
                "print(assay[\"B103\"]) and print(len(assay))",
            ],
            "solution": "import pandas as pd\n\n" + ASSAY + "\n# Print the assay of B103\nprint(assay[\"B103\"])\n# Print how many batches there are\nprint(len(assay))",
            "check": {"type": "exactOutput", "mustContain": ["assay[", "len("]},
        },
        {
            "id": "t3",
            "title": "Build the register",
            "md": "Make a **DataFrame** named `register` with a `stock` column of `60`, `0`, `150` and a `price` column of `12.0`, `45.5`, `8.0`, with the rows labelled `\"Ibuprofen\"`, `\"Azithromycin\"`, `\"ORS\"`. Print the table, then its shape. The output must be exactly:",
            "expectedOutput": "              stock  price\nIbuprofen        60   12.0\nAzithromycin      0   45.5\nORS             150    8.0\n(3, 2)",
            "starterCode": "import pandas as pd\n\n# Make the DataFrame register here\n\n\n# Print the table, then its shape\n",
            "hints": [
                "pd.DataFrame({\"stock\": [...], \"price\": [...]}, index=[...])",
                "print(register) on one line, print(register.shape) on the next.",
            ],
            "solution": "import pandas as pd\n\n# Make the DataFrame register here\n" + REG3 + "\n# Print the table, then its shape\nprint(register)\nprint(register.shape)",
            "check": {"type": "exactOutput", "mustContain": ["pd.DataFrame", ".shape"]},
        },
        {
            "id": "t4",
            "title": "Two questions about one column",
            "md": "The register is made for you. Take the `stock` column and print the **total** number of strips, then how many medicines are **out of stock** (stock equal to `0`). The output must be exactly:",
            "expectedOutput": "Total strips: 210\nOut of stock: 1",
            "starterCode": "import pandas as pd\n\n" + REG3 + "\n# Print the total strips\nprint(\"Total strips:\", )\n\n# Print how many medicines are out of stock\nprint(\"Out of stock:\", )\n",
            "hints": [
                "register[\"stock\"] is a Series, and a Series has .sum().",
                "(register[\"stock\"] == 0) gives True/False for each row, and .sum() counts the Trues.",
            ],
            "solution": "import pandas as pd\n\n" + REG3 + "\n# Print the total strips\nprint(\"Total strips:\", register[\"stock\"].sum())\n\n# Print how many medicines are out of stock\nprint(\"Out of stock:\", (register[\"stock\"] == 0).sum())",
            "solutionNote": "`(register[\"stock\"] == 0)` asks the question of every row at once and gives a column of True and False. Summing it counts the Trues, because True counts as 1 — the same trick you used with NumPy in 3.6.",
            "check": {"type": "exactOutput", "mustContain": ["[\"stock\"]", ".sum()"]},
        },
    ],
    "quiz": [
        {
            "q": "What does a Series have that a plain Python list does not?",
            "options": ["A label for every value", "More values", "Colour", "A file name"],
            "answer": 0,
            "why": "A Series is a column of values plus an index: a label for each value. A list has only positions.",
        },
        {
            "q": "What is a DataFrame?",
            "options": ["A single column of labelled values", "A table: several columns sharing one index", "A file on the disk", "Another name for a list of lists"],
            "answer": 1,
            "why": "Each column of a DataFrame is a Series, and they share one index, which is what holds a row together.",
        },
        {
            "q": "`stock = pd.Series([120, 45, 0], index=[\"A\", \"B\", \"C\"])`. What does `stock[\"B\"]` give?",
            "options": ["0", "45", "120", "KeyError"],
            "answer": 1,
            "why": "The label \"B\" is on the second value, 45. The index is how you reach a value by name.",
            "code": True,
        },
        {
            "q": "A register has 50 medicines and 4 columns. What does `register.shape` give?",
            "options": ["(4, 50)", "(50, 4)", "200", "50"],
            "answer": 1,
            "why": "shape is always (rows, columns): 50 rows of medicines, 4 columns.",
        },
        {
            "q": "What does `register[\"price\"]` give back?",
            "options": ["A Series", "A DataFrame", "A list", "A single number"],
            "answer": 0,
            "why": "One column out of a table is a Series, with the row labels still attached. Two brackets, register[[\"price\"]], would give a DataFrame.",
            "code": True,
        },
        {
            "q": "Why is `import pandas as pd` written that way?",
            "options": ["pandas only works with pd", "pd is a shorter name for the same library, and it is the convention everyone follows", "It loads a smaller version", "It makes the program faster"],
            "answer": 1,
            "why": "`as pd` is only a nickname. It is the convention in every book and every repository, so pandas code is instantly readable.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "Define Series and DataFrame in pandas.",
                "marks": 2,
                "md": "**Series**: a one-dimensional labelled column of data. Every value has a label, and the labels together are the **index**. All values are of one type.\n\n**DataFrame**: a two-dimensional labelled table. Each column is a Series, and all the columns share one index, so a row stays together. It is the structure a CSV file becomes in pandas.",
            },
            {
                "q": "What is the index of a pandas object? State one advantage of labels over positions.",
                "marks": 2,
                "md": "The **index** is the set of labels attached to the values of a Series, or to the rows of a DataFrame.\n\nAdvantage: a value can be asked for by name (`stock[\"Metformin\"]`) instead of by position, so the code does not change when rows are added, removed or sorted.",
            },
            {
                "q": "Write a Python program to create a Series of the stock of three medicines and print the stock of one of them.",
                "marks": 2,
                "md": "```python\nimport pandas as pd\n\nstock = pd.Series([120, 45, 0], index=[\"Paracetamol\", \"Amoxicillin\", \"Metformin\"])\nprint(stock)\nprint(stock[\"Amoxicillin\"])\n```",
            },
        ],
        "long": [
            {
                "q": "Distinguish between a list, a Series and a DataFrame, with an example of each.",
                "marks": 5,
                "md": "**List** — plain Python, values in order, reached by position. Any types may be mixed.\n`stock = [120, 45, 0]` ; `stock[0]` is 120.\n\n**Series** — pandas, one column, every value labelled by the index, one type for the whole column, with ready-made methods such as `.sum()` and `.mean()`.\n`stock = pd.Series([120, 45, 0], index=[\"Paracetamol\", \"Amoxicillin\", \"Metformin\"])` ; `stock[\"Metformin\"]` is 0.\n\n**DataFrame** — pandas, many columns sharing one index: a table. Each column is a Series and may have its own type.\n`register = pd.DataFrame({\"stock\": [120, 45, 0], \"price\": [10.5, 85.0, 24.0]}, index=[\"Paracetamol\", \"Amoxicillin\", \"Metformin\"])` ; `register.shape` is (3, 2).\n\n**In short**: a list holds values, a Series holds labelled values, a DataFrame holds labelled rows across several columns. Use a list for a handful of values, a DataFrame for a dataset.",
            },
            {
                "q": "Write a Python program that builds a DataFrame of a pharmacy stock register with columns stock and price, and prints the table, its shape, its column names and the total stock.",
                "marks": 5,
                "md": "```python\nimport pandas as pd\n\nregister = pd.DataFrame(\n    {\"stock\": [120, 45, 0, 310], \"price\": [10.5, 85.0, 24.0, 34.5]},\n    index=[\"Paracetamol\", \"Amoxicillin\", \"Metformin\", \"Cetirizine\"],\n)\n\nprint(register)\nprint(\"Rows, columns:\", register.shape)\nprint(\"Columns:\", list(register.columns))\nprint(\"Total strips:\", register[\"stock\"].sum())\n```\n\nOutput:\n\n```\n             stock  price\nParacetamol    120   10.5\nAmoxicillin     45   85.0\nMetformin        0   24.0\nCetirizine     310   34.5\nRows, columns: (4, 2)\nColumns: ['stock', 'price']\nTotal strips: 475\n```",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 4.1 · Series and DataFrames",
        "children": [
            {"label": "pandas", "children": [{"label": "import pandas as pd"}, {"label": "Library for tables"}, {"label": "Built on NumPy"}]},
            {"label": "Series", "children": [{"label": "One labelled column"}, {"label": "pd.Series(values, index=)"}, {"label": "One type, shown as dtype"}]},
            {"label": "Index", "children": [{"label": "The labels"}, {"label": "stock[\"Metformin\"]"}, {"label": "Must match exactly"}]},
            {"label": "DataFrame", "children": [{"label": "Many columns, one index"}, {"label": "pd.DataFrame({...})"}, {"label": "A row stays together"}]},
            {"label": "Looking at it", "children": [{"label": "shape = (rows, cols)"}, {"label": "columns = the names"}, {"label": "df[\"col\"] is a Series"}]},
        ],
    },
    "summary": [
        "A **Series** is one column of values where every value has a **label**; the labels together are the **index**.",
        "The index lets you ask by name — `stock[\"Metformin\"]` — and a label must match exactly or you get a `KeyError`.",
        "A **DataFrame** is a table: several columns that share one index, so each row stays together. Every column of it is a Series.",
        "Look at a table before you use it: `shape` for (rows, columns), `columns` for the names, `df[\"name\"]` for one column.",
        "pandas has not replaced Unit III; it has already written the loops. `register[\"stock\"].sum()` is the `for` loop you wrote in 3.1, done for you.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["pandas series and dataframe for beginners", "python pandas dataframe basics tutorial"],
    },
    "animations": [
        {
            "id": "table",
            "title": "From a list to a table",
            "afterExplanation": 2,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "list", "type": "card", "title": "a plain list", "icon": "\U0001f4dd", "color": "slate", "mono": True,
                 "lines": ["[120, 45, 0, 310]", "position  0   1  2   3"],
                 "desktop": {"x": 40, "y": 24, "w": 330, "h": 86}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 76}},
                {"id": "p1", "type": "pill", "text": "Give every value a label", "color": "indigo",
                 "desktop": {"x": 40, "y": 122, "w": 330, "h": 30}, "mobile": {"x": 16, "y": 98, "w": 328, "h": 30}},
                {"id": "series", "type": "card", "title": "stock · a Series", "icon": "\U0001f48a", "color": "indigo", "mono": True,
                 "lines": ["Paracetamol    120", "Amoxicillin     45", "Metformin        0", "Cetirizine     310"],
                 "desktop": {"x": 40, "y": 164, "w": 330, "h": 150}, "mobile": {"x": 16, "y": 136, "w": 328, "h": 124}},
                {"id": "p2", "type": "pill", "text": "A second column, the same labels", "color": "amber",
                 "desktop": {"x": 430, "y": 122, "w": 330, "h": 30}, "mobile": {"x": 16, "y": 268, "w": 328, "h": 30}},
                {"id": "price", "type": "card", "title": "price · a Series", "icon": "₹", "color": "amber", "mono": True,
                 "lines": ["Paracetamol   10.5", "Amoxicillin   85.0", "Metformin     24.0", "Cetirizine    34.5"],
                 "desktop": {"x": 430, "y": 164, "w": 330, "h": 150}, "mobile": {"x": 16, "y": 306, "w": 328, "h": 124}},
                {"id": "frame", "type": "box", "label": "register", "value": "a DataFrame · 4 rows × 2 columns", "color": "emerald",
                 "desktop": {"x": 430, "y": 24, "w": 330, "h": 86}, "mobile": {"x": 16, "y": 438, "w": 328, "h": 70}},
                {"id": "out", "type": "terminal", "title": "Output",
                 "desktop": {"x": 40, "y": 334, "w": 720, "h": 104}, "mobile": {"x": 16, "y": 516, "w": 328, "h": 74}},
            ],
            "steps": [
                {"say": "In Unit three, four stock counts lived in a list. The numbers are there, but nothing in the list says which medicine each one belongs to.", "audio": "anim-table-01.mp3",
                 "actions": [{"do": "show", "target": "list"}, {"do": "show", "target": "out"}, {"do": "highlightLine", "target": "list", "line": 0}]},
                {"say": "pandas adds a label to every value. The labels together are called the index.", "audio": "anim-table-02.mp3",
                 "actions": [{"do": "show", "target": "p1"}, {"do": "pulse", "target": "p1"}]},
                {"say": "Now it is a Series: one column, and every number carries its medicine's name. Metformin is zero, so that shelf is empty.", "audio": "anim-table-03.mp3",
                 "actions": [{"do": "show", "target": "series"}, {"do": "pulse", "target": "series"}, {"do": "highlightLine", "target": "series", "line": 2}]},
                {"say": "Price is a second Series, with the same four labels.", "audio": "anim-table-04.mp3",
                 "actions": [{"do": "show", "target": "p2"}, {"do": "show", "target": "price"}, {"do": "pulse", "target": "price"}]},
                {"say": "Put the two Series side by side, matched label to label, and you have a DataFrame: the register as one table.", "audio": "anim-table-05.mp3",
                 "actions": [{"do": "show", "target": "frame"}, {"do": "connect", "id": "c1", "from": "series", "to": "frame", "color": "indigo"}, {"do": "connect", "id": "c2", "from": "price", "to": "frame", "color": "amber"}, {"do": "pulse", "target": "frame"}]},
                {"say": "Four rows, two columns. One object now holds the whole register, and every question in this unit will be asked of it.", "audio": "anim-table-06.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "Rows, columns: (4, 2)"}, {"do": "appendOutput", "target": "out", "text": "Columns: ['stock', 'price']"}, {"do": "appendOutput", "target": "out", "text": "Total strips: 475"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out = os.path.join(root, "content", "bp101t", "4-1", "en.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(L, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
