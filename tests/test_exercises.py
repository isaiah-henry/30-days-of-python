"""Run the exercises as scripts with sample keyboard input."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_script(path, *answers):
    result = subprocess.run(
        [sys.executable, str(ROOT / path)],
        input="".join(f"{answer}\n" for answer in answers),
        text=True,
        capture_output=True,
        check=True,
        timeout=5,
    )
    return " ".join(result.stdout.split())


class ExerciseTests(unittest.TestCase):
    def test_collection_types(self):
        output = run_script("day_1/collections_practice.py")
        self.assertEqual(output, "<class 'list'> <class 'dict'> <class 'set'> <class 'tuple'>")

    def test_whole_shares_stay_inside_budget(self):
        output = run_script("day_1/day_1_assessment.py")
        self.assertIn("max no shares = 62", output)
        self.assertIn("total loss = £ 496", output)
        self.assertIn("reward to risk ratio = 2.5", output)

    def test_variables(self):
        output = run_script("day_2/variables.py", "France", 30)
        self.assertIn("<class 'int'>", output)
        self.assertTrue(output.endswith("6 5 France 30 True"))

    def test_circle(self):
        for radius, area in [(0, "0.0"), (5, "78.54")]:
            with self.subTest(radius=radius):
                output = run_script("day_2/circle_calculations.py", radius)
                self.assertIn("Circumference: 188.5", output)
                self.assertTrue(output.endswith(f"New area: {area}"))

    def test_checkout_adds_delivery_once(self):
        output = run_script("day_2/practice/shopping_checkout.py", "Book", 4.50, 3, 2)
        self.assertIn("Subtotal: 13.5 Total: 15.5", output)

    def test_weekly_results(self):
        output = run_script("day_2/practice/pnl_list.py")
        self.assertIn("Total Weekly PnL: 25500", output)
        self.assertIn("Average Daily PnL: 5100.0", output)
        self.assertIn("Lowest Daily PnL: -6200", output)

    def test_pass_boundary_uses_unrounded_average(self):
        for score, expected in [(70, "Pass"), (69.99, "Fail")]:
            with self.subTest(score=score):
                output = run_script("day_2/practice/exam_scores.py", 70, 70, score)
                self.assertTrue(output.endswith(expected), output)
