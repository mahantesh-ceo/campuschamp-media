# Chapter 3.7: Mini project, pharmaceutical dataset (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c2 Step 2: check each batch**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c2:** the other steps repeat ideas that already have a film (files 3.5, NumPy 3.4, counting 3.3). The new idea of the
project is where the rule lives: in a single function that returns a list of problems.

| Part | Picture | Real output |
|---|---|---|
| The job | hand gel G1 to G3; load, check, count, report | |
| The rule | at least 97 ml; pH not above 7 | |
| The function | a checker with two lamps, and the list `bad` | |
| The loop | `if bad`: an empty list is like False | |
| Run it | G1 passes, G2 has a problem, a guess for G3 | `G1 PASS`, `G2 ['ml']`, `G3 ['ml', 'ph']` |
| A new rule | 97 becomes 98, in one place | |

The film does not use the assay and dissolution values of the lesson, its checks or its practice tasks.
