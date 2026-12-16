import json
import unittest

from prompt import CASES, material, observe_exporter, prompt


class EvaluationTest(unittest.TestCase):
    def test_prompts_do_not_include_rubric(self):
        self.assertEqual(len(CASES), 9)
        for name, case in CASES.items():
            self.assertEqual(len(case["rubric"]), 6)
            text = prompt(name)
            self.assertIn(case["prompt"], text)
            self.assertTrue(all(line not in text for line in case["rubric"]))
            self.assertTrue(text.endswith(material(name)))

    def test_exit_and_file_are_separate_observations(self):
        good, bad = json.loads(observe_exporter())
        self.assertEqual(good["csv_after"][1], ["1", "甲,乙"])
        self.assertEqual(bad["exit"], 0)
        self.assertEqual(bad["csv_after"], [])
        self.assertIn("导出失败", bad["stderr"])
