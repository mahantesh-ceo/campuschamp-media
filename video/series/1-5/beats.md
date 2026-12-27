# Chapter 1.5: Input and output (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c2 input() always gives text**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c2:** text from `input()` is the mistake behind both errors in e1, practice p2 and p4, and the walkthrough.
The film opens with asking a question (bite c1), so it carries the prompt and the waiting into the mistake.
`sep`, `end`, f-strings and decimal places (c3 to c5) are learned by running code, not by film.

| Part | Picture | Real output |
|---|---|---|
| The problem | a prescription for a child, 10 mg for each kg | |
| Asking | the prompt, Python waits, 12 goes into the box | `Weight (kg): 12` |
| The strange dose | guess, then the copies light up | `Dose: 12121212121212121212 mg` |
| No error | the output is read again: does this dose make sense? | |
| Why | the box holds `"12"` in quotes; `*` repeats text | |
| Why text | a name, a phone number and a weight come from the same keys | |
| The fix | `float(input(...))`, read from the inside | `Dose: 120.0 mg` |
| Float or int | a scale and a row of tablets | |
| The next child | the same program with 8.5 | `Dose: 85.0 mg` |
| A good question | the unit goes in the prompt | |

The film never types 20 (the bite's check and practice p4) and never uses `* 15` or `* 2`.
