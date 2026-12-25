import copy, unittest
from tools.pathway.balance_answers import balance, balance_quiz


def bites(n, opts=("w", "x", "y", "z"), answer=1):
    return [{"id": f"c{i}", "check": {"type": "mcq", "q": f"Q{i}", "options": list(opts), "answer": answer, "why": "."}}
            for i in range(n)]


class BalanceTest(unittest.TestCase):
    def test_spreads_the_right_answers(self):
        for lid in ("1-1", "3-4", "4-6"):
            b = bites(7)
            balance(b, lid)
            pos = [x["check"]["answer"] for x in b]
            self.assertLessEqual(max(pos.count(i) for i in range(4)), 2, pos)
            self.assertTrue(all(p != q for p, q in zip(pos, pos[1:])), pos)

    def test_keeps_the_same_options_and_right_answer(self):
        b = bites(7)
        balance(b, "3-4")
        for x in b:
            c = x["check"]
            self.assertEqual(sorted(c["options"]), ["w", "x", "y", "z"])
            self.assertEqual(c["options"][c["answer"]], "x")

    def test_same_result_every_time(self):
        a, b = bites(7), bites(7)
        balance(a, "3-4")
        balance(b, "3-4")
        balance(b, "3-4")
        self.assertEqual(a, b)

    def test_leaves_both_and_neither_in_place(self):
        b = bites(6) + bites(1, ("April", "March", "Both", "Neither: an error"))
        before = copy.deepcopy(b[-1])
        balance(b, "4-2")
        self.assertEqual(b[-1], before)

    def test_leaves_options_that_are_letters_in_place(self):
        b = bites(6) + bites(1, ("A", "B", "A and B", "Nothing"), 0)
        before = copy.deepcopy(b[-1])
        balance(b, "2-1")
        self.assertEqual(b[-1], before)

    def test_leaves_other_checks_alone(self):
        b = [{"id": "w1", "check": {"type": "parsons", "lines": []}}, {"id": "r1"}] + bites(5)
        before = copy.deepcopy(b[:2])
        balance(b, "1-1")
        self.assertEqual(b[:2], before)

    def test_quiz_keeps_questions_whose_options_are_translated(self):
        quiz = [b["check"] for b in bites(5)]
        before = copy.deepcopy(quiz)
        hi = [{"q": "x"}, {"options": list("abcd")}, {}, {"options": list("abcd")}, {"options": list("abcd")}]
        balance_quiz(quiz, [hi, [{}] * 5], "1-1")
        self.assertEqual([quiz[i] for i in (1, 3, 4)], [before[i] for i in (1, 3, 4)])
        self.assertTrue({quiz[0]["answer"], quiz[2]["answer"]}.isdisjoint({1}))
        for q in quiz:
            self.assertEqual(q["options"][q["answer"]], "x")


if __name__ == "__main__":
    unittest.main()
