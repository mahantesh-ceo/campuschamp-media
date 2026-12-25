"""Spread the right answers of a lesson's four-option questions over A, B, C and D.

The app shows options in the order they are written, so a lesson whose answers are all B can be passed by tapping B.
Only the order changes. Run after the checks are written: python3 -I tools/pathway/balance_answers.py 4-6
Add --quiz for the lesson's own quiz. Its questions with translated options keep their order, so hi.json and kn.json
never change and a cached copy of one file still matches a new copy of the other.
"""
import json, os, random, re, sys

BP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content", "bp101t")
# Options that only make sense at the end, or that are letters themselves and would sit beside another letter
KEEP = re.compile(r"(both|neither|all of|none of)\b|[A-D]$", re.I)


def _questions(checks):
    return [c for c in checks if isinstance(c, dict) and c.get("type") == "mcq" and len(c.get("options") or []) == 4]


def _positions(fixed, seed):
    """One position per question: each used about equally, never the same twice running unless both are fixed."""
    rng, n = random.Random(seed), len(fixed)
    most = max(-(-n // 4), *(fixed.count(i) for i in range(4)))  # fixed ones may already pass an even share
    for _ in range(100000):
        pos = [rng.randrange(4) if f is None else f for f in fixed]
        if max(pos.count(i) for i in range(4)) <= most and all(
                a != b or (f is not None and g is not None)
                for a, b, f, g in zip(pos, pos[1:], fixed, fixed[1:])):
            return pos
    raise ValueError(f"{seed}: cannot spread the answers")


def _spread(qs, seed, keep=()):
    if not qs:
        return
    fixed = [c["answer"] if any(c is k for k in keep) or any(KEEP.match(str(o)) for o in c["options"]) else None
             for c in qs]
    for c, to in zip(qs, _positions(fixed, seed)):
        options = list(c["options"])
        options.insert(to, options.pop(c["answer"]))
        c["options"], c["answer"] = options, to


def balance(bites, seed):
    _spread(_questions([b.get("check") for b in bites]), seed)


def balance_quiz(quiz, translations, seed):
    keep = [q for i, q in enumerate(quiz) if any(i < len(t) and t[i].get("options") for t in translations)]
    _spread([q for q in quiz if len(q["options"]) == 4], f"quiz {seed}", keep)


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main(args):
    quiz = "--quiz" in args
    for lid in (a for a in args if a != "--quiz"):
        folder = os.path.join(BP_DIR, lid)
        path = os.path.join(folder, "en.json")
        lesson = _load(path)
        if quiz:
            balance_quiz(lesson["quiz"], [_load(os.path.join(folder, f"{g}.json")).get("quiz") or []
                                          for g in ("hi", "kn")], lid)
            qs = lesson["quiz"]
        else:
            balance(lesson["bites"], lid)
            qs = _questions([b.get("check") for b in lesson["bites"]])
        with open(path, "w", encoding="utf-8") as f:
            json.dump(lesson, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(lid, "".join("ABCD"[c["answer"]] for c in qs))


if __name__ == "__main__":
    main(sys.argv[1:])
