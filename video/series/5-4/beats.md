# Chapter 5.4: Concentration-time curves (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c4 AUC: the area under the curve**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c4:** the trapezoidal rule is a picture before it is a formula: a corner cut off on the right fills the gap on the left.

| Part | Picture | Code |
|---|---|---|
| Two tablets | the same peak, very different areas | |
| The area | how strong and how long | |
| Strips | samples at 0, 1, 2 and 5 h; strips of 3, 7 and 18 | |
| In Python | the loop over the strips | real output 28.0 |
| A single line | `np.trapezoid(conc, times)`; the old name `np.trapz` is gone | real output 28.0 |
| Why it matters | the original and a cheaper copy: area and peak | |

The film does not use the data of the checks and practice tasks.
