from __future__ import annotations

# Standard library imports
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Suite:
    """The result of one test suite, read from one CI report.

    Attributes:
        name (str): The name of the suite, its report's path without the ``test-report-`` prefix and the suffix.
        report (str): The path of the report, relative to the folder of the reports.
        passed (int): The tests that passed.
        failed (int): The tests that failed or ended in error.
        skipped (int): The tests that were skipped.
        seconds (float): The time the suite took.
        notes (Tuple[str, ...]): What to say about the suite besides its counts.
    """

    name: str
    report: str
    passed: int
    failed: int
    skipped: int
    seconds: float
    notes: Tuple[str, ...]
