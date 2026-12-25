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
        t = c.get("title") or ""
        if t and t[-1] not in ".?!":
            t += "."  # a title that already ends a sentence gets no extra full stop
        return (f"**{t}** " if t else "") + c.get("md", "")
    return str(c)


STOP = {"which", "what", "these", "python", "following", "about", "there", "their"}


def _topic_words(text):
    return {w.lower() for w in re.findall(r"[^\W\d_]{4,}", text or "")} - STOP


def _errors_md(errors):
    parts = [errors.get("intro") or ""]
    for ex in errors.get("examples") or []:
        if ex.get("title"):
            parts.append(f"**{ex['title']}**")
        if ex.get("md"):
            parts.append(ex["md"])
        if ex.get("code"):
            parts.append(f"```python\n{ex['code']}\n```")
        if ex.get("output"):
            parts.append(f"```text\n{ex['output']}\n```")
    return "\n\n".join(p for p in parts if p)


def _has_errors(errors):
    return isinstance(errors, dict) and bool(errors.get("intro") or errors.get("examples"))


def propose_bites(lesson, videos):
    explanation = lesson.get("explanation") or []
    quiz = lesson.get("quiz") or []
    anims = lesson.get("animations") or []
    bites = []
    used = set()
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
        mine = _topic_words(b["title"]) | _topic_words(md)
        qi = next((k for k, q in enumerate(quiz) if k not in used and _topic_words(q.get("q")) & mine), None)
        if qi is not None:
            used.add(qi)
            q = quiz[qi]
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

    errors = lesson.get("errors")
    if _has_errors(errors):
        at = max((k + 1 for k, b in enumerate(bites) if re.fullmatch(r"w\d+", b["id"])), default=len(bites))
        bites.insert(at, {"id": "e1", "title": errors.get("heading") or "When Python gets stuck",
                          "md": _errors_md(errors)})

    for j, t in enumerate(lesson.get("tasks") or []):
        title = t.get("title", "")
        kind = "fixbug" if re.search(r"fix|bug", title, re.I) else "write"
        bites.append({"id": f"p{j + 1}", "title": title, "practice": True,
                      "check": {"type": kind, "prompt": t.get("md", ""),
                                "starterCode": t.get("starterCode", ""),
                                "expectedOutput": t.get("expectedOutput", ""),
                                "hints": t.get("hints", []),
                                "mustContain": (t.get("check") or {}).get("mustContain", []),
                                **({"stdin": t["stdin"]} if t.get("stdin") else {}),
                                **({"plot": True} if (t.get("check") or {}).get("plot") else {})}})

    exam = lesson.get("exam") or {}
    if (exam.get("short") or []) + (exam.get("long") or []):
        bites.append({"id": "r1", "title": "Exam Corner", "media": {"kind": "exam", "ref": "exam"}})
    if lesson.get("summary"):
        bites.append({"id": "r2", "title": "Summary", "media": {"kind": "summary", "ref": "summary"}})
    propose_clips(lesson, bites, (videos or {}).get(lesson.get("id")) or [])
    return bites


SKIP = re.compile(r"^(intro|quick check|what's next\??|practise.*|try it yourself)$", re.I)


def _words(text):
    return {w.lower() for w in re.findall(r"[^\W\d_]+", text or "")
            if len(w) >= 4 or (len(w) == 3 and w.isupper())}


def _match_by_title(concept_titles, chapter_titles):
    """For fewer chapters than concepts: chapter k -> concept index (or None), monotone."""
    cw = [_words(t) for t in concept_titles]
    nc, nk = len(cw), len(chapter_titles)
    sc = [[len(_words(t) & c) for c in cw] for t in chapter_titles]
    # best[k][q]: best total score using chapters k.. with concepts q.. (strictly increasing)
    best = [[0] * (nc + 1) for _ in range(nk + 1)]
    for k in range(nk - 1, -1, -1):
        for q in range(nc - 1, -1, -1):
            take = sc[k][q] + best[k + 1][q + 1] if sc[k][q] else -1
            best[k][q] = max(take, best[k + 1][q], best[k][q + 1])
    out, k, q = [None] * nk, 0, 0
    while k < nk and q < nc:
        if sc[k][q] and best[k][q] == sc[k][q] + best[k + 1][q + 1]:
            out[k] = q
            k, q = k + 1, q + 1
        elif best[k][q] == best[k + 1][q]:
            k += 1
        else:
            q += 1
    used = {q for q in out if q is not None}
    for k, q in enumerate(out):
        if q is not None:
            continue
        lo = max([x for x in out[:k] if x is not None], default=-1)
        hi = min([x for x in out[k + 1:] if x is not None], default=len(cw))
        free = next((x for x in range(lo + 1, hi) if x not in used), None)
        out[k] = free
        if free is not None:
            used.add(free)
    return out


def clip_warnings(bites):
    w = []
    miss = [b["id"] for b in bites if re.fullmatch(r"c\d+", b["id"]) and "clip" not in b]
    if miss:
        w.append("concepts with no clip: " + ", ".join(miss))
    clipped = [b for b in bites if "clip" in b]
    for i, a in enumerate(clipped):
        for b in clipped[i + 1:]:
            x, y = a["clip"], b["clip"]
            if x["episode"] == y["episode"] and x["from"] <= y["to"] and y["from"] <= x["to"]:
                w.append(f"chapters shared by {a['id']} and {b['id']}")
    return w


def _spread(n, chapters):
    """Assign n concepts to the ordered chapter indexes: one each, ranges, or shared when short."""
    c = len(chapters)
    if c == 0:
        return []
    if c >= n:
        out, pos = [], 0
        for i in range(n):
            size = c // n + (1 if i < c % n else 0)
            out.append((chapters[pos], chapters[pos + size - 1]))
            pos += size
        return out
    return [(chapters[i * c // n],) * 2 for i in range(n)]


def propose_clips(lesson, bites, episodes):
    """Set a proposed `clip` {episode, from, to} (chapter indexes) on bites, in place."""
    by_id = {b["id"]: b for b in bites}
    concepts = [b["id"] for b in bites if re.fullmatch(r"c\d+", b["id"])]
    homes = {}      # bite id -> (episode, [chapter indexes])
    pool = []       # (episode number, [chapter indexes]) for concept bites, per episode
    recap_done = False
    ch_titles = {}
    for ep in episodes or []:
        chs = (((ep.get("sources") or {}).get("en") or {}).get("chapters")) or []
        n = ep.get("episode")
        walk = ep.get("placement") == "walkthrough"
        rest = []
        for i, ch in enumerate(chs):
            title = str(ch[1]).strip() if len(ch) > 1 else ""
            ch_titles[(n, i)] = title
            if SKIP.match(title):
                continue
            if re.fullmatch(r"recap", title, re.I):
                if not recap_done:
                    recap_done = True
                    homes["r2"] = (n, [i])
            elif re.search(r"errors|mistakes", title, re.I):
                homes.setdefault("r1", (n, [i]))
            elif re.fullmatch(r"walkthrough", title, re.I):
                homes.setdefault("w1", (n, [i]))
            else:
                rest.append(i)
        if walk:
            if rest:
                homes.setdefault("w1", (n, rest))
        elif rest:
            pool.append((ep, n, rest))
    for bid, (n, idx) in homes.items():
        if bid in by_id and idx:
            by_id[bid]["clip"] = {"episode": n, "from": min(idx), "to": max(idx)}

    if not concepts or not pool:
        return
    k, m = len(concepts), len(pool)
    starts = [i * k // m for i in range(m)]
    for j, (ep, _n, _r) in enumerate(pool):
        if ep.get("placement") != "explanation":
            continue
        ew = _words(((ep.get("title") or {}).get("en")))
        hit = next((q for q, cid in enumerate(concepts)
                    if ew & _words(by_id[cid].get("title"))), None)
        if hit is not None:
            starts[j] = hit
            for i in range(j):
                starts[i] = min(starts[i], hit)
            for i in range(j + 1, m):
                starts[i] = max(starts[i], min(hit + 1, k))
    for j, (_ep, n, rest) in enumerate(pool):
        lo = starts[j]
        hi = starts[j + 1] if j + 1 < m else k
        if lo >= hi:
            continue
        if len(rest) < hi - lo:
            ids = concepts[lo:hi]
            titles = [str((ch_titles.get((n, i)) or "")) for i in rest]
            hits = _match_by_title([by_id[c].get("title") for c in ids], titles)
            for i, q in zip(rest, hits):
                if q is not None:
                    by_id[ids[q]]["clip"] = {"episode": n, "from": i, "to": i}
            continue
        for cid, (a, b) in zip(concepts[lo:hi], _spread(hi - lo, rest)):
            by_id[cid]["clip"] = {"episode": n, "from": a, "to": b}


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
    return [b["id"] for b in lesson["bites"] if not b.get("check") and (b.get("media") or {}).get("kind") != "exam"]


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
        with open(os.path.join(bp_dir, lid, "en.json"), encoding="utf-8") as f:
            for w in clip_warnings(json.load(f)["bites"]):
                print(f"{lid}: warning: {w}")
        if missing:
            print("needs a check: " + ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
