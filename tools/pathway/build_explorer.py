#!/usr/bin/env python3
"""Writes content/pharmai-explorer and its narration scripts from tools/pathway/explorer/l*.py."""
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from explorer import T  # noqa: E402
from validate_course import ROOT, TRANSLATED  # noqa: E402

COURSE = "pharmai-explorer"
LANGS = ("en", "hi", "kn")
NATIVE = {"hi": {"Python": "पाइथन"}, "kn": {"Python": "ಪೈಥಾನ್"}}
UNITS = [
    ("Unit I", "What AI is", ["1-1", "1-2", "1-3"]),
    ("Unit II", "Using AI well", ["2-1", "2-2", "2-3", "2-4"]),
    ("Unit III", "Safe AI and next steps", ["3-1", "3-2", "3-3", "3-4"]),
]


def pick(x, lang):
    if isinstance(x, T):
        return x[LANGS.index(lang)]
    if isinstance(x, dict):
        return {k: pick(v, lang) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [pick(v, lang) for v in x]
    return x


def write(path, doc):
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")


def spoken(text, lang):
    for a, b in NATIVE.get(lang, {}).items():
        text = text.replace(a, b)
    return text


def main():
    outline = []
    for unit, unit_title, ids in UNITS:
        lessons = []
        for lid in ids:
            src = importlib.import_module("explorer.l" + lid.replace("-", "_")).LESSON
            for lang in LANGS:
                doc = pick(src, lang)
                for b in doc["bites"]:
                    for i, s in enumerate(b.get("listen", []), 1):
                        name = f"{b['id']}-{i:02d}.mp3"
                        if os.path.exists(os.path.join(ROOT, "audio", COURSE, lid, lang, name)):
                            s["audio"] = name
                if lang == "en":
                    head = {"id": lid, "unit": unit, "unitTitle": unit_title, "number": lid.replace("-", "."), "title": doc["title"],
                            "minutes": doc["minutes"], "free": True, "course": COURSE, "audioLanguages": list(LANGS)}
                    write(f"content/{COURSE}/{lid}/en.json", {**head, **{k: doc[k] for k in TRANSLATED}, "sources": doc["sources"]})
                else:
                    write(f"content/{COURSE}/{lid}/{lang}.json", {"translatedSections": list(TRANSLATED), **{k: doc[k] for k in TRANSLATED}})
            tracks = [{"id": b["id"], "prefix": b["id"] + "-", "lang": lang, "tts": [spoken(s["say"], lang) for s in b["listen"]], "display": [s["say"] for s in b["listen"]]}
                      for lang in LANGS for b in pick(src, lang)["bites"]]
            write(f"scripts/{COURSE}/{lid}.json", {"course": COURSE, "lesson": lid, "voices": {"en": "Ritu", "hi": "Ritu", "kn": "Chaitra"}, "tracks": tracks})
            lessons.append({"id": lid, "title": src["title"], "minutes": src["minutes"], "available": True, "translations": ["hi", "kn"]})
        outline.append({"unit": unit, "title": unit_title, "hours": 1, "lessons": lessons})
    names = [{"code": "en", "label": "English"}, {"code": "hi", "label": "हिन्दी"}, {"code": "kn", "label": "ಕನ್ನಡ"}]
    write(f"content/{COURSE}/course.json", {"code": "Explorer", "title": "PharmAI Explorer: AI in Pharmacy", "semester": "", "credits": 0, "hours": 3,
                                            "readLanguages": names, "listenLanguages": names, "units": outline})


if __name__ == "__main__":
    main()
