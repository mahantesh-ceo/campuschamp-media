import copy, json, os, tempfile, unittest
from tools.pathway.validate_bp101t_bites import lesson_errors
from tools.pathway.checks import banned_errors, check_errors

TASKS = [{"id": "t1", "starterCode": "print(1)", "expectedOutput": "1"},
         {"id": "t2", "starterCode": "print(2)", "expectedOutput": "2"}]


def mcq(i):
    return {"id": f"b{i}", "title": f"Bite {i}", "md": "A pharmacist checks batches.",
            "check": {"type": "mcq", "q": "Q?", "options": ["a", "b"], "answer": 1, "why": "because"}}


def en_bites():
    b = [mcq(i) for i in range(1, 6)]
    b.append({"id": "b6", "title": "Order", "check": {"type": "parsons", "mode": "code", "prompt": "Order it",
              "lines": [{"text": "a = 1", "indent": 0}, {"text": "b = 2", "indent": 0}, {"text": "print(a)", "indent": 0}]}})
    b.append({"id": "b7", "title": "Fill", "check": {"type": "fill", "prompt": "p", "template": "x = ___",
              "blanks": [["1"]]}})
    for i, t in enumerate(TASKS):
        b.append({"id": f"p{i}", "title": "Practice", "practice": True,
                  "check": {"type": "write", "prompt": "do it", "starterCode": t["starterCode"],
                            "expectedOutput": t["expectedOutput"], "hints": []}})
    return b


def tr_bites(bites):
    out = []
    for b in bites:
        o = {"title": "T", "md": "m"}
        if not isinstance(b, dict):
            out.append(o)
            continue
        c = b.get("check")
        if c is not None and not isinstance(c, dict):
            out.append(o)
            continue
        if c and c["type"] == "mcq":
            o["check"] = {"q": "Q", "options": ["a", "b"], "why": "w"}
        elif c and c["type"] == "fill":
            o["check"] = {"prompt": "p", "template": "x = ___"}
        elif c:
            o["check"] = {"prompt": "p"}
        out.append(o)
    return out


def summary():
    return {"id": "r2", "title": "Summary", "media": {"kind": "summary", "ref": "summary"},
            "check": {"type": "mcq", "q": "Q?", "options": ["a", "b"], "answer": 0, "why": "because"}}


FILM = {"mp4": "media/bp101t/1-3/en/series-c1.mp4", "seconds": 120}
LIB = {"mp4": "media/bp101t/errors/en/name-error.mp4", "seconds": 60, "lang": "en"}


CHECK = {"type": "mcq", "q": "Q?", "options": ["a", "b"], "answer": 1, "why": "because"}


def add_bite(en, bite):
    """Recap bites go last, as real lessons have them; the rest go first. Every bite but Exam Corner gets a check."""
    bite = dict(bite)
    if (bite.get("media") or {}).get("kind") != "exam":
        bite.setdefault("check", dict(CHECK))
    if bite["id"].startswith("r"):
        en["bites"].append(bite)
    else:  # takes the place of a plain fixture bite, so the lesson keeps 5-8 learning bites
        en["bites"].pop(next(i for i, b in enumerate(en["bites"]) if b["id"].startswith("b")))
        en["bites"].insert(0, bite)


class T(unittest.TestCase):
    def build(self, en_mut=None, tr_mut=None, lid_name="1-1"):
        d = tempfile.mkdtemp()
        lid = os.path.join(d, lid_name)
        os.mkdir(lid)
        en = {"id": lid_name, "tasks": copy.deepcopy(TASKS), "walkthrough": {"code": "x"},
              "animations": [{"id": "anim1", "afterExplanation": 0}], "bites": en_bites()}
        if en_mut:
            en_mut(en)
        json.dump(en, open(os.path.join(lid, "en.json"), "w"))
        json.dump({lid_name: [{"episode": 1, "placement": "top", "title": {}, "sources": {
            "en": {"chapters": [[0, "a"], [5, "b"], [9, "c"], [12, "d"]]},
            "hi": {"chapters": [[0, "a"], [5, "b"], [9, "c"]]}}}]},
                  open(os.path.join(d, "videos.json"), "w"))
        for lang in ("hi", "kn"):
            tr = {"translatedSections": ["bites"], "bites": tr_bites(en["bites"])}
            if tr_mut:
                tr_mut(lang, tr)
            json.dump(tr, open(os.path.join(lid, f"{lang}.json"), "w"))
        return lid

    def has(self, errs, sub):
        self.assertTrue(any(sub in e for e in errs), errs)

    def test_valid_lesson_passes(self):
        self.assertEqual(lesson_errors(self.build()), [])

    def test_english_only_skips_translations(self):
        lid = self.build()
        os.remove(os.path.join(lid, "hi.json"))
        self.has(lesson_errors(lid), "cannot read hi.json")
        self.assertEqual(lesson_errors(lid, langs=("kn",)), [])
        os.remove(os.path.join(lid, "kn.json"))
        self.assertEqual(lesson_errors(lid, langs=()), [])

    def test_english_only_cli_flag(self):
        from tools.pathway import validate_bp101t_bites as v
        lid = self.build()
        os.remove(os.path.join(lid, "hi.json"))
        os.remove(os.path.join(lid, "kn.json"))
        old = v.BP_DIR
        v.BP_DIR = os.path.dirname(lid)
        try:
            self.assertEqual(v.main(["1-1"]), 1)
            self.assertEqual(v.main(["--en-only", "1-1"]), 0)
        finally:
            v.BP_DIR = old

    def test_four_learning_bites_fails(self):
        def m(en):
            del en["bites"][:3]
        self.has(lesson_errors(self.build(m, lambda l, t: t.update(bites=t["bites"][3:]))), "5-8 learning")

    def test_same_answer_position_fails(self):
        def m(en):
            for b in en["bites"][:5]:
                b["check"].update(options=["a", "b", "c", "d"], answer=1)
        self.has(lesson_errors(self.build(m), langs=()), "right answer is B in 5 of 5")

    def test_no_parsons_fails(self):
        def m(en):
            en["bites"][5] = mcq(9)
        self.has(lesson_errors(self.build(m)), "no parsons")

    def test_mcq_answer_out_of_range_fails(self):
        def m(en):
            en["bites"][0]["check"]["answer"] = 5
        self.has(lesson_errors(self.build(m)), "answer out of range")

    def test_mcq_empty_run_fails(self):
        def m(en):
            en["bites"][0]["check"]["run"] = "  "
        self.has(lesson_errors(self.build(m)), "mcq run must be non-empty code")

    def test_run_code_must_be_shown_in_question(self):
        def m(en):
            en["bites"][0]["md"] = "Read this."
            en["bites"][0]["check"]["q"] = "What does this show?"
            en["bites"][0]["check"]["run"] = "print(1)"
        self.has(lesson_errors(self.build(m)), "run line 'print(1)' is not shown in the question")

    def test_run_code_shown_in_md_passes(self):
        def m(en):
            en["bites"][0]["md"] = "```python\nx = 2\nprint(x)\n```"
            en["bites"][0]["check"]["run"] = "x = 2\n\nprint(x)"
        self.assertEqual(lesson_errors(self.build(m)), [])

    def test_run_code_shown_in_snippet_passes(self):
        def m(en):
            en["bites"][0]["md"] = "Read this."
            en["bites"][0]["check"]["q"] = "What does this print?"
            en["bites"][0]["check"]["snippet"] = "x = 5\nif x > 3:\n    print(x)"
            en["bites"][0]["check"]["run"] = en["bites"][0]["check"]["snippet"]
        self.assertEqual(lesson_errors(self.build(m)), [])

    def test_mcq_empty_snippet_fails(self):
        def m(en):
            en["bites"][0]["check"]["snippet"] = " "
        self.has(lesson_errors(self.build(m)), "mcq snippet must be non-empty code")

    def test_hi_bite_carries_snippet_fails(self):
        def m(l, t):
            if l == "hi":
                t["bites"][0]["check"]["snippet"] = "print(1)"
        self.has(lesson_errors(self.build(None, m)), "forbidden key 'snippet'")

    def test_hi_bite_carries_run_fails(self):
        def m(l, t):
            if l == "hi":
                t["bites"][0]["check"]["run"] = "print(1)"
        self.has(lesson_errors(self.build(None, m)), "forbidden key 'run'")

    def test_fill_blank_count_mismatch_fails(self):
        def m(en):
            en["bites"][6]["check"]["blanks"] = [["1"], ["2"]]
        self.has(lesson_errors(self.build(m)), "blank count mismatch")

    def test_empty_accepted_answer_fails(self):
        def m(en):
            en["bites"][6]["check"]["blanks"] = [[""]]
        self.has(lesson_errors(self.build(m)), "none empty")

    def test_practice_mismatch_with_tasks_fails(self):
        def m(en):
            en["bites"][-1]["check"]["expectedOutput"] = "wrong"
        self.has(lesson_errors(self.build(m)), "practice mismatch")

    def test_practice_stdin_must_match_task(self):
        def m(en):
            en["tasks"][-1]["stdin"] = "Ananya"
        self.has(lesson_errors(self.build(m)), "stdin differs from task")
        def ok(en):
            en["tasks"][-1]["stdin"] = "Ananya"
            en["bites"][-1]["check"]["stdin"] = "Ananya"
        self.assertEqual(lesson_errors(self.build(ok)), [])

    def test_practice_chart_rule_must_match_task(self):
        def m(en):
            en["tasks"][-1]["check"] = {"plot": True}
        self.has(lesson_errors(self.build(m)), "plot differs from task")
        def m(en):
            en["tasks"][-1]["check"] = {"plot": True}
            en["bites"][-1]["check"]["plot"] = True
        self.assertEqual(lesson_errors(self.build(m)), [])

    def test_question_chart_needs_a_file_and_a_description(self):
        def put(image):
            def m(en):
                en["bites"][0]["check"]["image"] = image
            return lesson_errors(self.build(m))
        real = "media/bp101t/5-1/charts/s1.png"
        self.assertEqual(put({"src": real, "alt": "A falling line"}), [])
        self.has(put({"src": real, "alt": " "}), "image needs src and alt")
        self.has(put({"src": "media/bp101t/5-1/charts/none.png", "alt": "x"}), "not found")
        self.has(put(real), "image needs src and alt")

    def test_text_chart_must_exist(self):
        def m(en):
            en["bites"][0]["md"] = "![x](media/bp101t/5-1/charts/none.png)"
        self.has(lesson_errors(self.build(m)), "not found")

    def test_write_stdin_must_be_text(self):
        c = {"type": "write", "prompt": "p", "starterCode": "", "expectedOutput": "1", "hints": [], "stdin": 4}
        self.has(check_errors(c), "stdin must be text")

    def test_hi_bite_carries_stdin_fails(self):
        def m(l, t):
            if l == "hi":
                t["bites"][-1]["check"]["stdin"] = "x"
        self.has(lesson_errors(self.build(None, m)), "forbidden key 'stdin'")

    def test_hi_bite_count_differs_fails(self):
        self.has(lesson_errors(self.build(None, lambda l, t: l == "hi" and t["bites"].pop())), "hi: bite count")

    def test_hi_bite_carries_answer_fails(self):
        def m(l, t):
            if l == "hi":
                t["bites"][0]["check"]["answer"] = 1
        self.has(lesson_errors(self.build(None, m)), "forbidden key 'answer'")

    def test_hi_missing_bites_in_translatedSections_fails(self):
        def m(l, t):
            if l == "hi":
                t["translatedSections"] = []
        self.has(lesson_errors(self.build(None, m)), "translatedSections")

    def test_translated_template_blank_count_fails(self):
        def m(l, t):
            if l == "kn":
                t["bites"][6]["check"]["template"] = "x"
        self.has(lesson_errors(self.build(None, m)), "template ___ count")

    def test_unknown_animation_ref_fails(self):
        def m(en):
            en["bites"][1]["media"] = {"kind": "animation", "ref": "nope"}
        self.has(lesson_errors(self.build(m)), "unknown animation ref")

    def test_known_refs_pass(self):
        def m(en):
            en["bites"][1]["media"] = {"kind": "animation", "ref": "anim1"}
            en["bites"][2]["media"] = {"kind": "walkthrough", "ref": "walkthrough"}
            en["bites"][3]["clip"] = {"episode": 1, "from": 0, "to": 2}
            en["bites"].append({"id": "r1", "title": "Exam Corner", "media": {"kind": "exam", "ref": "exam"}})
            en["bites"].append(summary())
        self.assertEqual(lesson_errors(self.build(m)), [])

    def test_clip_out_of_range(self):
        for clip in ({"episode": 1, "from": 0, "to": 3},   # hi has only 3 chapters
                     {"episode": 1, "from": 2, "to": 1}, {"episode": 1, "from": -1, "to": 1},
                     {"episode": 7, "from": 0, "to": 1}):
            self.has(lesson_errors(self.build(lambda en, c=clip: en["bites"][0].update(clip=c))), "clip")

    def test_clip_not_on_practice(self):
        self.has(lesson_errors(self.build(lambda en: en["bites"][-1].update(clip={"episode": 1, "from": 0, "to": 1}))), "clip")

    def test_video_bite_rejected(self):
        def m(en):
            en["bites"].insert(3, {"id": "v", "title": "Watch", "media": {"kind": "video", "ref": "1"}})
        self.has(lesson_errors(self.build(m)), "video")

    def test_summary_needs_check(self):
        def m(en):
            en["bites"].append({"id": "r2", "title": "Summary", "media": {"kind": "summary", "ref": "summary"}})
        self.has(lesson_errors(self.build(m)), "r2")

    def test_revise_bites_must_be_last_in_order(self):
        def m(en):
            en["bites"].insert(2, {"id": "r1", "title": "Exam Corner", "media": {"kind": "exam", "ref": "exam"}})
        self.has(lesson_errors(self.build(m)), "last")
        def m2(en):
            en["bites"].append(summary())
            en["bites"].append({"id": "r1", "title": "Exam Corner", "media": {"kind": "exam", "ref": "exam"}})
        self.has(lesson_errors(self.build(m2)), "r1 must come before r2")

    FILM = {"mp4": "media/bp101t/1-1/en/series-c1.mp4", "poster": "media/bp101t/1-1/en/series-c1.jpg",
            "captions": "media/bp101t/1-1/en/series-c1.vtt", "seconds": 120, "lang": "en"}

    def test_film_ok_on_concept_and_practice(self):
        def m(en):
            en["bites"][0]["film"] = dict(self.FILM)
            en["bites"][-1]["film"] = dict(self.FILM)
        self.assertEqual(lesson_errors(self.build(m)), [])

    def test_film_file_missing(self):
        for key in ("mp4", "poster", "captions"):
            self.has(lesson_errors(self.build(lambda en, k=key: en["bites"][0].update(film=dict(self.FILM, **{k: "media/none.x"})))), "film")

    def test_film_needs_mp4_and_whole_seconds(self):
        self.has(lesson_errors(self.build(lambda en: en["bites"][0].update(film={"poster": self.FILM["poster"]}))), "film")
        self.has(lesson_errors(self.build(lambda en: en["bites"][0].update(film=dict(self.FILM, seconds="2:00")))), "film")

    def test_film_forbidden_in_translation(self):
        def tm(lang, tr):
            tr["bites"][0]["film"] = dict(self.FILM)
        self.has(lesson_errors(self.build(None, tm)), "forbidden key 'film'")

    def test_clip_forbidden_in_translation(self):
        def tm(lang, tr):
            tr["bites"][0]["clip"] = {"episode": 1, "from": 0, "to": 1}
        self.has(lesson_errors(self.build(None, tm)), "forbidden key 'clip'")

    def test_banned_text_fails(self):
        def m(en):
            en["bites"][0]["md"] = "This is a PCI-approved course"
        self.has(lesson_errors(self.build(m)), "banned text")

    def test_banned_scan_skips_code(self):
        def m(en):
            en["bites"][-1]["check"]["starterCode"] = "# coming soon"
            en["tasks"][-1]["starterCode"] = "# coming soon"
        self.assertEqual(lesson_errors(self.build(m)), [])

    def test_pharmacist_wording(self):
        self.assertEqual(banned_errors("A pharmacist checks batches"), [])
        self.assertTrue(banned_errors("Certified Pharmacist"))

    def test_parsons_mode_required(self):
        L = [{"text": "a", "indent": 0}, {"text": "b", "indent": 0}, {"text": "c", "indent": 0}]
        self.has(check_errors({"type": "parsons", "lines": L}), "mode must be")
        self.assertEqual(check_errors({"type": "parsons", "mode": "steps", "lines": L}), [])

    def test_write_needs_starter_code_string(self):
        c = {"type": "write", "prompt": "p", "expectedOutput": "1", "hints": []}
        self.has(check_errors(c), "starterCode")
        self.assertEqual(check_errors(dict(c, starterCode="")), [])

    def test_bp101t_parsons_must_be_code(self):
        def m(en):
            en["bites"][5]["check"]["mode"] = "steps"
        self.has(lesson_errors(self.build(m)), "parsons must be mode code in BP101T")

    def test_check_errors_basics(self):
        self.assertTrue(check_errors({"type": "spot", "lines": ["a", "b"], "wrong": [0, 0], "why": "x"}))
        self.assertTrue(check_errors({"type": "parsons", "lines": [{"text": "a", "indent": 0}] * 3}))

    def test_non_dict_bite_is_an_error(self):
        def m(en):
            en["bites"][2] = "oops"
        self.has(lesson_errors(self.build(m)), "bite 3 is not an object")

    def test_non_dict_check_is_an_error(self):
        def m(en):
            en["bites"][0]["check"] = "oops"
        self.has(lesson_errors(self.build(m)), "check is not an object")

    def test_non_string_translated_template_is_an_error(self):
        def m(l, t):
            if l == "hi":
                t["bites"][6]["check"]["template"] = 5
        self.has(lesson_errors(self.build(None, m)), "template must be a string")

    def test_bite_needs_id_and_title(self):
        def m(en):
            en["bites"][0]["id"] = ""
            del en["bites"][1]["title"]
        errs = lesson_errors(self.build(m))
        self.has(errs, "bite 1 needs a non-empty string id")
        self.has(errs, "bite 2 needs a non-empty string title")

    def test_translated_options_length_must_match(self):
        def m(l, t):
            if l == "kn":
                t["bites"][0]["check"]["options"] = ["a"]
        self.has(lesson_errors(self.build(None, m)), "options length differs")

    def test_translated_hints_length_must_match(self):
        def m(en):
            en["bites"][-1]["check"]["hints"] = ["h1", "h2"]
            en["bites"][0]["hints"] = ["x", "y"]

        def t(l, tr):
            if l == "hi":
                tr["bites"][-1]["check"]["hints"] = ["h1"]
                tr["bites"][0]["hints"] = ["x"]
        errs = lesson_errors(self.build(m, t))
        self.has(errs, "bite 9 hints length differs")
        self.has(errs, "bite 1 hints length differs")

    def test_whitespace_only_fill_answer_fails(self):
        self.assertTrue(check_errors({"type": "fill", "template": "x = ___", "blanks": [["  "]]}))

    def test_spot_lines_must_be_strings(self):
        self.has(check_errors({"type": "spot", "lines": ["a", 3], "wrong": [0], "why": "x"}), "lines must all be strings")

    def test_string_media_is_an_error(self):
        def m(en):
            en["bites"][1]["media"] = "oops"
        self.has(lesson_errors(self.build(m)), "media is not an object")

    def test_unhashable_id_is_an_error(self):
        def m(en):
            en["bites"][0]["id"] = ["x"]
        self.has(lesson_errors(self.build(m)), "bite 1 needs a non-empty string id")


    # video budget (founder, 2026-12-15): one concept film per lesson, no practice or recap video
    def test_recap_film_rejected_outside_legacy(self):
        lid = self.build(lambda en: add_bite(en, {"id": "r2", "title": "Summary", "film": FILM,
                                                 "media": {"kind": "summary", "ref": "summary"}}), lid_name="1-3")
        self.has(lesson_errors(lid, langs=()), "practice and recap bites have no video")

    def test_recap_clip_rejected_outside_legacy(self):
        lid = self.build(lambda en: add_bite(en, {"id": "r1", "title": "Exam", "clip": {"episode": 1, "from": 0, "to": 0},
                                                 "media": {"kind": "exam", "ref": "exam"}}), lid_name="1-4")
        self.has(lesson_errors(lid, langs=()), "practice and recap bites have no video")

    def test_recap_film_allowed_in_legacy(self):
        lid = self.build(lambda en: add_bite(en, {"id": "r2", "title": "Summary", "film": FILM,
                                                 "media": {"kind": "summary", "ref": "summary"}}), lid_name="1-2")
        self.assertEqual(lesson_errors(lid, langs=()), [])

    def test_one_concept_film_allowed(self):
        lid = self.build(lambda en: add_bite(en, {"id": "c1", "title": "C", "md": "m", "film": FILM}), lid_name="1-4")
        self.assertEqual(lesson_errors(lid, langs=()), [])

    def test_two_concept_films_rejected(self):
        def mut(en):
            add_bite(en, {"id": "c2", "title": "C", "md": "m", "film": FILM})
            add_bite(en, {"id": "c1", "title": "C", "md": "m", "film": FILM})
        self.has(lesson_errors(self.build(mut, lid_name="1-4"), langs=()), "one concept film per lesson, found 2 (c1, c2)")

    def test_film_on_walkthrough_rejected(self):
        lid = self.build(lambda en: add_bite(en, {"id": "w1", "title": "W", "film": FILM,
                                                 "media": {"kind": "walkthrough", "ref": "walkthrough"}}), lid_name="1-4")
        self.has(lesson_errors(lid, langs=()), "bite w1: only one concept bite and error bites may carry a film")

    def test_per_bite_films_allowed_in_1_3(self):
        def mut(en):
            add_bite(en, {"id": "w1", "title": "W", "film": FILM, "media": {"kind": "walkthrough", "ref": "walkthrough"}})
            add_bite(en, {"id": "c2", "title": "C", "md": "m", "film": FILM})
            add_bite(en, {"id": "c1", "title": "C", "md": "m", "film": FILM})
        self.assertEqual(lesson_errors(self.build(mut, lid_name="1-3"), langs=()), [])


    # error-film library: shared clips error bites reuse across lessons
    def write_reg(self, lid, obj_or_text):
        with open(os.path.join(os.path.dirname(lid), "error-films.json"), "w") as f:
            f.write(obj_or_text if isinstance(obj_or_text, str) else json.dumps(obj_or_text))

    def test_error_film_from_library_passes_policy(self):
        lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": LIB}), lid_name="1-4")
        self.write_reg(lid, {"films": [{"id": "name-error", "errors": ["NameError"], "title": "NameError", "film": LIB}]})
        errs = lesson_errors(lid, langs=())
        self.assertFalse(any("error film must come from" in e for e in errs), errs)

    def test_error_film_not_in_library_rejected(self):
        lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": FILM}), lid_name="1-4")
        self.write_reg(lid, {"films": []})
        self.has(lesson_errors(lid, langs=()), "bite e1: an error film must come from error-films.json")

    def test_library_entry_outside_errors_folder_rejected(self):
        lid = self.build(lid_name="1-4")
        self.write_reg(lid, {"films": [{"id": "x", "errors": ["NameError"], "title": "x", "film": FILM}]})
        self.has(lesson_errors(lid, langs=()), "error-films.json: x: mp4 must be under media/bp101t/errors/")

    def test_missing_registry_is_empty(self):
        lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": FILM}), lid_name="1-4")
        self.has(lesson_errors(lid, langs=()), "an error film must come from error-films.json")

    def test_bad_registry_reported(self):
        lid = self.build(lid_name="1-4")
        self.write_reg(lid, "{not json")
        self.has(lesson_errors(lid, langs=()), "error-films.json: cannot read")
        self.write_reg(lid, {"nope": 1})
        self.has(lesson_errors(lid, langs=()), "error-films.json: needs a films list")

    def test_error_film_not_object(self):
        lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": "x.mp4"}), lid_name="1-4")
        errs = lesson_errors(lid, langs=())
        self.has(errs, "film needs an mp4 path")
        self.assertFalse(any("error film must come from" in e for e in errs), errs)

    def test_legacy_error_film_not_checked(self):
        lid = self.build(lambda en: add_bite(en, {"id": "e1", "title": "E", "md": "m", "film": FILM}), lid_name="1-3")
        self.assertEqual(lesson_errors(lid, langs=()), [])


if __name__ == "__main__":
    unittest.main()
