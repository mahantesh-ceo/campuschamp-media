import json, os, tempfile, unittest
from tools.pathway.bp101t_bites import propose_bites, propose_clips, clip_warnings, write_bites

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


def ep(n, placement, title, chapters):
    return {"episode": n, "placement": placement, "title": {"en": title},
            "sources": {"en": {"mp4": "x", "poster": "y", "seconds": 60,
                               "chapters": [[i * 10, t] for i, t in enumerate(chapters)]}}}


def by_id(bites):
    return {b["id"]: b for b in bites}


class T(unittest.TestCase):
    def test_concept_takes_quiz_question_that_shares_a_word(self):
        l = lesson(explanation=[{"heading": "What is a prescription?", "md": "A prescription lists doses."},
                                {"heading": "Interpreter", "md": "It runs code line by line."},
                                {"heading": "Libraries", "md": "Ready-made toolkits."}],
                   quiz=[{"q": "Which tool runs code?", "options": ["a", "b"], "answer": 1, "why": "w1"},
                         {"q": "A prescription is written for whom?", "options": ["c", "d"], "answer": 0,
                          "why": "w2"}])
        b = by_id(propose_bites(l, {}))
        self.assertEqual(b["c1"]["check"], {"type": "mcq", "q": "A prescription is written for whom?",
                                            "options": ["c", "d"], "answer": 0, "why": "w2"})
        self.assertEqual(b["c2"]["check"]["q"], "Which tool runs code?")
        self.assertNotIn("check", b["c3"])

    def test_concept_gets_no_quiz_question_by_position(self):
        b = by_id(propose_bites(lesson(), {}))
        for cid in ("c1", "c2", "c3"):
            self.assertNotIn("check", b[cid])

    def test_stoplist_words_do_not_match(self):
        l = lesson(explanation=[{"heading": "About Python", "md": "These are the following things."}],
                   quiz=[{"q": "Which of these is about Python, there and their?", "options": ["a", "b"],
                          "answer": 0, "why": "w"}])
        self.assertNotIn("check", by_id(propose_bites(l, {}))["c1"])

    def test_quiz_question_used_at_most_once(self):
        l = lesson(explanation=[{"heading": "Dose", "md": "m"}, {"heading": "Dose again", "md": "m"}],
                   quiz=[{"q": "What is a dose?", "options": ["a", "b"], "answer": 0, "why": "w"}])
        b = by_id(propose_bites(l, {}))
        self.assertEqual(b["c1"]["check"]["q"], "What is a dose?")
        self.assertNotIn("check", b["c2"])

    def test_match_is_case_insensitive_and_needs_four_letters(self):
        l = lesson(explanation=[{"heading": "DOSES", "md": "m"}, {"heading": "Use", "md": "the cat"}],
                   quiz=[{"q": "Why doses?", "options": ["a", "b"], "answer": 0, "why": "w"},
                         {"q": "Why use the cat?", "options": ["a", "b"], "answer": 0, "why": "w"}])
        b = by_id(propose_bites(l, {}))
        self.assertEqual(b["c1"]["check"]["q"], "Why doses?")
        self.assertNotIn("check", b["c2"])

    ERR = {"intro": "Mistakes are normal.",
           "examples": [{"title": "Stops at a line", "code": "print(a)", "output": "NameError: x", "md": "It stopped."},
                        {"title": "Missing bracket", "code": "print(", "output": "SyntaxError: y", "md": "Nothing ran."}]}

    def test_errors_bite_between_walkthrough_and_practice(self):
        ids = [b["id"] for b in propose_bites(lesson(errors=self.ERR, exam={"short": [1], "long": []},
                                                      summary=["s"]), {})]
        self.assertEqual(ids, ["c1", "c2", "c3", "w1", "e1", "p1", "p2", "r1", "r2"])

    def test_errors_bite_content(self):
        e = by_id(propose_bites(lesson(errors=self.ERR), {}))["e1"]
        self.assertEqual(e["title"], "When Python gets stuck")
        self.assertNotIn("practice", e)
        self.assertEqual(e["md"], "Mistakes are normal.\n\n**Stops at a line**\n\nIt stopped.\n\n"
                         "```python\nprint(a)\n```\n\n```text\nNameError: x\n```\n\n"
                         "**Missing bracket**\n\nNothing ran.\n\n```python\nprint(\n```\n\n```text\nSyntaxError: y\n```")

    def test_errors_bite_uses_lesson_heading(self):
        e = by_id(propose_bites(lesson(errors=dict(self.ERR, heading="Reading errors")), {}))["e1"]
        self.assertEqual(e["title"], "Reading errors")

    def test_errors_bite_without_walkthrough_follows_concepts(self):
        ids = [b["id"] for b in propose_bites(lesson(errors=self.ERR, walkthrough=None), {})]
        self.assertEqual(ids[:5], ["c1", "c2", "c3", "e1", "p1"])

    def test_no_errors_bite_when_errors_empty_or_missing(self):
        for errs in ({}, {"intro": "", "examples": []}, None):
            ids = [b["id"] for b in propose_bites(lesson(errors=errs), {})]
            self.assertNotIn("e1", ids)
        self.assertNotIn("e1", [b["id"] for b in propose_bites(lesson(), {})])

    def test_object_callout_is_flattened(self):
        l = lesson()
        l["explanation"][1]["callout"] = {"type": "tip", "title": "T", "md": "body"}
        self.assertEqual(by_id(propose_bites(l, {}))["c2"]["md"], "m2\n\n> **T.** body")

    def test_callout_title_ending_in_question_mark_gets_no_full_stop(self):
        l = lesson()
        l["explanation"][1]["callout"] = {"type": "tip", "title": "Why?", "md": "body"}
        self.assertEqual(by_id(propose_bites(l, {}))["c2"]["md"], "m2\n\n> **Why?** body")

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

    def test_practice_check_carries_the_chart_rule(self):
        L = lesson()
        L["tasks"][1]["check"]["plot"] = True
        p = by_id(propose_bites(L, {}))
        self.assertIs(p["p2"]["check"]["plot"], True)
        self.assertNotIn("plot", p["p1"]["check"])

    def test_practice_check_carries_task_stdin(self):
        L = lesson()
        L["tasks"][1]["stdin"] = "Ananya\n52"
        p = by_id(propose_bites(L, {}))
        self.assertEqual(p["p2"]["check"]["stdin"], "Ananya\n52")
        self.assertNotIn("stdin", p["p1"]["check"])

    def test_no_video_bite(self):
        ids = [b["id"] for b in propose_bites(lesson(), {"9-9": [ep(1, "top", "Intro talk", ["A", "B", "C"])]})]
        self.assertNotIn("v1", ids)
        self.assertFalse([b for b in propose_bites(lesson(), {}) if (b.get("media") or {}).get("kind") == "video"])

    def test_revise_bites_last(self):
        bites = propose_bites(lesson(exam={"short": [1], "long": []}, summary=["s"]), {})
        self.assertEqual([b["id"] for b in bites][-4:], ["p1", "p2", "r1", "r2"])
        b = by_id(bites)
        self.assertEqual(b["r1"], {"id": "r1", "title": "Exam Corner", "media": {"kind": "exam", "ref": "exam"}})
        self.assertEqual(b["r2"], {"id": "r2", "title": "Summary", "media": {"kind": "summary", "ref": "summary"}})

    def test_no_exam_bite_without_questions(self):
        ids = [b["id"] for b in propose_bites(lesson(exam={"note": "n", "short": [], "long": []}, summary=["s"]), {})]
        self.assertNotIn("r1", ids)
        self.assertEqual(ids[-1], "r2")
        ids = [b["id"] for b in propose_bites(lesson(exam={"short": [1], "long": []}), {})]
        self.assertEqual(ids[-1], "r1")
        self.assertNotIn("r2", ids)

    def test_summary_reported_as_needing_check(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "en.json"), "w") as f:
            json.dump(lesson(exam={"short": [1], "long": []}, summary=["s"]), f)
        self.assertEqual(write_bites(d, {}), ["c1", "c2", "c3", "r2"])

    def test_clips_match_counts_one_each(self):
        l = lesson()
        bites = propose_bites(l, {})
        propose_clips(l, bites, [ep(1, "top", "Topic", ["Intro", "One", "Two", "Three", "Quick check"])])
        b = by_id(bites)
        self.assertEqual([b[i]["clip"] for i in ("c1", "c2", "c3")],
                         [{"episode": 1, "from": 1, "to": 1}, {"episode": 1, "from": 2, "to": 2},
                          {"episode": 1, "from": 3, "to": 3}])
        self.assertNotIn("clip", b["p1"])

    def test_clips_skip_intro_quick_check_practise(self):
        l = lesson()
        bites = propose_bites(l, {})
        titles = ["Intro", "A", "Practise free", "B", "Quick check", "What's next?", "C", "Try it yourself"]
        propose_clips(l, bites, [ep(1, "top", "Topic", titles)])
        b = by_id(bites)
        self.assertEqual([(b[i]["clip"]["from"], b[i]["clip"]["to"]) for i in ("c1", "c2", "c3")],
                         [(1, 1), (3, 3), (6, 6)])

    def test_clips_ranges_when_more_chapters(self):
        l = lesson()
        bites = propose_bites(l, {})
        propose_clips(l, bites, [ep(1, "top", "Topic", ["Intro"] + list("ABCDEFG"))])
        b = by_id(bites)
        self.assertEqual([(b[i]["clip"]["from"], b[i]["clip"]["to"]) for i in ("c1", "c2", "c3")],
                         [(1, 3), (4, 5), (6, 7)])

    def test_fewer_chapters_than_concepts_by_title(self):
        heads = ["A concentration\u2013time curve", "Cmax and Tmax", "The therapeutic window",
                 "AUC: the area under the curve", "Half-life on a log scale"]
        l = lesson(explanation=[{"heading": h, "md": "m"} for h in heads], quiz=[], animations=[], tasks=[],
                   exam={"short": [1], "long": []}, summary=["s"])
        bites = propose_bites(l, {})
        propose_clips(l, bites, [ep(1, "top", "Curves", [
            "Intro", "The life of a dose", "Cmax and Tmax", "The therapeutic window",
            "AUC: the area under the curve", "Walkthrough", "Common errors", "Quick check", "Recap"])])
        b = by_id(bites)
        self.assertEqual([b[i].get("clip", {}).get("from") for i in ("c1", "c2", "c3", "c4", "c5")],
                         [1, 2, 3, 4, None])
        self.assertEqual(clip_warnings(bites), ["concepts with no clip: c5"])

    def test_walkthrough_and_recap_homes(self):
        l = lesson(exam={"short": [1], "long": []}, summary=["s"])
        bites = propose_bites(l, {})
        propose_clips(l, bites, [ep(1, "top", "Topic", ["Intro", "A", "B", "C", "Walkthrough", "Common errors",
                                                         "Quick check", "Recap", "Recap"])])
        b = by_id(bites)
        self.assertEqual(b["w1"]["clip"], {"episode": 1, "from": 4, "to": 4})
        self.assertEqual(b["r1"]["clip"], {"episode": 1, "from": 5, "to": 5})
        self.assertEqual(b["r2"]["clip"], {"episode": 1, "from": 7, "to": 7})
        self.assertEqual(b["c3"]["clip"], {"episode": 1, "from": 3, "to": 3})

    def test_three_episode_lesson_by_title(self):
        l = lesson(id="1-1", exam={"short": [1], "long": []}, summary=["s"],
                   explanation=[{"heading": "What is a program?", "md": "a"},
                                {"heading": "What is a programming language?", "md": "b"},
                                {"heading": "Why Python?", "md": "c"},
                                {"heading": "How does Python run a program?", "md": "d"}],
                   quiz=[], animations=[], tasks=[])
        eps = [ep(1, "top", "What is a program?", ["Intro", "P1", "P2", "P3", "P4", "Quick check", "Recap"]),
               ep(2, "explanation", "Why Python?", ["Intro", "Y1", "Y2", "Y3", "Y4", "Quick check", "Recap"]),
               ep(3, "walkthrough", "Your first program", ["Intro", "Your first program", "3 beginner mistakes",
                                                           "Quick check", "Recap", "Try it yourself"])]
        bites = propose_bites(l, {"1-1": eps})
        self.assertEqual([b["id"] for b in bites], ["c1", "c2", "c3", "c4", "w1", "r1", "r2"])
        b = by_id(bites)
        c = lambda i: (b[i]["clip"]["episode"], b[i]["clip"]["from"], b[i]["clip"]["to"])
        self.assertEqual([c("c1"), c("c2"), c("c3"), c("c4")], [(1, 1, 2), (1, 3, 4), (2, 1, 2), (2, 3, 4)])
        self.assertEqual(c("w1"), (3, 1, 1))
        self.assertEqual(c("r1"), (3, 2, 2))
        self.assertEqual(c("r2"), (1, 6, 6))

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
        self.assertEqual(write_bites(d, {}, force=True), ["c1", "c2", "c3"])
        with open(os.path.join(d, "en.json")) as f:
            self.assertEqual(json.load(f)["bites"][0]["id"], "c1")


if __name__ == "__main__":
    unittest.main()
