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
        output = run_script("data_types/collections_practice.py")
        self.assertEqual(output, "<class 'list'> <class 'dict'> <class 'set'> <class 'tuple'>")

    def test_whole_shares_stay_inside_budget(self):
        output = run_script("data_types/position_sizing.py")
        self.assertIn("max no shares = 62", output)
        self.assertIn("total loss = £ 496", output)
        self.assertIn("reward to risk ratio = 2.5", output)

    def test_variables(self):
        output = run_script("variables/variables.py", "France", 30)
        self.assertIn("<class 'int'>", output)
        self.assertTrue(output.endswith("6 5 France 30 True"))

    def test_circle(self):
        for radius, area in [(0, "0.0"), (5, "78.54")]:
            with self.subTest(radius=radius):
                output = run_script("variables/circle_calculations.py", radius)
                self.assertIn("Circumference: 188.5", output)
                self.assertTrue(output.endswith(f"New area: {area}"))

    def test_checkout_adds_delivery_once(self):
        output = run_script("variables/practice/shopping_checkout.py", "Book", 4.50, 3, 2)
        self.assertIn("Subtotal: 13.5 Total: 15.5", output)

    def test_weekly_results(self):
        output = run_script("variables/practice/pnl_list.py")
        self.assertIn("Total Weekly PnL: 25500", output)
        self.assertIn("Average Daily PnL: 5100.0", output)
        self.assertIn("Lowest Daily PnL: -6200", output)

    def test_pass_boundary_uses_unrounded_average(self):
        for score, expected in [(70, "Pass"), (69.99, "Fail")]:
            with self.subTest(score=score):
                output = run_script("variables/practice/exam_scores.py", 70, 70, score)
                self.assertTrue(output.endswith(expected), output)


class OperatorTests(unittest.TestCase):
    def test_numeric_types(self):
        output = run_script("operators/numeric_types.py", 30, 1.75)
        self.assertIn("30 <class 'int'> 1.75 <class 'float'> 2j <class 'complex'>", output)

    def test_geometry(self):
        output = run_script("operators/geometry.py", 3, 4, 3, 4, 5, 2.5, 4, 2)
        self.assertIn("Triangle area: 6.0 Triangle perimeter: 12.0", output)
        self.assertIn("Rectangle area: 10.0 Rectangle perimeter: 13.0", output)
        self.assertIn("Circle area: 12.56 Circle circumference: 12.56", output)

    def test_lines_and_quadratic_root(self):
        output = run_script("operators/lines_and_quadratics.py", -3)
        self.assertIn("Y intercept: -2 X intercept: 1 Slope: 2", output)
        self.assertIn("Euclidean distance: 8.94 New slope: 2.0", output)
        self.assertTrue(output.endswith("False Value of x: 0.0"), output)

    def test_string_membership(self):
        self.assertEqual(run_script("operators/string_membership.py"), "False True True")

    def test_conversions_and_parity(self):
        for number, result in [(-3, "False"), (0, "True"), (4, "True")]:
            with self.subTest(number=number):
                output = run_script("operators/conversions_and_parity.py", number)
                self.assertIn("False 6 <class 'int'> 6.0 <class 'float'> 6.0 <class 'str'>", output)
                self.assertTrue(output.endswith(f"integer: {result}"), output)

    def test_integer_string_conversion_error(self):
        output = run_script("operators/division_and_equality.py")
        self.assertIn("Exercise 18: True Exercise 19: False Exercise 20: ValueError", output)

    def test_earnings_seconds_and_powers(self):
        output = run_script("operators/earnings_time_and_powers.py", 35, 12, 2)
        self.assertIn("Weekly earnings: 420", output)
        self.assertIn("Seconds lived: 63072000", output)
        self.assertTrue(output.endswith("1 1 1 1 1 2 1 2 4 8 3 1 3 9 27 4 1 4 16 64 5 1 5 25 125"))
