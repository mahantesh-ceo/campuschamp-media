#!/usr/bin/env python3
"""Validate BP101T lesson bites.

media.ref mapping: walkthrough -> ref is free text, the lesson needs a walkthrough object;
animation -> ref is an animation id in en.json; exam/summary -> ref is exam/summary.
clip {episode, from, to} (chapter indexes) is checked against content/bp101t/videos.json[lesson-id].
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
FORBIDDEN = ["id", "media", "clip", "film", "practice", "type", "mode", "answer", "blanks", "wrong", "lines",
             "distractors", "starterCode", "expectedOutput", "mustContain", "run", "stdin", "snippet", "image", "plot"]

# Video budget (founder, 2026-12-15): one concept film per lesson; walkthrough, practice and recap bites
# have no video; error bites use shared clips from error-films.json.
PR_FILM_LEGACY = {"1-1", "1-2"}  # practice/recap films approved before the budget
BITE_FILM_LEGACY = {"1-1", "1-2", "1-3"}  # lessons made with one film per bite


def bite_role(b):
    """What a bite is for: practice, recap, walkthrough, concept, error or other."""
    if b.get("practice") is True:
        return "practice"
    kind = (b.get("media") or {}).get("kind") if isinstance(b.get("media"), dict) else None
    if kind in ("exam", "summary"):
        return "recap"
    if kind == "walkthrough":
        return "walkthrough"
    bid = b.get("id") if isinstance(b.get("id"), str) else ""
    if bid.startswith("c"):
        return "concept"
    if bid.startswith("e"):
        return "error"
    return "other"


ERROR_FILM_DIR = "media/bp101t/errors/"


def load_error_films(bp_dir):
    """The shared error clips in <bp_dir>/error-films.json, and any problems with that file. No file is an empty library."""
    path = os.path.join(bp_dir, "error-films.json")
    if not os.path.exists(path):
        return [], []
    try:
        reg = _load(path)
    except (OSError, ValueError) as ex:
        return [], [f"error-films.json: cannot read: {ex}"]
    films = reg.get("films") if isinstance(reg, dict) else None
    if not isinstance(films, list):
        return [], ["error-films.json: needs a films list"]
    e = []
    for f in films:
        fm = f.get("film") if isinstance(f, dict) else None
        mp4 = fm.get("mp4") if isinstance(fm, dict) else None
        if not (isinstance(mp4, str) and mp4.startswith(ERROR_FILM_DIR)):
            fid = f.get("id") if isinstance(f, dict) else f
            e.append(f"error-films.json: {fid}: mp4 must be under {ERROR_FILM_DIR}")
    return [f for f in films if isinstance(f, dict)], e


def video_budget_errors(lid, bites, bp_dir):
    e = []
    if lid not in PR_FILM_LEGACY:
        for b in bites:
            if bite_role(b) in ("practice", "recap") and ("film" in b or "clip" in b):
                e.append(f"{lid}: bite {b.get('id')}: practice and recap bites have no video (film or clip)")
    if lid not in BITE_FILM_LEGACY:
        for b in bites:
            if "film" in b and bite_role(b) not in ("concept", "error", "practice", "recap"):
                e.append(f"{lid}: bite {b.get('id')}: only one concept bite and error bites may carry a film")
        ids = [str(b.get("id")) for b in bites if "film" in b and bite_role(b) == "concept"]
        if len(ids) > 1:
            e.append(f"{lid}: one concept film per lesson, found {len(ids)} ({', '.join(ids)})")
        library, reg_errors = load_error_films(bp_dir)
        e += reg_errors
        for b in bites:
            if bite_role(b) == "error" and isinstance(b.get("film"), dict) \
                    and not any(b["film"] == f.get("film") for f in library):
                e.append(f"{lid}: bite {b.get('id')}: an error film must come from error-films.json")
    return e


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


def lesson_errors(lesson_dir, langs=("hi", "kn")):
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
    # Predict, then run: the code must be readable in the question, since an app without Run shows only q, snippet and md
    for b in bites:
        c = _chk(b)
        run = c.get("run")
        if not isinstance(run, str):
            continue
        shown = f"{c.get('q') or ''}\n{c.get('snippet') or ''}\n{b.get('md') or ''}"
        for line in (x.strip() for x in run.splitlines()):
            if line and line not in shown:
                e.append(f"{lid}: bite {b.get('id')}: run line {line!r} is not shown in the question")
    for b in bites:
        c = _chk(b)
        if c.get("type") == "parsons" and c.get("mode") != "code":
            e.append(f"{lid}: bite {b.get('id')}: parsons must be mode code in BP101T")
    if not any(_chk(b).get("type") == "parsons" for b in learning):
        e.append(f"{lid}: no parsons bite among learning bites")
    # The app shows options as written: a lesson of all-B answers can be passed by tapping B
    right = [c.get("answer") for c in map(_chk, learning) if c.get("type") == "mcq" and len(c.get("options") or []) == 4]
    for i in range(4):
        if len(right) >= 5 and right.count(i) > len(right) // 2:
            e.append(f"{lid}: right answer is {'ABCD'[i]} in {right.count(i)} of {len(right)} questions: "
                     "run balance_answers.py")

    tasks = en.get("tasks") or []
    if len(practice) != len(tasks):
        e.append(f"{lid}: practice mismatch: {len(practice)} practice bites vs {len(tasks)} tasks")
    else:
        for i, (p, t) in enumerate(zip(practice, tasks)):
            c = _chk(p)
            for k in ("starterCode", "expectedOutput", "stdin"):
                if c.get(k) != t.get(k):
                    e.append(f"{lid}: practice mismatch: bite {p.get('id')} {k} differs from task {i + 1}")
            if bool(c.get("plot")) != bool((t.get("check") or {}).get("plot")):
                e.append(f"{lid}: practice mismatch: bite {p.get('id')} plot differs from task {i + 1}")

    # Charts: the ones in the text, and the one a question asks the student to read
    for b in bites:
        srcs = re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", b.get("md") or "")
        if "image" in _chk(b):
            im = _chk(b)["image"]
            if not isinstance(im, dict) or any(not str(im.get(k) or "").strip() for k in ("src", "alt")):
                e.append(f"{lid}: bite {b.get('id')}: image needs src and alt")
            else:
                srcs.append(im["src"])
        for src in srcs:
            if not src.startswith("https:") and not os.path.isfile(os.path.join(ROOT, src)):
                e.append(f"{lid}: bite {b.get('id')}: picture {src!r} not found")

    for b in bites:
        if isinstance(b.get("media"), dict) and b["media"].get("kind") == "video":
            e.append(f"{lid}: bite {b.get('id')}: video bites are gone, use clip")
    revise = [b.get("id") for b in bites if b.get("id") in ("r1", "r2")]
    if revise != [x for x in ("r1", "r2") if x in revise]:
        e.append(f"{lid}: r1 must come before r2")
    tail = [b.get("id") for b in bites[len(bites) - len(revise):]] if revise else []
    if tail != revise:
        e.append(f"{lid}: r1/r2 must be the last bites")
    for b in bites:
        if not b.get("check") and b.get("id") != "r1":
            e.append(f"{lid}: bite {b.get('id')} has no check")
        if b.get("id") == "r1" and b.get("check"):
            e.append(f"{lid}: bite r1 must have no check")

    try:
        v = _load(os.path.join(os.path.dirname(os.path.normpath(lesson_dir)), "videos.json"))
    except (OSError, ValueError):
        v = {}
    eps = {str(x.get("episode")): x for x in v.get(lid) or [] if isinstance(x, dict)}
    for b in bites:
        if "clip" not in b:
            continue
        cl, bid = b["clip"], b.get("id")
        if b.get("practice") is True:
            e.append(f"{lid}: bite {bid}: clip is not allowed on practice bites")
        ok = (isinstance(cl, dict) and all(isinstance(cl.get(k), int) and not isinstance(cl.get(k), bool)
                                           for k in ("episode", "from", "to")))
        if not ok:
            e.append(f"{lid}: bite {bid}: clip needs integer episode, from, to")
            continue
        ep = eps.get(str(cl["episode"]))
        if ep is None:
            e.append(f"{lid}: bite {bid}: clip episode {cl['episode']} not in videos.json")
            continue
        for lang, src in sorted((ep.get("sources") or {}).items()):
            chs = src.get("chapters") if isinstance(src, dict) else None
            if chs and not 0 <= cl["from"] <= cl["to"] < len(chs):
                e.append(f"{lid}: bite {bid}: clip {cl['from']}-{cl['to']} out of range for {lang} "
                         f"({len(chs)} chapters)")
        if not any(isinstance(s_, dict) and s_.get("chapters") for s_ in (ep.get("sources") or {}).values()):
            if not 0 <= cl["from"] <= cl["to"]:
                e.append(f"{lid}: bite {bid}: clip from/to out of range")

    # the episode made for a bite: its files must be in this repo
    for b in bites:
        if "film" not in b:
            continue
        fm, bid = b["film"], b.get("id")
        if not isinstance(fm, dict) or not isinstance(fm.get("mp4"), str):
            e.append(f"{lid}: bite {bid}: film needs an mp4 path")
            continue
        sec = fm.get("seconds")
        if sec is not None and (not isinstance(sec, int) or isinstance(sec, bool) or sec <= 0):
            e.append(f"{lid}: bite {bid}: film seconds must be a whole number")
        for key in ("mp4", "poster", "captions"):
            path = fm.get(key)
            if path is not None and not (isinstance(path, str) and os.path.isfile(os.path.join(ROOT, path))):
                e.append(f"{lid}: bite {bid}: film {key} {path!r} not found")

    e += video_budget_errors(lid, bites, os.path.dirname(os.path.normpath(lesson_dir)))

    anim_ids = {a.get("id") for a in en.get("animations") or []}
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
        elif kind in ("exam", "summary"):
            if ref != kind:
                e.append(f"{lid}: bite {b.get('id')}: media {kind} ref must be {kind!r}")
        else:
            e.append(f"{lid}: bite {b.get('id')}: unknown media kind {kind!r}")

    e += _banned(bites, f"{lid}/en")
    for lang in langs:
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
    ap.add_argument("--en-only", action="store_true", help="skip the hi and kn translation checks")
    a = ap.parse_args(argv)
    errs = []
    for lid in resolve(a.targets):
        errs += lesson_errors(os.path.join(BP_DIR, lid), () if a.en_only else ("hi", "kn"))
    for x in errs:
        print(x)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
