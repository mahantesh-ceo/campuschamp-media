"""Copy the renderer's chapter times (video/out/bp101t-<L>-ep<N>-<lang>.chapters.txt) into
content/bp101t/videos.json as sources[lang].chapters = [[seconds, title], ...].

Usage: python3 tools/videos/add_chapters.py [lesson ...]   (default: every lesson in videos.json)"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT_DIR = os.path.join(ROOT, "video", "out")
VIDEOS = os.path.join(ROOT, "content", "bp101t", "videos.json")


def parse_chapters(text):
    """'m:ss Title' lines -> [[seconds, title], ...]"""
    chapters = []
    for line in text.splitlines():
        m = re.match(r"\s*(?:(\d+):)?(\d+):(\d{2})\s+(.+?)\s*$", line)
        if not m:
            continue
        h, mi, s, title = m.groups()
        chapters.append([int(h or 0) * 3600 + int(mi) * 60 + int(s), title])
    return chapters


def add_chapters(videos, out_dir, lessons=None):
    """Set sources[lang].chapters wherever the chapters file exists; return how many were set."""
    n = 0
    for lesson in lessons or [k for k in videos if not k.startswith("_")]:
        for ep in videos.get(lesson, []):
            for lang, source in ep.get("sources", {}).items():
                path = os.path.join(out_dir, f"bp101t-{lesson}-ep{ep['episode']}-{lang}.chapters.txt")
                if not os.path.exists(path):
                    continue
                with open(path, encoding="utf-8") as f:
                    chapters = parse_chapters(f.read())
                if chapters:
                    source["chapters"] = chapters
                    n += 1
    return n


if __name__ == "__main__":
    V = json.load(open(VIDEOS, encoding="utf-8"))
    n = add_chapters(V, OUT_DIR, sys.argv[1:] or None)
    json.dump(V, open(VIDEOS, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"chapters set on {n} sources")
