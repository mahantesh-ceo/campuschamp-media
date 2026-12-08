import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from add_chapters import add_chapters, parse_chapters  # noqa: E402


class AddChaptersTest(unittest.TestCase):
    def test_parse_chapters(self):
        self.assertEqual(parse_chapters("0:00 Intro\n1:05 Cmax and Tmax\n"), [[0, "Intro"], [65, "Cmax and Tmax"]])

    def _videos(self):
        return {"1-1": [{"episode": 1, "sources": {"en": {"mp4": "a"}, "hi": {"mp4": "b"}, "kn": {"mp4": "c"}}}]}

    def test_add_chapters_sets_each_language_found(self):
        with tempfile.TemporaryDirectory() as d:
            for lang in ("en", "hi"):
                with open(os.path.join(d, f"bp101t-1-1-ep1-{lang}.chapters.txt"), "w", encoding="utf-8") as f:
                    f.write("0:00 Intro\n0:30 Next\n")
            v = self._videos()
            self.assertEqual(add_chapters(v, d), 2)
            src = v["1-1"][0]["sources"]
            self.assertEqual(src["en"]["chapters"], [[0, "Intro"], [30, "Next"]])
            self.assertEqual(src["hi"]["chapters"], [[0, "Intro"], [30, "Next"]])
            self.assertNotIn("chapters", src["kn"])

    def test_add_chapters_skips_missing_files(self):
        with tempfile.TemporaryDirectory() as d:
            v = self._videos()
            self.assertEqual(add_chapters(v, d), 0)
            self.assertNotIn("chapters", v["1-1"][0]["sources"]["en"])

    def test_lessons_filter(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "bp101t-1-1-ep1-en.chapters.txt"), "w", encoding="utf-8") as f:
                f.write("0:00 Intro\n")
            v = self._videos()
            self.assertEqual(add_chapters(v, d, ["2-1"]), 0)


if __name__ == "__main__":
    unittest.main()
