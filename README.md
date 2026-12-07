# Naija Student Calculators

Free, open-source calculators for Nigerian students, in plain Python
with no dependencies. Built for the questions students ask every
admission and exam season on education blogs like Schoolblog, and
written so any blogger, school, or developer can reuse them freely
under the MIT licence.
## Try it in your browser

No Python needed: open the calculators as a web page and use them
right away.

**[Try the Naija Student Calculators in your browser](https://muse.ai/s/naija-student-calculators-xsxf73wwxmdbny/V0SLIrB3pOLqqjWKIgDV01Jy7TrTBQb9rprbjlYXt1w)**

## What it does

- **CGPA calculator** on the Nigerian 5.0 scale, with the degree
  classification (First Class, Second Class Upper / Lower, Third
  Class, Pass).
- **JAMB aggregate helper** using a common method many universities
  publish: UTME score divided by 8 (max 50), plus a Post-UTME
  percentage scaled to 30, plus O-level points. Every weight is in
  the open and the docstrings say plainly to check your university's
  own method, because they differ.
- **WAEC grade points** with a common O-level points table that
  callers can override with their university's table.

## Use it

No install needed beyond Python 3.9 or newer. From a checkout:

```bash
PYTHONPATH=src python examples/example.py
```

Or in your own code:

```python
from naija_student_calculators import calculate_cgpa, classify_cgpa, aggregate_score

cgpa = calculate_cgpa([("A", 3), ("B", 2), ("C", 3)])
print(cgpa, classify_cgpa(cgpa))  # 4.0 Second Class Honours (Upper Division)

print(aggregate_score(320, post_utme_score=80, olevel_points=12))  # 76.0
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Why this exists

Nigerian students search for these three calculations millions of
times a year, and most of what they find is either locked inside a
single blog post, mixed with ads, or gives a number with no formula
and no warning that universities differ. This project puts the
formulas in the open, tested, free for any site or school to embed
or adapt.

## Contributing

Issues and pull requests are welcome. Please keep the library
dependency-free, add a test for any new calculation, and cite the
source for any grading table you add.

## Licence

MIT, see LICENSE. Copyright (c) 2026 Godswill Nzekwe.
