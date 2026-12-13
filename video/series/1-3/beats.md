# Chapter 1.3: Variables and data types (episode map, draft 1)

Twelve episodes, one per bite (Exam Corner r1 has no video), in the same order as 1.1 and 1.2:
**c1 c2 c3 c4 c5 w1 e1 p1 p2 p3 p4 r2**. Narrator only, same small planet, same art kit, amber bar
and output panel. New picture element for this lesson: **labelled boxes** (a variable = a box with a
name on its label and a value inside), the same idea as the lesson's own animation. Each episode opens
by linking to an earlier one by name. Target 1:30–2:30 each.

| # | Bite | Episode | Picture | Links back to | Check after it |
|---|------|---------|---------|---------------|----------------|
| 1 | c1 | What is a variable? | The 1.1 label code with 250 typed twice; Campus Pharmacy shelf of labelled boxes; `dose_mg = 500` makes a box, 500 drops in; `=` read as "store" (assignment); print uses the name; `dose_mg = 650` swaps the value; the label rewritten with `strength_mg`. | 1.1 Ep 8 (the label) | MCQ: what does `dose_mg = 500` do (quiz 3) |
| 2 | c2 | Naming your variables | A label maker prints names; five rules as cards: letters, numbers, `_`; no number first; no spaces; case-sensitive (`weight` and `Weight` are two boxes); no keywords. Good habit: `patient_weight_kg`, not `x`. | Ep 1 | MCQ: which name is valid (quiz 2) |
| 3 | c3 | The four basic data types | Four boxes of different shapes: int `tablets = 30`, float `weight_kg = 52.5`, str `drug = "Amoxicillin"`, bool `in_stock = True` (capital T, no quotes). | Ep 1 | MCQ: data type of 52.5 (quiz 1) |
| 4 | c4 | Checking the type with type() | Ask Python: four `print(type(...))` lines and their `<class ...>` answers; `"500"` in quotes is a str. | Ep 3 | MCQ: what `print(type("500"))` shows (quiz 4) |
| 5 | c5 | Why data types matter | `500 * 3` gives 1500; `"500" * 3` gives 500500500. Why a dose stored as text is dangerous. | Ep 4 | NEW MCQ: `dose = "500"`, what does `print(dose * 3)` show? |
| 6 | w1 | Watch the patient record run | `patient_record.py`, amber bar line by line, a Variables shelf fills box by box, output panel. | Eps 1, 3 | Parsons (as generated) |
| 7 | e1 | When Python gets stuck | NameError: `dose` vs `dose_mg` (the name error from 1.1 Ep 6). TypeError: `"Dose: " + 500`, fix with a comma (another fix in Lesson 1.4). Quick cards: space in a name, `2nd_dose`, `dose-mg`, `true`. | 1.1 Ep 6, Ep 2 | NEW MCQ: which line prints `Dose: 500` without an error? |
| 8 | p1 | Task: print a label from variables | Set the task (`Paracetamol 500 mg` from `drug` and `strength_mg`); no solution. | Ep 1 | write (as generated) |
| 9 | p2 | Task: calculate a child's dose | Rohan, 18 kg, 15 mg per kg; three named variables; "for learning only" note; no solution. | Ep 6 | write (as generated) |
| 10 | p3 | Task: what type is it? | Print the type of 52.5; target `<class 'float'>`; no solution. | Ep 4 | write (as generated) |
| 11 | p4 | Task: find the bug | `in_stock = true` and its NameError; find the fix; no solution. | Ep 7 | fixbug (as generated) |
| 12 | r2 | Summary | Opens with the p4 fix (capital T), recaps Episodes 1–11; "Next lesson: type casting and operators." | all | MCQ: data type of `in_stock = True` (quiz 5) |

## Bites (content/bp101t/1-3/en.json)
Generated with `tools/pathway/bp101t_bites.py 1-3`, then the checks re-matched to the column above
(the generator assigns quiz items in order). Two new checks: c5 and e1. Four practice bites, as the
lesson has four tasks.
