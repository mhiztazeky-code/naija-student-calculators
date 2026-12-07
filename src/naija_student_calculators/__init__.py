"""Free calculators for Nigerian students.

Dependency-free tools for the calculations Nigerian students
actually ask about every admission and exam season:

- CGPA on the Nigerian 5.0 scale, with degree classification
- A common JAMB / Post-UTME aggregate method, with configurable weights
- WAEC grade points, with a configurable points table

Built by Godswill Nzekwe (Schoolblog) and released under the MIT licence.
"""

from .core import (
    GRADE_POINTS_5,
    calculate_cgpa,
    classify_cgpa,
    jamb_component,
    aggregate_score,
    waec_points,
    total_waec_points,
)

__all__ = [
    "GRADE_POINTS_5",
    "calculate_cgpa",
    "classify_cgpa",
    "jamb_component",
    "aggregate_score",
    "waec_points",
    "total_waec_points",
]

__version__ = "0.1.0"
