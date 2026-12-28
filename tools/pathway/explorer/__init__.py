"""Source of the PharmAI Explorer lessons: one file per lesson, every text in three languages side by side."""


class T(tuple):
    """One text in English, Hindi and Kannada."""

    def __new__(cls, en, hi, kn):
        return super().__new__(cls, (en, hi, kn))


def bite(id, title, md, say, check):
    return {"id": id, "title": title, "md": md, "listen": [{"say": s} for s in say], "check": check}


def mcq(q, options, answer, why):
    return {"type": "mcq", "q": q, "options": options, "answer": answer, "why": why}


def steps(prompt, lines, distractors=None):
    c = {"type": "parsons", "mode": "steps", "prompt": prompt, "lines": [{"text": t, "indent": 0} for t in lines]}
    return {**c, "distractors": distractors} if distractors else c


def spot(prompt, lines, wrong, why):
    return {"type": "spot", "prompt": prompt, "lines": lines, "wrong": wrong, "why": why}


def fill(prompt, template, blanks):
    return {"type": "fill", "prompt": prompt, "template": template, "blanks": blanks}


def word(term, meaning):
    return {"term": term, "meaning": meaning}


def slip(mistake, see, fix):
    return {"mistake": mistake, "see": see, "fix": fix}


def ask(q, options, answer, why):
    return {"q": q, "options": options, "answer": answer, "why": why}


def node(label, *children):
    return {"label": label, "children": [c if isinstance(c, dict) else {"label": c} for c in children]}


def write(prompt, starter, expected, hints, must=None):
    """A small program the learner writes and runs in the browser."""
    c = {"type": "write", "prompt": prompt, "starterCode": starter, "expectedOutput": expected, "hints": hints}
    if must:
        c["mustContain"] = must
    return c
