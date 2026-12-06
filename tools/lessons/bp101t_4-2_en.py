"""Lesson 4.2 (English). Run to write content/bp101t/4-2/en.json."""
import json
import os
import subprocess
import sys

# The store's file. Written by the program itself, so the lesson has a file to read in the browser.
WRITE_STOCK = r'''with open("stock.csv", "w") as f:
    f.write("medicine,stock,price,expiry\n")
    f.write("Paracetamol,120,10.5,2027-03\n")
    f.write("Amoxicillin,45,85.0,2026-08\n")
    f.write("Metformin,0,24.0,2027-11\n")
    f.write("Cetirizine,310,34.5,2026-12\n")
'''
WRITE_QC = r'''with open("qc.csv", "w") as f:
    f.write("batch,drug,assay\n")
    f.write("B101,Paracetamol,99.2\n")
    f.write("B102,Paracetamol,94.1\n")
    f.write("B103,Metformin,101.5\n")
'''
WRITE_TAB = r'''with open("dissolution.txt", "w") as f:
    f.write("minute\tpercent\n5\t32\n15\t68\n30\t91\n")
'''
MAKE_BOOK = '''def make_workbook():
    march = pd.DataFrame({"medicine": ["Paracetamol", "ORS"], "strips": [200, 80]})
    april = pd.DataFrame({"medicine": ["Paracetamol", "ORS", "Cetirizine"],
                          "strips": [150, 120, 60]})
    with pd.ExcelWriter("purchase.xlsx") as book:
        march.to_excel(book, sheet_name="March", index=False)
        april.to_excel(book, sheet_name="April", index=False)


make_workbook()
'''
HEAD = "import pandas as pd\n\n"


def py(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


def out(text):
    return "```\n" + text + "\n```"


C_READ = py(HEAD + WRITE_STOCK + "\nregister = pd.read_csv(\"stock.csv\")\nprint(register)")
O_READ = out("      medicine  stock  price   expiry\n0  Paracetamol    120   10.5  2027-03\n1  Amoxicillin     45   85.0  2026-08\n2    Metformin      0   24.0  2027-11\n3   Cetirizine    310   34.5  2026-12")
C_COLS = py(HEAD + WRITE_STOCK + "\nregister = pd.read_csv(\"stock.csv\", index_col=\"medicine\",\n                       usecols=[\"medicine\", \"stock\", \"expiry\"])\nprint(register)")
O_COLS = out("             stock   expiry\nmedicine                   \nParacetamol    120  2027-03\nAmoxicillin     45  2026-08\nMetformin        0  2027-11\nCetirizine     310  2026-12")
C_SEP = py(HEAD + "# A dissolution tester saves its readings separated by tabs\n" + WRITE_TAB + "\nwrong = pd.read_csv(\"dissolution.txt\")\nprint(wrong.shape)\n\nright = pd.read_csv(\"dissolution.txt\", sep=\"\\t\")\nprint(right)\nprint(right.shape)")
O_SEP = out("(3, 1)\n   minute  percent\n0       5       32\n1      15       68\n2      30       91\n(3, 2)")
C_XL = py(HEAD + "# The purchase department's workbook: one sheet per month\n" + MAKE_BOOK + "\napril = pd.read_excel(\"purchase.xlsx\", sheet_name=\"April\")\nprint(april)\nprint(list(pd.read_excel(\"purchase.xlsx\", sheet_name=None)))")
O_XL = out("      medicine  strips\n0  Paracetamol     150\n1          ORS     120\n2   Cetirizine      60\n['March', 'April']")
C_WRITE = py(HEAD + "register = pd.DataFrame({\"stock\": [120, 45], \"price\": [10.5, 85.0]},\n                        index=[\"Paracetamol\", \"Amoxicillin\"])\nregister.index.name = \"medicine\"\nregister[\"value\"] = register[\"stock\"] * register[\"price\"]\n\nregister.to_csv(\"stock_value.csv\")\nprint(open(\"stock_value.csv\").read())")
O_WRITE = out("medicine,stock,price,value\nParacetamol,120,10.5,1260.0\nAmoxicillin,45,85.0,3825.0\n")
C_NOINDEX = py(HEAD + "orders = pd.DataFrame({\"medicine\": [\"ORS\", \"Cetirizine\"], \"strips\": [80, 60]})\norders.to_csv(\"orders.csv\")\nprint(pd.read_csv(\"orders.csv\"))")
O_NOINDEX = out("   Unnamed: 0    medicine  strips\n0           0         ORS      80\n1           1  Cetirizine      60")

WALK = (HEAD + "# The store sends today's stock as a CSV file\n" + WRITE_STOCK
        + "\nregister = pd.read_csv(\"stock.csv\", index_col=\"medicine\")\n"
        + "print(register)\n"
        + "print(\"Rows, columns:\", register.shape)\n"
        + "print(\"Total strips:\", register[\"stock\"].sum())\n")
TABLE = ("             stock  price   expiry\n"
         "medicine                          \n"
         "Paracetamol    120   10.5  2027-03\n"
         "Amoxicillin     45   85.0  2026-08\n"
         "Metformin        0   24.0  2027-11\n"
         "Cetirizine     310   34.5  2026-12")
WALK_OUT = TABLE + "\nRows, columns: (4, 3)\nTotal strips: 475"

L = {
    "id": "4-2",
    "course": "bp101t",
    "unit": "Unit IV",
    "unitTitle": "Data Handling with Pandas",
    "number": "4.2",
    "title": "Reading CSV and Excel files",
    "minutes": 22,
    "free": False,
    "audioLanguages": ["en", "hi", "kn"],
    "hook": {
        "title": "Nobody types the data in",
        "md": "No real dataset starts life inside a Python program. The QC lab's instrument exports a CSV file. The dissolution tester saves a text file. The purchase department keeps a workbook in Excel, one sheet for every month. Your work begins the moment that file lands on your desk.\n\nIn lesson 3.5 you read a CSV file with `csv.DictReader`: a loop over the lines, and `float()` on every number, one value at a time. pandas does all of it in **one line**, and hands you back the DataFrame you met in 4.1, numbers already numbers.\n\nThis lesson is about that line, and about the few settings that decide whether it reads your file correctly.",
    },
    "learn": [
        "How to read a CSV file into a DataFrame with **pd.read_csv()**, numbers arriving as numbers",
        "How to choose the row labels with **index_col**, and only the columns you need with **usecols**",
        "How to read files split by something other than commas, like tab-separated instrument exports, with **sep**",
        "How to read an **Excel** workbook and pick its **sheet** with **pd.read_excel()**, and write results out with **to_csv()**",
    ],
    "explanation": [
        {
            "heading": "One line instead of a loop",
            "md": "Here is a pharmacy's stock file being read. The `with open(...)` block only creates the file, standing in for the store emailing it to you; the line that matters is `pd.read_csv`.\n\n" + C_READ + "\n" + O_READ + "\n\nThree things happened that took a whole loop in 3.5. The **header** row became the column names. Every line became a row. And `stock` and `price` arrived as **numbers**, because pandas looked at each column and decided its type for you — no `float()` anywhere.\n\nThe `0 1 2 3` down the left is an index pandas made up, because nothing told it which column holds the labels. That is the first setting to learn.",
            "callout": {
                "type": "definition",
                "title": "pd.read_csv()",
                "md": "`pd.read_csv(\"file.csv\")` reads a CSV file into a DataFrame. The first line is taken as the header (column names), each following line becomes a row, and columns of numbers are turned into numbers.",
            },
        },
        {
            "heading": "Choose the labels and the columns: index_col and usecols",
            "md": "**index_col** names the column that should become the row labels. **usecols** lists the only columns you want read.\n\n" + C_COLS + "\n" + O_COLS + "\n\nThe medicine names are now the index, so `register[\"stock\"][\"Metformin\"]` works exactly as in 4.1. The `price` column was never loaded at all. The word `medicine` on its own line is the **name of the index**: pandas remembers which column the labels came from.\n\nNote that `usecols` must include the `index_col` column, or pandas has no labels to use.",
            "callout": {
                "type": "tip",
                "title": "Read only what you need",
                "md": "A hospital pharmacy export can have forty columns: supplier codes, GST rates, rack numbers. `usecols` keeps your table to the three you are actually asking about, which makes every later print readable and every later mistake easier to spot.",
            },
        },
        {
            "heading": "Not every file uses commas: sep",
            "md": "A comma is only one way to split a line. Many lab instruments save **tab-separated** text instead. Read such a file as if it were comma-separated and pandas will not complain — it will just get it wrong.\n\n" + C_SEP + "\n" + O_SEP + "\n\n`wrong` has **one** column, because there was no comma to split on: each whole line, tabs and all, became a single value. Telling pandas the real **delimiter** with `sep=\"\\t\"` (the code for a tab) gives the two columns the instrument meant.",
            "callout": {
                "type": "warning",
                "title": "One column means a wrong separator",
                "md": "If `shape` says your file has just **one** column but you can see several in it, the separator is wrong. Open the file as text, look at what sits between the values (`,` `;` or a tab), and pass that as `sep`.",
            },
        },
        {
            "heading": "Excel workbooks and their sheets",
            "md": "An Excel file is a **workbook**, and a workbook holds one or more **sheets**. `pd.read_excel` reads one sheet into a DataFrame; `sheet_name` says which. The function at the top only builds the workbook the purchase department would send you.\n\n" + C_XL + "\n" + O_XL + "\n\nWith `sheet_name=\"April\"` you get April. Leave `sheet_name` out and you get the **first** sheet, whatever it is called. And `sheet_name=None` reads every sheet at once into a dictionary, sheet name to DataFrame, which is how the second print listed both months.\n\npandas reads `.xlsx` files through a helper library called **openpyxl**. On your own laptop, install it once with `pip install openpyxl`. In Champ Lab it is fetched automatically the first time you run Excel code, which takes a few seconds.",
            "callout": {
                "type": "definition",
                "title": "Workbook and sheet",
                "md": "A **workbook** is one Excel file (`.xlsx`). A **sheet** is one tab inside it: one table. `pd.read_excel(\"file.xlsx\", sheet_name=\"April\")` reads the sheet called April.",
            },
        },
        {
            "heading": "Writing results out: to_csv",
            "md": "Reading is half the job. Once you have worked something out, `to_csv` writes the DataFrame back to a file that anyone can open in Excel.\n\n" + C_WRITE + "\n" + O_WRITE + "\n\nThe new `value` column is stock times price for every row at once, the same vectorised arithmetic you met in NumPy. The index was written as the first column, under its name `medicine`, which is what you want when the index carries real labels.\n\nWhen the index is only the made-up `0 1 2`, it is not data, and writing it causes trouble:\n\n" + C_NOINDEX + "\n" + O_NOINDEX + "\n\nRead the file back and the old index returns as a column called `Unnamed: 0`. Write such tables with `to_csv(\"orders.csv\", index=False)`.",
            "callout": {
                "type": "warning",
                "title": "Never write over the file you read",
                "md": "Give results a **new** file name, like `stock_value.csv`. If you `to_csv` onto the store's own `stock.csv`, the original is gone, exactly as with `open(\"qc.csv\", \"w\")` in 3.7.",
            },
        },
    ],
    "walkthrough": {
        "intro": "This program receives the store's stock file, reads it into a DataFrame with the medicine names as labels, and answers its first question.",
        "filename": "stock_import.py",
        "code": WALK,
        "output": WALK_OUT,
        "steps": [
            {"line": None, "say": "This program reads a pharmacy's stock file into a DataFrame and answers a question about it.", "output": None, "audio": "step-01.mp3"},
            {"line": 1, "say": "First, pandas, under its usual short name pd.", "output": None, "audio": "step-02.mp3", "vars": {"pd": "<the pandas library>"}},
            {"line": 4, "say": "These lines only create the file, standing in for the store sending it to you. In real work the file would already be on your computer.", "output": None, "audio": "step-03.mp3"},
            {"line": 5, "say": "The first line of the file is the header: the names of the four columns, separated by commas.", "output": None, "audio": "step-04.mp3"},
            {"line": 6, "say": "Then one line per medicine: its name, stock, price and expiry month.", "output": None, "audio": "step-05.mp3"},
            {"line": 11, "say": "Here is the whole import: read csv, with index col set to medicine, so the names become the row labels.", "output": None, "audio": "step-06.mp3", "vars": {"register": "a DataFrame, 4 rows x 3 columns"}},
            {"line": 12, "say": "The register, read from the file. The word medicine on its own line is the name of the index.", "output": TABLE, "audio": "step-07.mp3"},
            {"line": 13, "say": "Four rows and three columns. The medicine names are labels now, so they are not counted as a column.", "output": "Rows, columns: (4, 3)", "audio": "step-08.mp3"},
            {"line": 14, "say": "And because stock arrived as numbers, it can be added straight away: four hundred and seventy five strips. No float anywhere.", "output": "Total strips: 475", "audio": "step-09.mp3"},
        ],
        "keyTerms": [
            {"term": "pd.read_csv(\"file.csv\")", "meaning": "Reads a CSV file into a DataFrame; the header becomes the column names."},
            {"term": "index_col=\"name\"", "meaning": "Uses that column as the row labels."},
            {"term": "usecols=[...]", "meaning": "Reads only the columns listed."},
            {"term": "sep=\"\\t\"", "meaning": "The character that separates values; \\t is a tab."},
            {"term": "pd.read_excel(\"file.xlsx\", sheet_name=\"April\")", "meaning": "Reads one sheet of an Excel workbook into a DataFrame."},
            {"term": "df.to_csv(\"new.csv\", index=False)", "meaning": "Writes a DataFrame to a CSV file, without the made-up 0 1 2 index."},
        ],
    },
    "errors": {
        "intro": "Both errors come from asking for something by a name that is not quite right: a file, or a column.",
        "examples": [
            {
                "title": "A file name that does not exist",
                "code": "import pandas as pd\n\nregister = pd.read_csv(\"Stock.csv\")",
                "output": "FileNotFoundError: [Errno 2] No such file or directory: 'Stock.csv'",
                "errorLine": 3,
                "md": "The file is `stock.csv`, with a small s. File names are matched exactly, like labels. Check the spelling and the extension, and remember that the name is looked up in the folder your program runs from. (In Champ Lab the message says `[Errno 44]` instead of `[Errno 2]`, because Python there runs inside your browser; the meaning is the same.)",
            },
            {
                "title": "A column in usecols that the file does not have",
                "code": "import pandas as pd\n\nwith open(\"stock.csv\", \"w\") as f:\n    f.write(\"medicine,stock,price\\nParacetamol,120,10.5\\n\")\nregister = pd.read_csv(\"stock.csv\", usecols=[\"medicine\", \"Stock\"])",
                "output": "ValueError: Usecols do not match columns, columns expected but not found: ['Stock']",
                "errorLine": 5,
                "md": "pandas even tells you which name it could not find: `Stock`, while the header says `stock`. Copy column names from the header itself, or read the file once without `usecols` and print `list(df.columns)`.",
            },
        ],
    },
    "mistakes": [
        {
            "mistake": "Reading a tab-separated file without `sep=\"\\t\"`",
            "see": "No error, but the table has one column holding whole lines",
            "fix": "Check `shape` right after reading. One column means the separator is wrong; pass the real one as `sep`.",
        },
        {
            "mistake": "Reading a workbook without `sheet_name`",
            "see": "No error, but you analyse March when you meant April",
            "fix": "Leaving it out reads the **first** sheet. Always name the sheet you want.",
        },
        {
            "mistake": "Writing a table with a made-up index using plain `to_csv(\"file.csv\")`",
            "see": "No error now; reading it back adds a column called `Unnamed: 0`",
            "fix": "Use `index=False` when the index is only `0 1 2`. Keep it when the index is real labels, like medicine names.",
        },
        {
            "mistake": "Saving results under the name of the file you read",
            "see": "No error, but the store's original data is overwritten",
            "fix": "Write to a new file name, like `stock_value.csv`.",
        },
    ],
    "tasks": [
        {
            "id": "t1",
            "title": "Read the QC file",
            "md": "The QC lab's file `qc.csv` is created for you. Read it into a DataFrame named `qc` with **pd.read_csv** and print it. The output must be exactly:",
            "expectedOutput": "  batch         drug  assay\n0  B101  Paracetamol   99.2\n1  B102  Paracetamol   94.1\n2  B103    Metformin  101.5",
            "starterCode": HEAD + "# The QC lab's file (created here so there is a file to read)\n" + WRITE_QC + "\n# Read qc.csv into qc and print it\n",
            "hints": [
                "pd.read_csv takes the file name as a string.",
                "qc = pd.read_csv(\"qc.csv\") then print(qc)",
            ],
            "solution": HEAD + "# The QC lab's file (created here so there is a file to read)\n" + WRITE_QC + "\n# Read qc.csv into qc and print it\nqc = pd.read_csv(\"qc.csv\")\nprint(qc)",
            "check": {"type": "exactOutput", "mustContain": ["pd.read_csv"]},
        },
        {
            "id": "t2",
            "title": "Batch numbers as labels",
            "md": "Read the same file again, this time with the **batch** column as the index. Then print the assay of batch **B103**, and the table's shape. The output must be exactly:",
            "expectedOutput": "101.5\n(3, 2)",
            "starterCode": HEAD + "# The QC lab's file (created here so there is a file to read)\n" + WRITE_QC + "\n# Read qc.csv with batch as the index\n\n# Print the assay of B103, then the shape\n",
            "hints": [
                "pd.read_csv(\"qc.csv\", index_col=\"batch\")",
                "qc[\"assay\"] is a Series labelled by batch, so qc[\"assay\"][\"B103\"] is one value.",
            ],
            "solution": HEAD + "# The QC lab's file (created here so there is a file to read)\n" + WRITE_QC + "\n# Read qc.csv with batch as the index\nqc = pd.read_csv(\"qc.csv\", index_col=\"batch\")\n# Print the assay of B103, then the shape\nprint(qc[\"assay\"][\"B103\"])\nprint(qc.shape)",
            "check": {"type": "exactOutput", "mustContain": ["index_col", ".shape"]},
        },
        {
            "id": "t3",
            "title": "Fix the instrument file",
            "md": "A dissolution tester saved its readings **separated by tabs**. This program reads the file as if it used commas, so it gets one column and then fails. Fix the reading line so that the output is exactly:",
            "expectedOutput": "(3, 2)\n91",
            "starterCode": HEAD + "# The dissolution tester's file (created here so there is a file to read)\n" + WRITE_TAB + "\nprofile = pd.read_csv(\"dissolution.txt\")\nprint(profile.shape)\nprint(profile[\"percent\"].max())\n",
            "hints": [
                "The values are separated by tabs, not commas. Which setting tells pandas the separator?",
                "pd.read_csv(\"dissolution.txt\", sep=\"\\t\")",
            ],
            "solution": HEAD + "# The dissolution tester's file (created here so there is a file to read)\n" + WRITE_TAB + "\nprofile = pd.read_csv(\"dissolution.txt\", sep=\"\\t\")\nprint(profile.shape)\nprint(profile[\"percent\"].max())",
            "solutionNote": "Without `sep`, pandas looked for commas, found none, and kept each whole line as one value: one column, and no column called `percent`. With `sep=\"\\t\"` the tab splits each line into its two values.",
            "check": {"type": "exactOutput", "mustContain": ["sep="]},
        },
        {
            "id": "t4",
            "title": "April's purchases",
            "md": "The purchase department's workbook `purchase.xlsx` has a **March** sheet and an **April** sheet. Read the **April** sheet into `april`, print it, then print the total strips ordered. The output must be exactly:",
            "expectedOutput": "      medicine  strips\n0  Paracetamol     150\n1          ORS     120\n2   Cetirizine      60\nTotal strips: 330",
            "starterCode": HEAD + "# The purchase department's workbook (created here so there is a file to read)\n" + MAKE_BOOK + "\n# Read the April sheet into april and print it\n\n\n# Print the total strips\n",
            "hints": [
                "pd.read_excel(\"purchase.xlsx\", sheet_name=\"April\")",
                "print(\"Total strips:\", april[\"strips\"].sum())",
            ],
            "solution": HEAD + "# The purchase department's workbook (created here so there is a file to read)\n" + MAKE_BOOK + "\n# Read the April sheet into april and print it\napril = pd.read_excel(\"purchase.xlsx\", sheet_name=\"April\")\nprint(april)\n\n# Print the total strips\nprint(\"Total strips:\", april[\"strips\"].sum())",
            "solutionNote": "Without `sheet_name=\"April\"` you would have read the first sheet, March, and printed 280 strips with no error at all. Naming the sheet is the whole task.",
            "check": {"type": "exactOutput", "mustContain": ["read_excel", "sheet_name"]},
        },
    ],
    "quiz": [
        {
            "q": "What does `pd.read_csv(\"stock.csv\")` give you?",
            "options": ["A list of lines", "A DataFrame, with the header as column names", "A dictionary", "The file's text as one string"],
            "answer": 1,
            "why": "read_csv builds a DataFrame: the header row becomes the column names, every other line a row.",
        },
        {
            "q": "A file has a `batch` column. How do you make the batch numbers the row labels?",
            "options": ["usecols=\"batch\"", "index_col=\"batch\"", "sep=\"batch\"", "sheet_name=\"batch\""],
            "answer": 1,
            "why": "index_col names the column that becomes the index. usecols only chooses which columns are read.",
        },
        {
            "q": "You read an instrument file and `shape` says (40, 1), though you can see three columns of numbers in it. What is the most likely cause?",
            "options": ["The file is empty", "The values are separated by something other than commas, so sep is wrong", "pandas cannot read text files", "The index is missing"],
            "answer": 1,
            "why": "One column means pandas found nothing to split on. Find the real separator, often a tab, and pass it as sep.",
        },
        {
            "q": "`pd.read_excel(\"purchase.xlsx\")` is run on a workbook with sheets March and April. Which sheet is read?",
            "options": ["April, the latest", "March, the first", "Both", "Neither: it raises an error"],
            "answer": 1,
            "why": "Without sheet_name, read_excel reads the first sheet. Name the sheet you want.",
        },
        {
            "q": "A DataFrame with the index 0, 1, 2 is saved with `df.to_csv(\"orders.csv\")` and read back. What appears?",
            "options": ["Exactly the same table", "An extra column called Unnamed: 0", "A FileNotFoundError", "An empty table"],
            "answer": 1,
            "why": "to_csv wrote the made-up index as a column without a name. Use index=False for such tables.",
            "code": True,
        },
        {
            "q": "Why do numbers from read_csv not need float() like they did with csv.DictReader?",
            "options": ["They are still text, you just cannot see it", "pandas works out each column's type while reading, and turns number columns into numbers", "CSV files store numbers in binary", "print() converts them"],
            "answer": 1,
            "why": "csv.DictReader hands back every value as text. read_csv looks at each column and stores numbers as numbers.",
        },
    ],
    "exam": {
        "note": "Important questions for practice. Actual university questions may differ.",
        "short": [
            {
                "q": "Write the pandas statement to read a CSV file `qc.csv` with the `batch` column as the index.",
                "marks": 2,
                "md": "```python\nimport pandas as pd\nqc = pd.read_csv(\"qc.csv\", index_col=\"batch\")\n```\n\n`index_col` makes the batch numbers the row labels, so a batch can be looked up by name.",
            },
            {
                "q": "What is the use of the `sep` parameter in `pd.read_csv()`? Give an example.",
                "marks": 2,
                "md": "`sep` tells pandas which character separates the values on each line. The default is a comma. For a tab-separated instrument file:\n\n```python\ndf = pd.read_csv(\"dissolution.txt\", sep=\"\\t\")\n```",
            },
            {
                "q": "How do you read a particular sheet of an Excel workbook in pandas?",
                "marks": 2,
                "md": "With `pd.read_excel` and `sheet_name`:\n\n```python\napril = pd.read_excel(\"purchase.xlsx\", sheet_name=\"April\")\n```\n\nWithout `sheet_name` the first sheet is read; `sheet_name=None` reads all sheets into a dictionary.",
            },
        ],
        "long": [
            {
                "q": "Explain how data is read from CSV and Excel files using pandas. Describe any four parameters of `pd.read_csv()`.",
                "marks": 5,
                "md": "**CSV**: `pd.read_csv(\"file.csv\")` reads a comma-separated file into a DataFrame. The header row becomes the column names, every line becomes a row, and numeric columns are converted to numbers automatically.\n\n**Excel**: `pd.read_excel(\"file.xlsx\", sheet_name=\"April\")` reads one sheet of a workbook into a DataFrame. It needs the `openpyxl` library for `.xlsx` files.\n\n**Parameters of read_csv:**\n1. **sep** — the separator between values; `\",\"` by default, `\"\\t\"` for tab-separated files.\n2. **index_col** — the column to use as the row labels (index).\n3. **usecols** — a list of the only columns to read.\n4. **header** — the line number holding the column names; `header=None` when the file has no header row.\n\n**Writing**: `df.to_csv(\"result.csv\", index=False)` writes a DataFrame back to a CSV file.\n\n```python\nimport pandas as pd\nstock = pd.read_csv(\"stock.csv\", index_col=\"medicine\", usecols=[\"medicine\", \"stock\"])\nprint(stock.shape)\n```",
            },
            {
                "q": "Write a Python program to read a pharmacy stock file `stock.csv` (columns medicine, stock, price), add a column for the value of each medicine's stock, and save the result to a new CSV file.",
                "marks": 5,
                "md": "```python\nimport pandas as pd\n\nregister = pd.read_csv(\"stock.csv\", index_col=\"medicine\")\nprint(register)\nprint(\"Rows, columns:\", register.shape)\n\nregister[\"value\"] = register[\"stock\"] * register[\"price\"]\nprint(\"Total stock value:\", register[\"value\"].sum())\n\nregister.to_csv(\"stock_value.csv\")\nprint(\"Saved to stock_value.csv\")\n```\n\n**Steps**: read with `read_csv` (medicine names as the index) → compute the new column for all rows at once → write to a **new** file with `to_csv`, so the original `stock.csv` is never overwritten.",
            },
        ],
    },
    "mindmap": {
        "label": "Lesson 4.2 \u00b7 Reading CSV and Excel",
        "children": [
            {"label": "read_csv", "children": [{"label": "pd.read_csv(\"file.csv\")"}, {"label": "Header \u2192 column names"}, {"label": "Numbers arrive as numbers"}]},
            {"label": "Choosing", "children": [{"label": "index_col = labels"}, {"label": "usecols = only these"}, {"label": "Check shape first"}]},
            {"label": "Separator", "children": [{"label": "sep=\",\" by default"}, {"label": "sep=\"\\t\" for tabs"}, {"label": "1 column = wrong sep"}]},
            {"label": "Excel", "children": [{"label": "pd.read_excel()"}, {"label": "sheet_name=\"April\""}, {"label": "Needs openpyxl"}]},
            {"label": "Writing", "children": [{"label": "df.to_csv(\"new.csv\")"}, {"label": "index=False for 0 1 2"}, {"label": "Never overwrite the source"}]},
        ],
    },
    "summary": [
        "`pd.read_csv(\"file.csv\")` reads a CSV file into a DataFrame in one line: header to column names, lines to rows, number columns to numbers.",
        "**index_col** makes a column the row labels; **usecols** reads only the columns you list.",
        "**sep** sets the separator. Instrument files are often tab-separated (`sep=\"\\t\"`); one column after reading means the separator is wrong.",
        "`pd.read_excel(\"file.xlsx\", sheet_name=\"April\")` reads one **sheet** of a **workbook**; without `sheet_name` you get the first sheet.",
        "`df.to_csv(\"new.csv\")` writes results out. Use `index=False` when the index is only 0 1 2, and never write over the file you read.",
    ],
    "video": {
        "videoUrl": None,
        "searchTerms": ["pandas read_csv tutorial for beginners", "pandas read_excel sheet_name tutorial"],
    },
    "animations": [
        {
            "id": "readcsv",
            "title": "From a file to a table",
            "afterExplanation": 0,
            "canvas": {"desktop": {"w": 800, "h": 460}, "mobile": {"w": 360, "h": 600}},
            "actors": [
                {"id": "file", "type": "card", "title": "stock.csv", "icon": "\U0001f4c4", "color": "slate", "mono": True,
                 "lines": ["medicine,stock,price,expiry", "Paracetamol,120,10.5,2027-03", "Amoxicillin,45,85.0,2026-08", "Metformin,0,24.0,2027-11"],
                 "desktop": {"x": 40, "y": 24, "w": 340, "h": 150}, "mobile": {"x": 16, "y": 12, "w": 328, "h": 130}},
                {"id": "s1", "type": "pill", "text": "1. Header \u2192 column names", "color": "indigo",
                 "desktop": {"x": 420, "y": 30, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 152, "w": 328, "h": 30}},
                {"id": "s2", "type": "pill", "text": "2. Split each line at the commas", "color": "amber",
                 "desktop": {"x": 420, "y": 74, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 190, "w": 328, "h": 30}},
                {"id": "s3", "type": "pill", "text": "3. Number columns become numbers", "color": "emerald",
                 "desktop": {"x": 420, "y": 118, "w": 340, "h": 30}, "mobile": {"x": 16, "y": 228, "w": 328, "h": 30}},
                {"id": "frame", "type": "card", "title": "register \u00b7 a DataFrame", "icon": "\U0001f4ca", "color": "indigo", "mono": True,
                 "lines": ["             stock  price   expiry", "Paracetamol    120   10.5  2027-03", "Amoxicillin     45   85.0  2026-08", "Metformin        0   24.0  2027-11"],
                 "desktop": {"x": 40, "y": 190, "w": 720, "h": 140}, "mobile": {"x": 16, "y": 268, "w": 328, "h": 150}},
                {"id": "out", "type": "terminal", "title": "Output",
                 "desktop": {"x": 40, "y": 344, "w": 720, "h": 100}, "mobile": {"x": 16, "y": 428, "w": 328, "h": 160}},
            ],
            "steps": [
                {"say": "The store's stock arrives as a CSV file: plain text, with commas between the values.", "audio": "anim-readcsv-01.mp3",
                 "actions": [{"do": "show", "target": "file"}, {"do": "show", "target": "out"}, {"do": "scanLines", "target": "file"}]},
                {"say": "read csv takes the first line, the header, and turns it into the column names.", "audio": "anim-readcsv-02.mp3",
                 "actions": [{"do": "show", "target": "s1"}, {"do": "pulse", "target": "s1"}, {"do": "highlightLine", "target": "file", "line": 0}]},
                {"say": "Every other line is split at its commas into the values of one row.", "audio": "anim-readcsv-03.mp3",
                 "actions": [{"do": "show", "target": "s2"}, {"do": "pulse", "target": "s2"}, {"do": "highlightLine", "target": "file", "line": 1}]},
                {"say": "Columns that hold only numbers are stored as numbers, so there is no float to write.", "audio": "anim-readcsv-04.mp3",
                 "actions": [{"do": "show", "target": "s3"}, {"do": "pulse", "target": "s3"}]},
                {"say": "With index col set to medicine, the names become the row labels, and the file is now a DataFrame.", "audio": "anim-readcsv-05.mp3",
                 "actions": [{"do": "show", "target": "frame"}, {"do": "connect", "id": "c1", "from": "file", "to": "frame", "color": "indigo"}, {"do": "pulse", "target": "frame"}]},
                {"say": "One line read the whole file. The stock column can be added straight away: four hundred and seventy five strips.", "audio": "anim-readcsv-06.mp3",
                 "actions": [{"do": "appendOutput", "target": "out", "text": "Rows, columns: (4, 3)"}, {"do": "appendOutput", "target": "out", "text": "Total strips: 475"}]},
            ],
        }
    ],
}

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(__file__), "..", "..")
    out_path = os.path.join(root, "content", "bp101t", "4-2", "en.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(L, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", out_path)
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "..", "glossary_bp101t.py")], check=True, stdout=subprocess.DEVNULL)
