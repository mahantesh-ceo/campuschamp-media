import copy, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_course as v

BITES = [
    {"id": "b1", "title": "One", "md": "Text", "check": {"type": "parsons", "mode": "steps", "prompt": "Order", "lines": [{"text": t, "indent": 0} for t in ("A", "B", "C")]}},
    {"id": "b2", "title": "Two", "md": "Text", "check": {"type": "mcq", "q": "?", "options": ["x", "y"], "answer": 1, "why": "Because."}},
    {"id": "b3", "title": "Three", "md": "Text", "check": {"type": "spot", "prompt": "Tap", "lines": ["ok", "bad"], "wrong": [1], "why": "Because."}},
    {"id": "b4", "title": "Four", "md": "Text", "check": {"type": "fill", "prompt": "Fill", "template": "a ___", "blanks": [["b"]]}},
]
LESSON = {"id": "1-1", "unit": "Unit 1", "unitTitle": "U", "number": "1.1", "title": "T", "minutes": 12, "free": True, "hook": {"title": "H", "md": "M"},
          "learn": ["a"], "bites": BITES, "glossary": [{"term": "t", "meaning": "m"}], "mistakes": [{"mistake": "a", "see": "b", "fix": "c"}],
          "quiz": [{"q": "?", "options": ["a", "b"], "answer": 0, "why": "w"}], "mindmap": {"label": "L", "children": [{"label": "c"}]}, "summary": ["s"],
          "course": "demo", "sources": [{"title": "S", "url": "https://example.org/x"}]}


class ValidateCourse(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.en = copy.deepcopy(LESSON)
        tr = {k: copy.deepcopy(LESSON[k]) for k in v.TRANSLATED}
        self.hi = {"translatedSections": list(v.TRANSLATED), **tr}
        self.kn = copy.deepcopy(self.hi)
        self.course = {"units": [{"unit": 1, "title": "U", "lessons": [{"id": "1-1", "title": "T", "available": True, "translations": ["hi", "kn"]}]}]}

    def tearDown(self):
        self.tmp.cleanup()

    def run_it(self):
        d = os.path.join(self.root, "content", "demo", "1-1")
        os.makedirs(d, exist_ok=True)
        json.dump(self.course, open(os.path.join(self.root, "content", "demo", "course.json"), "w"))
        for n in ("en", "hi", "kn"):
            if getattr(self, n) is not None:
                json.dump(getattr(self, n), open(os.path.join(d, n + ".json"), "w"))
        return v.course_errors("demo", self.root)

    def has(self, text):
        e = self.run_it()
        self.assertTrue(any(text in x for x in e), e)

    def test_good_course_passes(self):
        self.assertEqual(self.run_it(), [])

    def test_missing_field(self):
        del self.en["glossary"]
        self.has("glossary")

    def test_lesson_folder_not_listed(self):
        os.makedirs(os.path.join(self.root, "content", "demo", "1-2"))
        self.has("1-2")

    def test_bite_count(self):
        self.en["bites"] = self.en["bites"][:3]
        self.has("4 to 6 bites")

    def test_needs_a_parsons(self):
        self.en["bites"][0]["check"] = copy.deepcopy(self.en["bites"][1]["check"])
        self.has("parsons")

    def test_bad_check(self):
        self.en["bites"][1]["check"]["answer"] = 5
        self.has("out of range")

    def test_source_must_be_https(self):
        self.en["sources"][0]["url"] = "http://example.org"
        self.has("https")

    def test_banned_words_in_any_language_file(self):
        self.hi["summary"] = ["Become a pharmacist"]
        self.has("banned")

    def test_missing_translation(self):
        self.kn = None
        self.has("kn.json")

    def test_translated_answer_must_match(self):
        self.hi["bites"][1]["check"]["answer"] = 0
        self.has("answer")

    def test_translated_steps_must_stay_different(self):
        for l in self.kn["bites"][0]["check"]["lines"]:
            l["text"] = "same"
        self.has("duplicate")

    def test_audio_must_exist_when_named(self):
        self.en["bites"][0]["listen"] = [{"say": "Hi", "audio": "b1-01.mp3"}]
        self.has("b1-01.mp3")

    def test_one_answer_place_must_not_dominate(self):
        self.en["quiz"] = [{"q": str(i), "options": ["a", "b", "c", "d"], "answer": 1, "why": "w"} for i in range(8)]
        for n in (self.hi, self.kn):
            n["quiz"] = copy.deepcopy(self.en["quiz"])
        self.has("same place")


if __name__ == "__main__":
    unittest.main()
