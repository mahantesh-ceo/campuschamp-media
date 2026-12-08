import json, os, tempfile, unittest
from tools.pathway.bp101t_bites import propose_bites, write_bites

CODE = "# comment\nx = 1\n\nif x:\n    print(x)\n    print(x)\nx = 1\ny = 2\nz = 3\nw = 4\n"


def lesson(**kw):
    d = {"id": "9-9",
         "explanation": [{"heading": "H1", "md": "m1", "callout": "tip"}, {"heading": "H2", "md": "m2"},
                         {"heading": "H3", "md": "m3"}],
         "quiz": [{"q": "q1", "options": ["a", "b"], "answer": 1, "why": "w1"},
                  {"q": "q2", "options": ["c", "d"], "answer": 0, "why": "w2"}],
         "animations": [{"id": "an", "afterExplanation": 1}],
         "walkthrough": {"code": CODE},
         "tasks": [{"id": "t1", "title": "Find the bug", "md": "fix it", "starterCode": "s", "expectedOutput": "o",
                    "hints": ["h"], "check": {"type": "contains", "mustContain": ["print"]}},
                   {"id": "t2", "title": "Print it", "md": "do", "starterCode": "", "expectedOutput": "o2",
                    "hints": [], "check": {"type": "contains", "mustContain": []}}]}
    d.update(kw)
    return d


def by_id(bites):
    return {b["id"]: b for b in bites}


class T(unittest.TestCase):
    def test_concepts_take_quiz_in_order(self):
        b = by_id(propose_bites(lesson(), {}))
        self.assertEqual(b["c1"]["check"], {"type": "mcq", "q": "q1", "options": ["a", "b"], "answer": 1, "why": "w1"})
        self.assertEqual(b["c2"]["check"]["q"], "q2")
        self.assertNotIn("check", b["c3"])
        self.assertEqual(b["c1"]["md"], "m1\n\n> tip")
        self.assertEqual(b["c2"]["md"], "m2")
        self.assertEqual(b["c1"]["title"], "H1")

    def test_object_callout_is_flattened(self):
        l = lesson()
        l["explanation"][1]["callout"] = {"type": "tip", "title": "T", "md": "body"}
        self.assertEqual(by_id(propose_bites(l, {}))["c2"]["md"], "m2\n\n> **T.** body")

    def test_quote_and_mdAfter_kept(self):
        l = lesson()
        l["explanation"][1].update(quote="q text", mdAfter="after text", callout="tip")
        self.assertEqual(by_id(propose_bites(l, {}))["c2"]["md"], "m2\n\n> q text\n\nafter text\n\n> tip")

    def test_animation_placed_by_afterExplanation(self):
        b = by_id(propose_bites(lesson(), {}))
        self.assertEqual(b["c2"]["media"], {"kind": "animation", "ref": "an"})
        self.assertNotIn("media", b["c1"])

    def test_walkthrough_after_last_concept_by_default(self):
        ids = [b["id"] for b in propose_bites(lesson(), {})]
        self.assertEqual(ids[:4], ["c1", "c2", "c3", "w1"])
        ids = [b["id"] for b in propose_bites(lesson(walkthrough={"code": CODE, "afterExplanation": 0}), {})]
        self.assertEqual(ids[:4], ["c1", "w1", "c2", "c3"])
        w = by_id(propose_bites(lesson(), {}))["w1"]
        self.assertEqual(w["title"], "Watch it run")
        self.assertEqual(w["media"], {"kind": "walkthrough", "ref": "walkthrough"})

    def test_walkthrough_parsons_skips_comments_and_keeps_indent(self):
        c = by_id(propose_bites(lesson(), {}))["w1"]["check"]
        self.assertEqual(c["type"], "parsons")
        self.assertEqual(c["mode"], "code")
        self.assertEqual(c["prompt"], "Put the lines in the order the program runs them")
        self.assertEqual(c["lines"], [{"text": "x = 1", "indent": 0}, {"text": "if x:", "indent": 0},
                                      {"text": "print(x)", "indent": 1}, {"text": "y = 2", "indent": 0},
                                      {"text": "z = 3", "indent": 0}])

    def test_video_bite_only_when_published(self):
        self.assertNotIn("v1", by_id(propose_bites(lesson(), {})))
        v = by_id(propose_bites(lesson(), {"9-9": [{"episode": 1}]}))["v1"]
        self.assertEqual(v["media"], {"kind": "video", "ref": "1"})
        self.assertEqual(v["title"], "Watch the lesson video")
        self.assertNotIn("check", v)

    def test_find_the_bug_task_is_fixbug(self):
        p = by_id(propose_bites(lesson(), {}))["p1"]
        self.assertTrue(p["practice"])
        self.assertEqual(p["title"], "Find the bug")
        self.assertEqual(p["check"], {"type": "fixbug", "prompt": "fix it", "starterCode": "s",
                                      "expectedOutput": "o", "hints": ["h"], "mustContain": ["print"]})

    def test_other_task_is_write(self):
        self.assertEqual(by_id(propose_bites(lesson(), {}))["p2"]["check"]["type"], "write")

    def test_refuses_existing_bites_without_force(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "en.json"), "w") as f:
            json.dump(lesson(bites=[{"id": "x"}]), f)
        with self.assertRaises(SystemExit):
            write_bites(d, {})
        self.assertEqual(write_bites(d, {}, force=True), ["c3"])
        with open(os.path.join(d, "en.json")) as f:
            self.assertEqual(json.load(f)["bites"][0]["id"], "c1")


if __name__ == "__main__":
    unittest.main()
