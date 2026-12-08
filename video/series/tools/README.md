# Line by Line: script tools

Rebuild the chapter 1.1 scripts (`../1-1/*.md` and `../1-1/episodes.json`) from the one canonical source with:

```
python3.14 -I video/series/tools/build.py
```

Run it from the repository root. If Python 3.14 isn't installed: `uv python install 3.14`, then use `$(uv python find 3.14)` in place of `python3.14`.

- `episodes_src.py` is the **canonical source**. Edit scripts here, never in the generated `.md` or `.json`.
- `runner_copy.py` is a copy of the Campus Champ app runner's output and error formatting (Python 3.14, file `program.py`, traceback limited to the student's lines, with Python's "Did you mean" hint). If the app runner changes, update this copy first.
- `build.py` runs every code block and fails (exit code 1) if any on-screen output differs from what Python prints. It also fails if a practice task differs from `content/bp101t/1-1/en.json`, if a spoken sentence has more than one number, or if a banned word appears.
