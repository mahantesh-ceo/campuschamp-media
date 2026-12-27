# Chapter 4.4: Data cleaning (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c5 Missing values: drop them or fill them**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c5:** the other bites are single commands. A gap in the data needs a decision, and the wrong decision looks fine on the screen.

| Part | Picture | Real output |
|---|---|---|
| Two gaps | a health check: no pulse for Ravi, no sleep for Meera; NaN | |
| pandas skips | the mean steps over the gap | `74.0` |
| Is it zero? | a zero is written in; the average falls | `59.2` |
| Drop | `dropna()` throws away Meera's good pulse; `subset` keeps it | `3`, then `4` |
| Fill | the median of the sleep column | `[7.0, 6.0, 6.5, 8.0, 5.0]` |
| Be honest | a filled value in a record is invented; fill only a copy, and say so | |

The film does not use the QC data of the checks and practice tasks.
