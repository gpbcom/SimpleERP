from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import NamedTuple


class ReleaseSummary(NamedTuple):
    """What writing a release produced.

    Attributes:
        version (str): The version released, ``x.y.z``.
        changes (int): The commits listed in the changelog.
        tickets (int): The tickets delivered.
        suites (int): The test suites reported.
        folder (Path): The folder of the release notes, ``docs/releases/v<version>``.
    """

    version: str
    changes: int
    tickets: int
    suites: int
    folder: Path
