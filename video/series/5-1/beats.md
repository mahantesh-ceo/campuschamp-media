# Chapter 5.1: Line plots (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c1 Your first line plot: plt.plot(x, y)**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c1:** it is the first chart of the course. How a pair of lists becomes points, and points become a line, carries the whole unit.

| Part | Picture | Code |
|---|---|---|
| A fever | a child in bed, five readings | |
| The tool, two lists | matplotlib; hours and temperature in pairs | `import matplotlib.pyplot as plt` |
| plot | axes, a point from every pair, the line in the order of the lists | `plt.plot(hours, temp)`, `plt.show()` |
| Read it | the fever comes back at hour 12 | |
| The real points | circles on the measurements | `marker="o"` |
| Read the axis | the same data, zoomed in and from zero | |
| The order | the lists swapped: no error, no sense | `plt.plot(temp, hours)` |

Axis limits are those of real Matplotlib. The film does not use the stability data of the checks and practice tasks.
