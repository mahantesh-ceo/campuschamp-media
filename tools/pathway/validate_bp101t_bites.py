#!/usr/bin/env python3
"""Validate BP101T lesson bites.

media.ref mapping: walkthrough -> ref is free text, the lesson needs a walkthrough object;
animation -> ref is an animation id in en.json; video -> ref is an episode number
(string or int) in content/bp101t/videos.json[lesson-id].
"""
import argparse
import json
import os
import re
import sys

if __package__ in (None, ""):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from checks import check_errors, banned_errors
else:
    from .checks import check_errors, banned_errors

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BP_DIR = os.path.join(ROOT, "content", "bp101t")
FORBIDDEN = ["id", "media", "practice", "type", "mode", "answer", "blanks", "wrong", "lines",
             "distractors", "starterCode", "expectedOutput", "mustContain"]


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _strs(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for i in x:
            yield from _strs(i)
    elif isinstance(x, dict):
        for i in x.values():
            yield from _strs(i)


def _keys(x):
    if isinstance(x, dict):
        for k, v in x.items():
            yield k
            yield from _keys(v)
    elif isinstance(x, list):
        for i in x:
            yield from _keys(i)


def bite_text(b):
    """Prose of a bite for the banned scan (never code fields)."""
    out = []
    for k in ("title", "md", "body"):
        out += list(_strs(b.get(k)))
    for l in b.get("listen") or []:
        if isinstance(l, dict):
            out += list(_strs(l.get("say")))
    c = b.get("check")
    if isinstance(c, dict):
        for k in ("q", "prompt", "options", "why", "hints", "template", "blanks", "distractors"):
            out += list(_strs(c.get(k)))
        for l in c.get("lines") or []:
            out += list(_strs(l.get("text") if isinstance(l, dict) else l))
    return out


def _banned(bites, label):
    e = []
    for b in bites:
        if isinstance(b, dict):
            for t in bite_text(b):
                e += [f"{label}: bite {b.get('id', '?')}: {m}" for m in banned_errors(t)]
    return e


def _chk(b):
    c = b.get("check")
    return c if isinstance(c, dict) else {}


def _same_len(lid, lang, i, ec, tc, key, e):
    if key in tc and isinstance(ec.get(key), list):
        if not isinstance(tc[key], list) or len(tc[key]) != len(ec[key]):
            e.append(f"{lid}/{lang}: bite {i + 1} {key} length differs from en")


def lesson_errors(lesson_dir):
    lid = os.path.basename(os.path.normpath(lesson_dir))
    try:
        en = _load(os.path.join(lesson_dir, "en.json"))
    except (OSError, ValueError) as ex:
        return [f"{lid}: cannot read en.json: {ex}"]
    bites = en.get("bites")
    if not isinstance(bites, list) or not bites:
        return [f"{lid}: no bites"]
    e = []
    bad = [i + 1 for i, b in enumerate(bites) if not isinstance(b, dict)]
    if bad:
        return [f"{lid}: bite {i} is not an object" for i in bad]
    for i, b in enumerate(bites):
        for k in ("id", "title"):
            if not isinstance(b.get(k), str) or not b[k].strip():
                e.append(f"{lid}: bite {i + 1} needs a non-empty string {k}")
    ids = [b["id"] for b in bites if isinstance(b.get("id"), str)]
    if len(set(ids)) != len(ids):
        e.append(f"{lid}: duplicate bite ids")
    learning = [b for b in bites if b.get("check") and b.get("practice") is not True]
    practice = [b for b in bites if b.get("practice") is True]
    if not 5 <= len(learning) <= 8:
        e.append(f"{lid}: need 5-8 learning bites, found {len(learning)}")
    for b in bites:
        if b.get("check") is not None:
            e += [f"{lid}: bite {b.get('id')}: {m}" for m in check_errors(b["check"])]
    for b in bites:
        c = _chk(b)
        if c.get("type") == "parsons" and c.get("mode") != "code":
            e.append(f"{lid}: bite {b.get('id')}: parsons must be mode code in BP101T")
    if not any(_chk(b).get("type") == "parsons" for b in learning):
        e.append(f"{lid}: no parsons bite among learning bites")

    tasks = en.get("tasks") or []
    if len(practice) != len(tasks):
        e.append(f"{lid}: practice mismatch: {len(practice)} practice bites vs {len(tasks)} tasks")
    else:
        for i, (p, t) in enumerate(zip(practice, tasks)):
            c = _chk(p)
            for k in ("starterCode", "expectedOutput"):
                if c.get(k) != t.get(k):
                    e.append(f"{lid}: practice mismatch: bite {p.get('id')} {k} differs from task {i + 1}")

    videos = [b for b in bites if isinstance(b.get("media"), dict) and b["media"].get("kind") == "video"]
    if len(videos) > 1:
        e.append(f"{lid}: at most one video bite, found {len(videos)}")
    for b in videos:
        if b.get("check"):
            e.append(f"{lid}: video bite {b.get('id')} must have no check")
    for b in bites:
        if not b.get("check") and b not in videos:
            e.append(f"{lid}: bite {b.get('id')} has no check and is not a video bite")

    anim_ids = {a.get("id") for a in en.get("animations") or []}
    eps = None
    for b in bites:
        m = b.get("media")
        if not m:
            continue
        if not isinstance(m, dict):
            e.append(f"{lid}: bite {b.get('id')}: media is not an object")
            continue
        kind, ref = m.get("kind"), m.get("ref")
        if kind == "walkthrough":
            if not isinstance(en.get("walkthrough"), dict):
                e.append(f"{lid}: bite {b.get('id')}: media walkthrough but lesson has no walkthrough")
        elif kind == "animation":
            if ref not in anim_ids:
                e.append(f"{lid}: bite {b.get('id')}: unknown animation ref {ref!r}")
        elif kind == "video":
            if eps is None:
                try:
                    v = _load(os.path.join(os.path.dirname(os.path.normpath(lesson_dir)), "videos.json"))
                except (OSError, ValueError):
                    v = {}
                eps = {str(x.get("episode")) for x in v.get(lid) or [] if isinstance(x, dict)}
            if str(ref) not in eps:
                e.append(f"{lid}: bite {b.get('id')}: unknown video episode ref {ref!r}")
        else:
            e.append(f"{lid}: bite {b.get('id')}: unknown media kind {kind!r}")

    e += _banned(bites, f"{lid}/en")
    for lang in ("hi", "kn"):
        try:
            tr = _load(os.path.join(lesson_dir, f"{lang}.json"))
        except (OSError, ValueError) as ex:
            e.append(f"{lid}: cannot read {lang}.json: {ex}")
            continue
        if "bites" not in (tr.get("translatedSections") or []):
            e.append(f"{lid}/{lang}: 'bites' missing from translatedSections")
        tb = tr.get("bites")
        if not isinstance(tb, list):
            e.append(f"{lid}/{lang}: no bites")
            continue
        if len(tb) != len(bites):
            e.append(f"{lid}/{lang}: bite count {len(tb)} differs from en {len(bites)}")
        for i, b in enumerate(tb):
            if not isinstance(b, dict):
                e.append(f"{lid}/{lang}: bite {i + 1} is not an object")
                continue
            for k in sorted(set(_keys(b)) & set(FORBIDDEN)):
                e.append(f"{lid}/{lang}: bite {i + 1} carries forbidden key {k!r}")
            if i < len(bites):
                ec, tc = _chk(bites[i]), _chk(b)
                if "template" in tc and "template" in ec:
                    if not isinstance(tc["template"], str):
                        e.append(f"{lid}/{lang}: bite {i + 1} template must be a string")
                    elif tc["template"].count("___") != ec["template"].count("___"):
                        e.append(f"{lid}/{lang}: bite {i + 1} template ___ count differs from en")
                for key in ("options", "hints"):
                    _same_len(lid, lang, i, ec, tc, key, e)
                if "hints" in b and isinstance(bites[i].get("hints"), list):
                    if not isinstance(b["hints"], list) or len(b["hints"]) != len(bites[i]["hints"]):
                        e.append(f"{lid}/{lang}: bite {i + 1} hints length differs from en")
        e += _banned(tb, f"{lid}/{lang}")
    return e


def resolve(args):
    ids = sorted(d for d in os.listdir(BP_DIR) if os.path.isdir(os.path.join(BP_DIR, d)))
    out = []
    for a in args:
        m = [d for d in ids if d == a or d.startswith(a + "-")]
        out += m or [a]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("targets", nargs="+", help="unit number or lesson id, e.g. 1 or 1-1")
    errs = []
    for lid in resolve(ap.parse_args(argv).targets):
        errs += lesson_errors(os.path.join(BP_DIR, lid))
    for x in errs:
        print(x)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
