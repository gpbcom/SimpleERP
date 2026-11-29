#!/usr/bin/env python3
from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path
from typing import List, Set

sys.path[:0] = [str(Path(__file__).resolve().parents[1])]  # .claude/scripts, where the package erp_harness is

# First-party imports
from erp_harness.github.branches.branch_classifier import BranchClassifier  # noqa: E402
from erp_harness.github.branches.branch_cleaner import BranchCleaner  # noqa: E402
from erp_harness.github.branches.branch_printer import BranchPrinter  # noqa: E402
from erp_harness.github.branches.models.branch_verdict import BranchVerdict  # noqa: E402

Verdict = BranchVerdict


def classify(main: Path, ref: str, done: Set[str], open_ids: Set[str]) -> List[BranchVerdict]:
    """Return the verdict of every local branch, every branch on GitHub and every leftover ticket folder."""
    return BranchClassifier().classify(main, ref, done, open_ids)


def clean(main: Path, verdicts: List[BranchVerdict], dry_run: bool) -> List[BranchVerdict]:
    """Delete every merged, integrated or superseded branch and folder, after a backup; return what was deleted."""
    return BranchCleaner().clean(main, verdicts, dry_run)


def show(verdicts: List[BranchVerdict], ref: str) -> None:
    """Print one line per branch, with its icon and what to do."""
    BranchPrinter().show(verdicts, ref)
