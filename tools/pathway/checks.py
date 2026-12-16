"""Shared validation for micro-learning checks and banned wording."""
import re

BANNED = [
    r"(?i)certified\s+pharmacist|pharmacist\s+certific",
    r"PCI-approved",
    r"(?i)guaranteed job",
    r"(?i)coming soon",
]


def banned_errors(text):
    return [f"banned text /{p}/ found in: {text[:60]!r}" for p in BANNED if re.search(p, text or "")]


def _s(v):
    return isinstance(v, str) and v.strip() != ""


def check_errors(c):
    if not isinstance(c, dict):
        return ["check is not an object"]
    t = c.get("type")
    e = []
    if t == "mcq":
        opts = c.get("options")
        if not isinstance(opts, list) or len(opts) < 2:
            e.append("mcq needs at least 2 options")
        else:
            a = c.get("answer")
            if not isinstance(a, int) or isinstance(a, bool) or not 0 <= a < len(opts):
                e.append("mcq answer out of range")
        if not _s(c.get("why")):
            e.append("mcq needs a non-empty why")
        if "run" in c and not _s(c.get("run")):
            e.append("mcq run must be non-empty code")
        if "snippet" in c and not _s(c.get("snippet")):
            e.append("mcq snippet must be non-empty code")
    elif t == "parsons":
        if c.get("mode") not in ("code", "steps"):
            e.append("parsons mode must be 'code' or 'steps'")
        lines = c.get("lines")
        if not isinstance(lines, list) or len(lines) < 3:
            e.append("parsons needs at least 3 lines")
        else:
            pairs = [(l.get("text"), l.get("indent")) for l in lines if isinstance(l, dict)]
            if len(pairs) != len(lines):
                e.append("parsons lines must be objects")
            elif len(set(pairs)) != len(pairs):
                e.append("parsons duplicate line (text, indent)")
            texts = {p[0] for p in pairs}
            for d in c.get("distractors") or []:
                if d in texts:
                    e.append(f"parsons distractor equals a line: {d!r}")
    elif t == "fill":
        tpl, blanks = c.get("template"), c.get("blanks")
        if not isinstance(tpl, str) or not isinstance(blanks, list):
            e.append("fill needs template and blanks")
        else:
            if tpl.count("___") != len(blanks):
                e.append(f"fill blank count mismatch: template has {tpl.count('___')}, blanks has {len(blanks)}")
            for i, b in enumerate(blanks):
                if not isinstance(b, list) or not b or any(not isinstance(x, str) or x.strip() == "" for x in b):
                    e.append(f"fill blank {i} needs accepted answers, none empty")
    elif t == "spot":
        lines, wrong = c.get("lines"), c.get("wrong")
        if not isinstance(lines, list) or len(lines) < 2:
            e.append("spot needs at least 2 lines")
        elif any(not isinstance(l, str) for l in lines):
            e.append("spot lines must all be strings")
        elif not isinstance(wrong, list) or not wrong:
            e.append("spot wrong must be non-empty")
        else:
            if any(not isinstance(w, int) or isinstance(w, bool) or not 0 <= w < len(lines) for w in wrong):
                e.append("spot wrong index out of range")
            if len(set(map(str, wrong))) != len(wrong):
                e.append("spot wrong has duplicates")
        if not _s(c.get("why")):
            e.append("spot needs a non-empty why")
    elif t in ("fixbug", "write"):
        if not _s(c.get("prompt")):
            e.append(f"{t} needs a prompt")
        if not isinstance(c.get("starterCode"), str):
            e.append(f"{t} needs a string starterCode")
        if not _s(c.get("expectedOutput")):
            e.append(f"{t} needs expectedOutput")
        if not isinstance(c.get("hints"), list):
            e.append(f"{t} hints must be a list")
        if "stdin" in c and not isinstance(c["stdin"], str):
            e.append(f"{t} stdin must be text, one value per input() line")
    else:
        e.append(f"unknown check type {t!r}")
    return [f"{t}: {x}" if not x.startswith(str(t)) else x for x in e]
