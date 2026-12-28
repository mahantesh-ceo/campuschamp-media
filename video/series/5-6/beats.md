# Chapter 5.6: Dissolution testing (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c3 Does the batch pass?**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c3:** students compare the mean with Q and stop there; the rule is about every single tablet.

| Part | Picture | Code |
|---|---|---|
| The test | six glasses, 37 °C, a paddle, 45 minutes | |
| The number Q | the rule book and a bar | |
| Stage S1 | mean 86, but V4 = 78 is below Q + 5 = 80 | loop and count: real output `1`, `S1: test 6 more` |
| The chart | six bars and two lines | `plt.bar`, `plt.axhline` |
| Stage S2 | six more tablets; mean at least Q, none more than 15 below Q | |

Bar axes are those of real Matplotlib. The film does not use the data of the checks and practice tasks.
