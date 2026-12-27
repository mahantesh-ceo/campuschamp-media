# Chapter 3.5: CSV files (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c3 Reading rows as dictionaries**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c3:** it joins the file (c1), the text values (c2) and the dictionary of 3.2 in a single picture: the header names
become the labels of the drawers, and every line fills them.

| Part | Picture | Real output |
|---|---|---|
| The file | sales.csv from the second shop; commas; the header | |
| Open it, Read it | `with open`, `csv.DictReader`; header names fly to the labels | |
| Run it | | three dictionaries, numbers in quote marks |
| The total | a guess; `TypeError`; `int()` takes the quote marks off | |
| Run it again | the total grows | `125` |
| Why by name? | a new column in front, qty is still found | |

The code runs against a real sales.csv: the episode has `files={...}`, and `tools/build.py` writes them in an empty
folder before it runs the program. The film does not use the drug data of the checks and practice tasks, and says nothing
about the append mode (practice task 4).
