"""Spread the right answers of a lesson's four-option questions over A, B, C and D.

The app shows options in the order they are written, so a lesson whose answers are all B can be passed by tapping B.
Only the order changes. Run after the checks are written: python3 -I tools/pathway/balance_answers.py 4-6
"""
import json, os, random, re, sys

BP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "content", "bp101t")
LAST = re.compile(r"(both|neither|all of|none of)\b", re.I)  # options that only make sense at the end


def _questions(bites):
    checks = [b.get("check") for b in bites]
    return [c for c in checks if isinstance(c, dict) and c.get("type") == "mcq" and len(c.get("options") or []) == 4]


def _positions(fixed, seed):
    """One position per question: each used about equally, never the same twice running, fixed ones kept."""
    rng, n = random.Random(seed), len(fixed)
    most = -(-n // 4)
    for _ in range(100000):
        pos = [rng.randrange(4) if f is None else f for f in fixed]
        if max(pos.count(i) for i in range(4)) <= most and all(a != b for a, b in zip(pos, pos[1:])):
            return pos
    raise ValueError(f"{seed}: cannot spread the answers")


def balance(bites, seed):
    qs = _questions(bites)
    if not qs:
        return
    fixed = [c["answer"] if any(LAST.match(str(o)) for o in c["options"]) else None for c in qs]
    for c, to in zip(qs, _positions(fixed, seed)):
        options = list(c["options"])
        options.insert(to, options.pop(c["answer"]))
        c["options"], c["answer"] = options, to


def main(ids):
    for lid in ids:
        path = os.path.join(BP_DIR, lid, "en.json")
        with open(path, encoding="utf-8") as f:
            lesson = json.load(f)
        balance(lesson["bites"], lid)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(lesson, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(lid, "".join("ABCD"[c["answer"]] for c in _questions(lesson["bites"])))


if __name__ == "__main__":
    main(sys.argv[1:])
