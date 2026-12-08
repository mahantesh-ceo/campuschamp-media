#!/usr/bin/env python3
"""Propose draft BP101T bites from an existing lesson (deterministic).

CLI: python3 tools/pathway/bp101t_bites.py <id>... [--force]
Writes `bites` into content/bp101t/<id>/en.json; refuses when bites exist unless --force.
"""
import argparse
import json
import os
import re
import sys

if __package__ in (None, ""):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BP_DIR = os.path.join(ROOT, "content", "bp101t")


def _parsons(code):
    lines, seen = [], set()
    for raw in (code or "").splitlines():
        text = raw.strip()
        if not text or text.startswith("#"):
            continue
        indent = (len(raw) - len(raw.lstrip(" "))) // 4
        if (text, indent) in seen:
            continue
        seen.add((text, indent))
        lines.append({"text": text, "indent": indent})
        if len(lines) == 5:
            break
    return {"type": "parsons", "mode": "code",
            "prompt": "Put the lines in the order the program runs them", "lines": lines}


def _callout(c):
    """Callouts are {type, title, md} objects in real lessons; plain strings are also accepted."""
    if isinstance(c, dict):
        return (f"**{c['title']}.** " if c.get("title") else "") + c.get("md", "")
    return str(c)


def propose_bites(lesson, videos):
    explanation = lesson.get("explanation") or []
    quiz = lesson.get("quiz") or []
    anims = lesson.get("animations") or []
    bites = []
    for i, ex in enumerate(explanation):
        md = ex.get("md", "")
        if ex.get("quote"):
            md += "\n\n> " + ex["quote"]
        if ex.get("mdAfter"):
            md += "\n\n" + ex["mdAfter"]
        if ex.get("callout"):
            md += "\n\n> " + _callout(ex["callout"])
        b = {"id": f"c{i + 1}", "title": ex.get("heading", ""), "md": md}
        anim = next((a for a in anims if a.get("afterExplanation") == i), None)
        if anim:
            b["media"] = {"kind": "animation", "ref": anim["id"]}
        if i < len(quiz):
            q = quiz[i]
            b["check"] = {"type": "mcq", "q": q.get("q"), "options": q.get("options"),
                          "answer": q.get("answer"), "why": q.get("why")}
        bites.append(b)

    wt = lesson.get("walkthrough")
    if isinstance(wt, dict):
        after = wt.get("afterExplanation")
        pos = len(bites)
        if isinstance(after, int) and not isinstance(after, bool):
            pos = next((k + 1 for k, b in enumerate(bites) if b["id"] == f"c{after + 1}"), pos)
        bites.insert(pos, {"id": "w1", "title": "Watch it run",
                           "media": {"kind": "walkthrough", "ref": "walkthrough"},
                           "check": _parsons(wt.get("code"))})

    if (videos or {}).get(lesson.get("id")):
        bites.append({"id": "v1", "title": "Watch the lesson video",
                      "media": {"kind": "video", "ref": "1"}})

    for j, t in enumerate(lesson.get("tasks") or []):
        title = t.get("title", "")
        kind = "fixbug" if re.search(r"fix|bug", title, re.I) else "write"
        bites.append({"id": f"p{j + 1}", "title": title, "practice": True,
                      "check": {"type": kind, "prompt": t.get("md", ""),
                                "starterCode": t.get("starterCode", ""),
                                "expectedOutput": t.get("expectedOutput", ""),
                                "hints": t.get("hints", []),
                                "mustContain": (t.get("check") or {}).get("mustContain", [])}})
    return bites


def write_bites(lesson_dir, videos, force=False):
    path = os.path.join(lesson_dir, "en.json")
    with open(path, encoding="utf-8") as f:
        lesson = json.load(f)
    if lesson.get("bites") and not force:
        raise SystemExit(f"{lesson.get('id')}: bites already exist (use --force to overwrite)")
    lesson["bites"] = propose_bites(lesson, videos)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(lesson, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return [b["id"] for b in lesson["bites"] if not b.get("check") and (b.get("media") or {}).get("kind") != "video"]


def main(argv=None, bp_dir=BP_DIR):
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    with open(os.path.join(bp_dir, "videos.json"), encoding="utf-8") as f:
        videos = json.load(f)
    for lid in a.ids:
        missing = write_bites(os.path.join(bp_dir, lid), videos, a.force)
        print(f"{lid}: wrote bites")
        if missing:
            print("needs a check: " + ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
