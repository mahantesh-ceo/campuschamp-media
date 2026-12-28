# Chapter 5.3: Charts people can trust (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c3 Honest axes: ylim, xticks and grid**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c3:** titles and legends are easy to add; reading an axis critically is the skill students keep for life.

| Part | Picture | Code |
|---|---|---|
| The salesman | a soap chart shoots up like a rocket; the axis begins near 200 | |
| Why it is steep | the smallest value at the bottom, the largest at the top | `plt.plot(weeks, qty)` |
| Set the range | the same line, almost flat | `plt.ylim(0, 250)` |
| Say it as a number | 6 pieces, 3 percent | real output |
| Is zooming wrong? | a fever: from zero it looks harmless | |
| Easy to read | marks at every week, light lines | `plt.xticks(weeks)`, `plt.grid(True, alpha=0.3)` |

Axis limits are those of real Matplotlib. The film does not use the data of the checks and practice tasks.
