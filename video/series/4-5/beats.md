# Chapter 4.5: Filtering and selecting data (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c3 Two conditions: & and |**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c3:** a single mask already has its film in lesson 3.4, and this film builds on it. Joining two masks is new, and most
filter mistakes happen here (the word `or`, missing round brackets).

| Part | Picture | Real output |
|---|---|---|
| The shelf | Raj's shelf: low stock, expires soon | |
| Two questions | two columns of True and False: `low`, `soon` | |
| Or | the masks join row by row with the bar | three rows |
| And | the same masks with the ampersand | only the cream |
| Why not the word? | `low or soon` | `ValueError: The truth value of a Series is ambiguous ...` |
| Round brackets | both questions in a single line | |
| Remember | a wide door and a narrow door | |

The film does not use the QC data of the checks and practice tasks.
