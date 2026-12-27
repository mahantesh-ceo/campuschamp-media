# Chapter 3.4: NumPy basics (film map)

One concept film for the lesson (video budget, 2026-12-15), on bite **c5 Filtering with a condition**.
Walkthrough, practice, Exam Corner and Summary have no film.

**Why c5:** the filter `t[t > 8]` is the hardest line of the lesson and the base of Unit IV. The film also shows the
array (c1) and maths on the whole array (c2) on the way.

| Part | Picture | Real output |
|---|---|---|
| The fridge | five readings, a limit of 8 degrees; a loop looks box after box | |
| An array | separate boxes slide together into one block | |
| One question | `> 8 ?` lies over the whole row; a guess; an answer under each value | `[False  True False  True False]` |
| The mask | the answers become a card with windows; it slides over the array | `[ 9 11]` |
| How many? | True is 1, False is 0, add them up | `2` |
| A common mistake | the same question to the list | `TypeError` |

Output is from Python 3.14 with NumPy 2.5. The film never uses the pulse, sugar or temperature data of the checks and
practice tasks, and does not show `&` (practice task 4 is a bug about it).
