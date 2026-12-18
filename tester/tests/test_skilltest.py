import random
import sys
import unittest

import skilltest as st


def row(plain, skill, long_=0, vp=None, vl=None):
    return {"id": "x", "points": {"plain": plain, "skill": skill, "long": long_},
            "words": {"plain": 10, "skill": 100, "long": 100}, "judge_vs_plain": vp, "judge_vs_long": vl}


class SignTest(unittest.TestCase):
    def test_values(self):
        self.assertEqual(st.sign_p(0, 4), 0.125)
        self.assertEqual(st.sign_p(1, 1), 1.0)
        self.assertEqual(st.sign_p(0, 0), 1.0)


class Top3Test(unittest.TestCase):
    def test_takes_text_after_marker(self):
        self.assertTrue(st.top3("blah\n### TOP 3\n1. a").startswith("TOP 3"))

    def test_falls_back_to_tail(self):
        self.assertEqual(st.top3("x" * 2000), "x" * 1200)


class VerdictTest(unittest.TestCase):
    def test_helps(self):
        s = st.summarize([row(0, 3, vp=True) for _ in range(4)])
        self.assertIn("VERDICT: HELPS", s)

    def test_looks_helpful_only(self):
        s = st.summarize([row(2, 2, vp=True, vl=False) for _ in range(4)])
        self.assertIn("VERDICT: LOOKS HELPFUL ONLY", s)
        self.assertIn("may be length", s)

    def test_no_effect(self):
        s = st.summarize([row(2, 2, vp=None, vl=None) for _ in range(4)])
        self.assertIn("VERDICT: NO EFFECT FOUND", s)


class JudgeRoutingTest(unittest.TestCase):
    def test_separate_judge_gets_only_judge_prompts(self):
        def answers(p):
            return "text\n### TOP 3\n1. x"
        judged = []

        def judge(p):
            judged.append(p)
            return '{"A":1,"B":0,"C":0}' if "Answer only as JSON" in p else "A"
        st.run_case({"id": "t", "plan": "p", "cause": "c"}, "SKILL", answers, random.Random(0), judge)
        self.assertEqual(len(judged), 5)  # 1 truth check + 2 judge comparisons x 2 orders


class CmdAskTest(unittest.TestCase):
    def test_round_trip_through_a_command(self):
        ask = st.cmd_ask(f'"{sys.executable}" -c "import sys; print(sys.stdin.read().upper())"')
        self.assertEqual(ask("hello"), "HELLO")

    def test_failing_command_exits(self):
        ask = st.cmd_ask(f'"{sys.executable}" -c "import sys; sys.exit(3)"')
        with self.assertRaises(SystemExit):
            ask("x")


class SelfTest(unittest.TestCase):
    def test_selftest_runs(self):
        st.selftest()

    def test_public_cases_ship(self):
        self.assertTrue(st.PUBLIC_CASES.exists())


if __name__ == "__main__":
    unittest.main()
