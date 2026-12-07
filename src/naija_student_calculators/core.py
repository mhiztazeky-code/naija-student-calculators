"""Core calculations. No dependencies, Python 3.9+.

Every formula here is documented, and every configurable table can be
overridden by the caller, because Nigerian universities do not all use
the exact same aggregate or O-level points method. This library gives
the common method, clearly labelled, never presented as an official
result for a specific university.
"""

# Nigerian 5.0 grading scale used by most Nigerian universities.
GRADE_POINTS_5 = {"A": 5, "B": 4, "C": 3, "D": 2, "E": 1, "F": 0}

# One common O-level points table. Some universities differ, so callers
# can pass their own table to waec_points / total_waec_points.
DEFAULT_WAEC_POINTS = {
    "A1": 6, "B2": 5, "B3": 4, "C4": 3, "C5": 2, "C6": 1,
    "D7": 0, "E8": 0, "F9": 0,
}


def calculate_cgpa(courses):
    """Return the CGPA (0.0 to 5.0, 2 decimal places).

    courses: an iterable of (grade_letter, credit_units) pairs, for
    example [("A", 3), ("B", 2), ("C", 3)].
    Raises ValueError on an unknown grade, non-positive units, or an
    empty course list.
    """
    courses = list(courses)
    if not courses:
        raise ValueError("at least one course is required")
    total_points = 0.0
    total_units = 0.0
    for grade, units in courses:
        key = str(grade).strip().upper()
        if key not in GRADE_POINTS_5:
            raise ValueError(f"unknown grade: {grade!r}")
        if units <= 0:
            raise ValueError("credit units must be positive")
        total_points += GRADE_POINTS_5[key] * units
        total_units += units
    return round(total_points / total_units, 2)


def classify_cgpa(cgpa):
    """Return the Nigerian degree class for a CGPA on the 5.0 scale."""
    if not 0.0 <= cgpa <= 5.0:
        raise ValueError("cgpa must be between 0.0 and 5.0")
    if cgpa >= 4.50:
        return "First Class Honours"
    if cgpa >= 3.50:
        return "Second Class Honours (Upper Division)"
    if cgpa >= 2.40:
        return "Second Class Honours (Lower Division)"
    if cgpa >= 1.50:
        return "Third Class Honours"
    if cgpa >= 1.00:
        return "Pass"
    return "Fail"


def jamb_component(jamb_score):
    """Return the JAMB part of a common aggregate method.

    Many universities scale the UTME score (out of 400) down to 50
    marks by dividing by 8. This is that component only.
    """
    if not 0 <= jamb_score <= 400:
        raise ValueError("jamb_score must be between 0 and 400")
    return round(jamb_score / 8, 2)


def aggregate_score(jamb_score, post_utme_score=None, olevel_points=None):
    """Return a total aggregate using the common method.

    aggregate = jamb_score / 8  (max 50)
              + post_utme_score scaled to its share, if given
              + olevel_points, if given

    post_utme_score is a percentage (0 to 100) and is scaled to a
    maximum of 30 marks, a weighting many universities use. Always
    check your chosen university's own published method; this is an
    estimate helper, not an official admission decision.
    """
    total = jamb_component(jamb_score)
    if post_utme_score is not None:
        if not 0 <= post_utme_score <= 100:
            raise ValueError("post_utme_score must be between 0 and 100")
        total += round(post_utme_score * 0.30, 2)
    if olevel_points is not None:
        if olevel_points < 0:
            raise ValueError("olevel_points cannot be negative")
        total += olevel_points
    return round(total, 2)


def waec_points(grade, table=None):
    """Return the points for one WAEC grade, e.g. waec_points("A1") -> 6."""
    table = table or DEFAULT_WAEC_POINTS
    key = str(grade).strip().upper()
    if key not in table:
        raise ValueError(f"unknown WAEC grade: {grade!r}")
    return table[key]


def total_waec_points(grades, table=None):
    """Return the total points for an iterable of WAEC grades.

    Most admission calculations use your best five relevant subjects,
    so pass exactly the subjects your university counts.
    """
    grades = list(grades)
    if not grades:
        raise ValueError("at least one grade is required")
    return sum(waec_points(g, table=table) for g in grades)
