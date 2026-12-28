# Chapter 5.2: Histograms, scatter plots and box plots (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c1 How values are spread: plt.hist()**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c1:** the step from single values to a shape is the idea that students miss: the height of a bar is a count, not a value.

| Part | Picture | Code |
|---|---|---|
| The marks | twelve answer sheets; the same mean can hide two different classes | |
| Bins | marks fall into four equal boxes and pile up | |
| On the edge | 30 goes to the right | |
| The bars | the piles become bars: 1, 4, 6, 1 | |
| The code | the real chart | `plt.hist(marks, bins=edges, edgecolor="black")` |
| Read it | marks along the bottom, a count up the side, the shape | |
| How many bins? | 2, 4 and 20 bins, counts from real Matplotlib | |

The film does not use the tablet weights of the checks and practice tasks.
