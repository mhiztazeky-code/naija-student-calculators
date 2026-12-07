import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from naija_student_calculators import (
    calculate_cgpa, classify_cgpa, aggregate_score, total_waec_points,
)

courses = [("A", 3), ("B", 2), ("C", 3), ("A", 2), ("B", 3)]
cgpa = calculate_cgpa(courses)
print(f"CGPA: {cgpa} ({classify_cgpa(cgpa)})")
print(f"WAEC points (A1, B2, B3, C4, C5): {total_waec_points(['A1', 'B2', 'B3', 'C4', 'C5'])}")
print(f"Aggregate (JAMB 320, Post-UTME 80%, O-level 12): {aggregate_score(320, 80, 12)}")
