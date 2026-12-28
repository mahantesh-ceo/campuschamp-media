#!/usr/bin/env python3
"""Checks every lesson of a bite-format course (pharmai-explorer): python3 tools/pathway/validate_course.py <course>"""
import json
import os
import re
import sys
from collections import Counter

if __package__ in (None, ""):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from checks import banned_errors, check_errors
else:
    from .checks import banned_errors, check_errors

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TRANSLATED = ("hook", "learn", "bites", "glossary", "mistakes", "quiz", "mindmap", "summary")
FIELDS = ("id", "unit", "unitTitle", "number", "title", "minutes", "free", "course", "sources") + TRANSLATED
LANGS = ("hi", "kn")


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _strs(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (list, dict)):
        for i in x.values() if isinstance(x, dict) else x:
            yield from _strs(i)


def _shape(x):
    """The structure of a section, ignoring its words."""
    if isinstance(x, dict):
        return {k: _shape(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_shape(i) for i in x]
    return "text" if isinstance(x, str) else x


def _bites_errors(where, bites, audio_dir):
    e = []
    for b in bites:
        w = f"{where}: bite {b.get('id')}"
        if not (b.get("title") and b.get("md")):
            e.append(f"{w}: needs a title and md")
        e += [f"{w}: {x}" for x in check_errors(b.get("check"))]
        for s in b.get("listen") or []:
            if not (s.get("say") or "").strip():
                e.append(f"{w}: empty narration")
            if s.get("audio") and not os.path.exists(os.path.join(audio_dir, s["audio"])):
                e.append(f"{w}: no audio file {s['audio']}")
    return e


def _text_errors(where, doc):
    text = list(_strs(doc))
    e = [f"{where}: {x}" for t in text for x in banned_errors(t)]
    return e + [f"{where}: banned word 'pharmacist' in {t[:60]!r}" for t in text if re.search("pharmacist", t, re.I)]


def lesson_errors(course, lid, root):
    d = os.path.join(root, "content", course, lid)
    audio = lambda lang: os.path.join(root, "audio", course, lid, lang)
    path = os.path.join(d, "en.json")
    if not os.path.exists(path):
        return [f"{lid}: en.json is missing"], None
    en = _load(path)
    e = [f"{lid}: missing {k}" for k in FIELDS if en.get(k) in (None, "", [], {})]
    if e:
        return e, None
    if en["id"] != lid or en["course"] != course or en["free"] is not True:
        e.append(f"{lid}: id, course or free is wrong")
    if not 4 <= len(en["bites"]) <= 6:
        e.append(f"{lid}: needs 4 to 6 bites, has {len(en['bites'])}")
    if len({b.get("id") for b in en["bites"]}) != len(en["bites"]):
        e.append(f"{lid}: bite ids repeat")
    if not any((b.get("check") or {}).get("type") == "parsons" for b in en["bites"]):
        e.append(f"{lid}: needs at least one parsons check")
    e += _bites_errors(lid, en["bites"], audio("en"))
    for q in en["quiz"]:
        if not (0 <= q["answer"] < len(q["options"]) and q.get("why") and len(set(q["options"])) == len(q["options"])):
            e.append(f"{lid}: quiz question is broken: {q['q'][:50]!r}")
    for s in en["sources"]:
        if not (s.get("title") and str(s.get("url", "")).startswith("https://")):
            e.append(f"{lid}: a source needs a title and an https link: {s}")
    e += _text_errors(lid, en)
    for lang in LANGS:
        where = f"{lid}/{lang}.json"
        p = os.path.join(d, f"{lang}.json")
        if not os.path.exists(p):
            e.append(f"{where} is missing")
            continue
        tr = _load(p)
        if set(tr.get("translatedSections") or []) != set(TRANSLATED):
            e.append(f"{where}: translatedSections must list {', '.join(TRANSLATED)}")
        for k in TRANSLATED:
            if _shape(tr.get(k)) != _shape(en[k]) and k != "bites":
                e.append(f"{where}: {k} does not line up with English (answer or number of items)")
        for a, b in zip(en["bites"], tr.get("bites") or []):
            sa, sb = _shape(a), _shape(b)
            for s in (sa, sb):  # a translated blank may accept more spellings
                if s.get("check", {}).get("type") == "text" and "blanks" in s["check"]:
                    s["check"]["blanks"] = len(s["check"]["blanks"])
            if sa != sb or a["id"] != b.get("id"):
                e.append(f"{where}: bite {a['id']} does not line up with English (answer or number of items)")
        if len(tr.get("bites") or []) != len(en["bites"]):
            e.append(f"{where}: number of bites differs")
        e += _bites_errors(where, tr.get("bites") or [], audio(lang)) + _text_errors(where, tr)
    return e, en


def course_errors(course, root=ROOT):
    base = os.path.join(root, "content", course)
    if not os.path.exists(os.path.join(base, "course.json")):
        return [f"{course}: course.json is missing"]
    listed = [l["id"] for u in _load(os.path.join(base, "course.json"))["units"] for l in u["lessons"]]
    folders = sorted(n for n in os.listdir(base) if os.path.isdir(os.path.join(base, n)))
    e = [f"{n}: folder and course.json do not agree" for n in sorted(set(listed) ^ set(folders))]
    places = Counter()
    for lid in listed:
        errs, en = lesson_errors(course, lid, root)
        e += errs
        if en:
            for q in en["quiz"] + [b["check"] for b in en["bites"] if b["check"].get("type") == "mcq"]:
                if len(q["options"]) == 4:
                    places[q["answer"]] += 1
    n = sum(places.values())
    if n >= 8 and max(places.values()) > 0.4 * n:
        e.append(f"{course}: too many right answers in the same place: {dict(places)}")
    return e


if __name__ == "__main__":
    course = sys.argv[1] if len(sys.argv) > 1 else "pharmai-explorer"
    errors = course_errors(course)
    print("\n".join(errors) or f"{course}: OK")
    sys.exit(1 if errors else 0)
