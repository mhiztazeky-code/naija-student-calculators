import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from naija_student_calculators import (
    calculate_cgpa,
    classify_cgpa,
    jamb_component,
    aggregate_score,
    waec_points,
    total_waec_points,
)


class TestCGPA(unittest.TestCase):
    def test_all_a(self):
        self.assertEqual(calculate_cgpa([("A", 3), ("A", 2)]), 5.0)

    def test_mixed(self):
        # (5*3 + 4*2 + 3*3) / 8 = 32/8 = 4.0
        self.assertEqual(calculate_cgpa([("A", 3), ("B", 2), ("C", 3)]), 4.0)

    def test_lowercase_and_bad_grade(self):
        self.assertEqual(calculate_cgpa([("a", 1)]), 5.0)
        with self.assertRaises(ValueError):
            calculate_cgpa([("Z", 3)])
        with self.assertRaises(ValueError):
            calculate_cgpa([])

    def test_classification(self):
        self.assertEqual(classify_cgpa(4.5), "First Class Honours")
        self.assertIn("Upper", classify_cgpa(3.5))
        self.assertIn("Lower", classify_cgpa(2.4))
        self.assertEqual(classify_cgpa(1.2), "Pass")


class TestAggregate(unittest.TestCase):
    def test_jamb_component(self):
        self.assertEqual(jamb_component(320), 40.0)
        self.assertEqual(jamb_component(400), 50.0)
        with self.assertRaises(ValueError):
            jamb_component(401)

    def test_aggregate(self):
        # 320/8 = 40, post-utme 80% * 0.30 = 24, olevel 12 -> 76.0
        self.assertEqual(aggregate_score(320, 80, 12), 76.0)
        self.assertEqual(aggregate_score(240), 30.0)


class TestWAEC(unittest.TestCase):
    def test_points(self):
        self.assertEqual(waec_points("A1"), 6)
        self.assertEqual(waec_points("c6"), 1)
        self.assertEqual(total_waec_points(["A1", "B2", "B3", "C4", "C5"]), 20)

    def test_custom_table(self):
        self.assertEqual(waec_points("A1", table={"A1": 10}), 10)


if __name__ == "__main__":
    unittest.main()
