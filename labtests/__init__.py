"""lab-tests-over-time: a timeline viewer for common laboratory blood tests.

NOTE: This package is a *visualization aide*, not a diagnostic tool. Typical
reference ranges shown in charts and PDFs are informational only and vary by
laboratory, method, age, and sex. All clinical decisions require a licensed
practitioner's review.
"""
__version__ = "0.1.0"

from labtests.model import Analyte, RefRange  # noqa: F401
