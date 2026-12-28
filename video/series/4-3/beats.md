# Chapter 4.3: Data inspection techniques (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c4 Numbers at a glance: describe()**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c4:** the numbers of `describe()` are easy to print and hard to read. The film gives each of them a picture. (Bite c3,
`info()`, already has its own picture.)

| Part | Picture | Real output |
|---|---|---|
| A busy morning | six patients and their waiting times, one card empty | |
| describe | `df.describe().round(1)` | the whole summary |
| count | five values, six patients | `5.0` |
| mean | a line at 24, far from everybody | `24.0` |
| min and max | 5 and 90 | `5.0`, `90.0` |
| the middle | the bars in order; the median stays when the long wait grows | `10.0` |
| The answer | most: about 10 minutes; somebody: 90 | |

The film does not use the QC data of the checks and practice tasks.
