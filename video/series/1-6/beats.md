# Chapter 1.6: String operations (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c3 Slicing: a piece of a string**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c3:** a slice needs indexes (c2), so the film teaches counting from 0 on the way. "The start is taken, the end is not"
is the rule students lose marks on. Joining, methods and `split()` (c1, c4, c5) are learned by running code.

| Part | Picture | Real output |
|---|---|---|
| The problem | a medicine box; its code hides the medicine, the batch and the expiry year | |
| Index | twelve numbered tiles; we count from 1, Python counts from 0 | `P`, then `B` |
| Slice | scissors cut just before the end index | `PCM` |
| The batch | guess the end; end minus start is the length | `B12` |
| The year | negative indexes, an empty end, then an empty start | `2027` |
| Not changed | the code stays whole; a slice is a copy | |
| The next box | the same program with a new code | `IBU`, `C45`, `2028` |

The film never uses `BP101T` or `2:5` (the bite's check), or the batch code and slice of practice p3.
