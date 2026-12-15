# One Film Per Lesson Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Cut BP101T video work from one film per bite (~400 films) to one concept film per lesson plus a shared library of error clips (~45 films), and make the content validator enforce it.

**Architecture:** No app change. The app already plays every bite without a film: walkthrough bites render the narrated step-through (`ChampNarrator`, with the Variables panel) and practice bites render their task card (the write check with starter code and Run). The new budget lives in `tools/pathway/validate_bp101t_bites.py`, which every lesson already has to pass, plus a registry of shared error films and an updated episode skill.

**Tech Stack:** Python 3 (validator + unittest), JSON content in `content/bp101t/`.

**Spec:** Founder decision in chat, 2026-12-15 ("yes, stop practice and recap videos, write the plan"), on this proposal:

| Bite | Video from now on |
|---|---|
| Concept (c) | One 3–4 minute film per lesson, on one concept bite |
| Walkthrough (w) | No film: the in-app step-through carries it |
| Error (e) | Only shared clips from the error library, one error per clip, reused across lessons |
| Practice (p) | No video: task card + Champ Lab |
| Recap (r: Exam Corner, Summary) | No video: retrieval from memory |

Films already approved stay: lessons 1.1 and 1.2 keep all their films; lesson 1.3 keeps c1–c5, w1, e1.

## Global Constraints

- Repo: `/home/user/campuschamp-media`, branch `main`. Push: `git pull -q --rebase --autostash && git push -q origin HEAD:main`.
- Commit identity: `git -c user.name="Mahantesh" -c user.email="mahantesh-ceo@users.noreply.github.com" commit`; message ends with a blank line, then
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01R4cbSQ3nytdJxRpzbhKUSq`.
- Stage explicit paths only; never `git add -A`; never commit `package-lock.json`, the held `bp101t-4-x`/`5-x` template videos in the repo root, or untracked `media/bp101t/4-x` and `5-x`.
- Lessons 1.1–1.3 stay off the live site until all of Unit 1 is finished.
- No PCI or university-approval claims in any new copy.

## Review Focus

1. Lessons 1-1, 1-2 and 1-3 as they are in the repo must still validate with zero errors (Task 3, Step 3 runs the real validator on them).
2. A lesson whose single film sits on a walkthrough bite instead of a concept bite is rejected, not silently accepted (Task 1 test `test_film_on_walkthrough_rejected`).
3. No `error-films.json` file at all reads as an empty library, not a crash (Task 2 test `test_missing_registry_is_empty`).
4. A registry that is not valid JSON or has no `films` list gives one clear error, not a traceback (Task 2 test `test_bad_registry_reported`).
5. An error bite whose `film` is not an object gets only the existing "film needs an mp4 path" error, with no crash in the library check (Task 2 test `test_error_film_not_object`).

---

### Task 1: Video budget rules in the validator

**Files:**
- Modify: `tools/pathway/validate_bp101t_bites.py` (constants near `FORBIDDEN`; rules after the "episode made for a bite" film loop)
- Modify: `content/bp101t/1-3/en.json` (remove `clip` from bites `r1` and `r2`, so the real lesson passes the new rule in this same commit; write with `json.dumps(d, indent=2, ensure_ascii=False) + "\n"`, change nothing else)
- Test: `tools/pathway/test_validate_bp101t_bites.py`

**Interfaces:**
- Produces: module constants `PR_FILM_LEGACY = {"1-1", "1-2"}` (lessons whose practice/recap films were approved before 2026-12-15) and `BITE_FILM_LEGACY = {"1-1", "1-2", "1-3"}` (lessons made one film per bite); helper `bite_role(b: dict) -> str` returning `"practice"`, `"recap"`, `"walkthrough"`, `"concept"`, `"error"` or `"other"`. Rules: `practice` if `b.get("practice") is True`; `recap` if `media.kind` is `exam` or `summary`; `walkthrough` if `media.kind == "walkthrough"`; else `concept` if the id starts with `c`, `error` if it starts with `e`; else `other`.

- [ ] **Step 1: Write the failing tests**

Let `build()` take the lesson id: `def build(self, en_mut=None, tr_mut=None, lid_name="1-1")`, using `lid_name` for the folder, `en["id"]` and the `videos.json` key. Use a real film that exists in the repo: `FILM = {"mp4": "media/bp101t/1-3/en/series-c1.mp4", "seconds": 120}`.

```python
def add_bite(en, bite):
    en["bites"].insert(0, bite)

def test_recap_film_rejected_outside_legacy(self):
    lid = self.build(lambda en: add_bite(en, {"id": "r2", "title": "Summary", "film": FILM,
                                             "media": {"kind": "summary", "ref": "summary"}}), lid_name="1-3")
    self.has(lesson_errors(lid, langs=()), "practice and recap bites have no video")

def test_recap_clip_rejected_outside_legacy(self):
    lid = self.build(lambda en: add_bite(en, {"id": "r1", "title": "Exam", "clip": {"episode": 1, "from": 0, "to": 0},
                                             "media": {"kind": "exam", "ref": "exam"}}), lid_name="1-4")
    self.has(lesson_errors(lid, langs=()), "practice and recap bites have no video")

def test_recap_film_allowed_in_legacy(self):
    lid = self.build(lambda en: add_bite(en, {"id": "r2", "title": "Summary", "film": FILM,
                                             "media": {"kind": "summary", "ref": "summary"}}), lid_name="1-2")
    self.assertEqual(lesson_errors(lid, langs=()), [])

def test_one_concept_film_allowed(self):
    lid = self.build(lambda en: add_bite(en, {"id": "c1", "title": "C", "md": "m", "film": FILM}), lid_name="1-4")
    self.assertEqual(lesson_errors(lid, langs=()), [])

def test_two_concept_films_rejected(self):
    def mut(en):
        add_bite(en, {"id": "c2", "title": "C", "md": "m", "film": FILM})
        add_bite(en, {"id": "c1", "title": "C", "md": "m", "film": FILM})
    self.has(lesson_errors(self.build(mut, lid_name="1-4"), langs=()), "one concept film per lesson, found 2 (c1, c2)")

def test_film_on_walkthrough_rejected(self):
    lid = self.build(lambda en: add_bite(en, {"id": "w1", "title": "W", "film": FILM,
                                             "media": {"kind": "walkthrough", "ref": "walkthrough"}}), lid_name="1-4")
    self.has(lesson_errors(lid, langs=()), "bite w1: only one concept bite and error bites may carry a film")

def test_per_bite_films_allowed_in_1_3(self):
    def mut(en):
        add_bite(en, {"id": "w1", "title": "W", "film": FILM, "media": {"kind": "walkthrough", "ref": "walkthrough"}})
        add_bite(en, {"id": "c2", "title": "C", "md": "m", "film": FILM})
        add_bite(en, {"id": "c1", "title": "C", "md": "m", "film": FILM})
    self.assertEqual(lesson_errors(self.build(mut, lid_name="1-3"), langs=()), [])
```

(The fixture's translated files are skipped with `langs=()`, so the new bites need no hi/kn twins.)

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python3 -m unittest tools.pathway.test_validate_bp101t_bites`
Expected: the 4 rejection tests FAIL (no such error yet); the three "allowed" tests pass.

- [ ] **Step 3: Implement `bite_role` and the rules**

For a lesson id `lid` (the folder name):
- If `lid not in PR_FILM_LEGACY`: every bite whose role is `practice` or `recap` and that has `film` or `clip` adds
  `f"{lid}: bite {bid}: practice and recap bites have no video (film or clip)"`.
- If `lid not in BITE_FILM_LEGACY`:
  - bites with `film` whose role is not `concept` or `error` each add `f"{lid}: bite {bid}: only one concept bite and error bites may carry a film"`, except practice and recap bites, which the rule above already reports;
  - if more than one `concept` bite has a `film`: add `f"{lid}: one concept film per lesson, found {n} ({', '.join(ids)})"`.

- [ ] **Step 4: Run the tests to verify they pass**

Run: `python3 -m unittest tools.pathway.test_validate_bp101t_bites`
Expected: `OK` (42 existing + 7 new).
Then remove the `r1`/`r2` clips from `content/bp101t/1-3/en.json` and run `python3 tools/pathway/validate_bp101t_bites.py --en-only 1-1 1-2 1-3`. Expected: no output, exit 0.

- [ ] **Step 5: Commit**

```bash
git add tools/pathway/validate_bp101t_bites.py tools/pathway/test_validate_bp101t_bites.py content/bp101t/1-3/en.json
git commit -m "Bite validator: one concept film per lesson, no practice or recap video"
```

### Task 2: Error-film library

**Files:**
- Create: `content/bp101t/error-films.json` with exactly `{"films": []}` and a trailing newline (the first clip is made when a lesson needs it)
- Modify: `tools/pathway/validate_bp101t_bites.py`
- Test: `tools/pathway/test_validate_bp101t_bites.py`

**Interfaces:**
- Consumes: `bite_role`, `BITE_FILM_LEGACY` (Task 1).
- Produces: registry format `{"films": [{"id": str, "errors": [str], "title": str, "film": {mp4, poster?, captions?, seconds, lang}}]}`, read from `error-films.json` beside `videos.json` (the lesson folder's parent). Helper `load_error_films(bp_dir: str) -> tuple[list[dict], list[str]]` returns the entries and any registry errors. A missing file is `([], [])`.

- [ ] **Step 1: Write the failing tests**

`self.build()` writes into a temp dir, so each test writes its own `error-films.json` into `os.path.dirname(lid)` (or deletes it).

```python
LIB = {"mp4": "media/bp101t/errors/en/name-error.mp4", "seconds": 60, "lang": "en"}

def write_reg(self, lid, obj_or_text):
    p = os.path.join(os.path.dirname(lid), "error-films.json")
    with open(p, "w") as f:
        f.write(obj_or_text if isinstance(obj_or_text, str) else json.dumps(obj_or_text))

def test_error_film_from_library_passes_policy(self):
    lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": LIB}), lid_name="1-4")
    self.write_reg(lid, {"films": [{"id": "name-error", "errors": ["NameError"], "title": "NameError", "film": LIB}]})
    errs = lesson_errors(lid, langs=())
    self.assertFalse(any("error film must come from" in e for e in errs), errs)

def test_error_film_not_in_library_rejected(self):
    lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": FILM}), lid_name="1-4")
    self.write_reg(lid, {"films": []})
    self.has(lesson_errors(lid, langs=()), "bite e1: an error film must come from error-films.json")

def test_library_entry_outside_errors_folder_rejected(self):
    lid = self.build(lid_name="1-4")
    self.write_reg(lid, {"films": [{"id": "x", "errors": ["NameError"], "title": "x", "film": FILM}]})
    self.has(lesson_errors(lid, langs=()), "error-films.json: x: mp4 must be under media/bp101t/errors/")

def test_missing_registry_is_empty(self):
    lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": FILM}), lid_name="1-4")
    self.has(lesson_errors(lid, langs=()), "an error film must come from error-films.json")

def test_bad_registry_reported(self):
    lid = self.build(lid_name="1-4")
    self.write_reg(lid, "{not json")
    self.has(lesson_errors(lid, langs=()), "error-films.json: cannot read")
    self.write_reg(lid, {"nope": 1})
    self.has(lesson_errors(lid, langs=()), "error-films.json: needs a films list")

def test_error_film_not_object(self):
    lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": "x.mp4"}), lid_name="1-4")
    errs = lesson_errors(lid, langs=())
    self.has(errs, "film needs an mp4 path")
    self.assertFalse(any("error film must come from" in e for e in errs), errs)

def test_legacy_error_film_not_checked(self):
    lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": FILM}), lid_name="1-3")
    self.assertEqual(lesson_errors(lid, langs=()), [])
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python3 -m unittest tools.pathway.test_validate_bp101t_bites`
Expected: the rejection and registry tests FAIL.

- [ ] **Step 3: Implement `load_error_films` and the library check**

Registry errors are prefixed `error-films.json: ` and reported by every lesson outside `BITE_FILM_LEGACY`:
- `cannot read: {ex}` for unreadable JSON;
- `needs a films list` when the value is not an object with a list under `films`;
- for each entry, `{id}: mp4 must be under media/bp101t/errors/` when `film.mp4` doesn't start with that prefix.

For a lesson outside `BITE_FILM_LEGACY`, an `error` bite whose `film` is a dict that differs from every entry's `film` adds `f"{lid}: bite {bid}: an error film must come from error-films.json"`. A non-dict `film` is left to the existing check.

- [ ] **Step 4: Run the tests to verify they pass**

Run: `python3 -m unittest tools.pathway.test_validate_bp101t_bites`
Expected: `OK`.

- [ ] **Step 5: Commit**

```bash
git add content/bp101t/error-films.json tools/pathway/validate_bp101t_bites.py tools/pathway/test_validate_bp101t_bites.py
git commit -m "Error-film library: shared clips that error bites reuse across lessons"
```

### Task 3: Close lesson 1.3's video work and update the episode skill

**Files:**
- Modify: `video/series/tools/episodes_src_1_3.py` (`ORDER` ends at `'e1'`)
- Modify: `.claude/skills/line-by-line-episode/SKILL.md` (new section "Video budget", below)
- Modify: `/home/user/test-pathway/.superpowers/sdd/2026-12-07-l1-levels-and-bites/progress.md` (one ledger line; this file is not committed)

- [ ] **Step 1: Trim ORDER**

`ORDER = ['c1', 'c2', 'c3', 'c4', 'c5', 'w1', 'e1']`.

- [ ] **Step 2: Add the "Video budget" section to the skill**

Under the skill's opening paragraph, add these rules, worded for the person running the skill:
- Each lesson gets **one** concept film, 3–4 minutes, on the concept bite that carries the lesson's central idea. Pick that bite when the lesson's bites are written.
- Walkthrough, practice and recap bites get no film. The step-through, the task card and the quiz from memory do that job.
- Error bites use clips from `content/bp101t/error-films.json`. Each clip covers one error, never names a lesson number, and has no "next" hook, so any lesson can reuse it. Make a new clip only when no existing clip covers that error.
- The validator enforces all of this. Lessons 1.1–1.3 keep the films already approved.

- [ ] **Step 3: Verify**

Run, from the repo root:
```
python3.14 -I video/series/tools/build.py 1-3
python3 tools/pathway/validate_bp101t_bites.py --en-only 1-1 1-2 1-3
python3 -m unittest tools.pathway.test_validate_bp101t_bites tools.pathway.test_bp101t_bites
```
Expected: "all checks passed"; the validator prints nothing and exits 0; both test modules `OK`.

- [ ] **Step 4: Commit and push**

```bash
git add video/series/tools/episodes_src_1_3.py .claude/skills/line-by-line-episode/SKILL.md docs/superpowers/plans/2026-12-15-one-film-per-lesson.md
git commit -m "Lesson 1.3: video work complete under the one-film-per-lesson budget"
git pull -q --rebase --autostash && git push -q origin HEAD:main
```

- [ ] **Step 5: Ledger**

Append to the L1 ledger:
`- 2026-12-15 Video budget: one concept film per lesson; no film on w/p/r bites; error bites use content/bp101t/error-films.json. Lesson 1.3 video work closed at e1: media <sha>`

---

## Out of scope (decided later, when needed)

- **The first library clip.** `build.py` only accepts lesson ids like `1-4`. Making a clip outside any lesson needs a small change there, done with the first clip.
- **Old lesson-video clips on concept and walkthrough bites in lessons 1.4 onward.** That decision belongs to the L1 levels-and-bites work.
