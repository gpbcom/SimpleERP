from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import ClassVar, Dict, List, Sequence, Union


@dataclass(frozen=True)
class Issue:
    """One problem ``qa validate`` found.

    Attributes:
        check (str): The check that found it, such as ``schemas``.
        file (str): The file, relative to the QA root.
        location (str): Where in the file: a JSON path (``$.needs[0].sources``), or ``line <n>``.
        message (str): What is wrong.
    """

    check: str
    file: str
    location: str
    message: str

    def __str__(self) -> str:
        """Return the issue as ``<file>:<location>: <message> [<check>]``."""
        return f"{self.file}:{self.location}: {self.message} [{self.check}]"


@dataclass
class CheckReport:
    """What one check looked at and what it found.

    Attributes:
        check (str): The check's name.
        issues (List[Issue]): The problems found.
        counts (Dict[str, int]): What was checked, by kind, such as ``{"examples": 7}``.
    """

    check: str
    issues: List[Issue] = field(default_factory=list)
    counts: Dict[str, int] = field(default_factory=dict)

    def add(self, file: Union[str, Path], location: str, message: str) -> None:
        """Record one problem.

        Args:
            file (Union[str, Path]): The file, relative to the QA root.
            location (str): Where in the file.
            message (str): What is wrong.
        """
        self.issues.append(Issue(self.check, Path(file).as_posix(), location, message))

    def count(self, kind: str, number: int = 1) -> None:
        """Count what was checked.

        Args:
            kind (str): What was checked, such as ``examples``.
            number (int): How many.
        """
        self.counts[kind] = self.counts.get(kind, 0) + number


class Check(ABC):
    """One check of ``qa validate``: the extension point later tickets add their checks to.

    Attributes:
        name (str): The check's name, shown with each issue.
        root (Path): The QA root.
    """

    name: ClassVar[str] = "check"

    def __init__(self, root: Path) -> None:
        """Create the check of one QA root.

        Args:
            root (Path): The QA root.
        """
        self.root = root

    def relative(self, path: Path) -> str:
        """Return a path relative to the QA root, for the reports.

        Args:
            path (Path): A path under the QA root.

        Returns:
            str: The relative path, or the path itself when it is not under the root.
        """
        try:
            return path.resolve().relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return path.as_posix()

    @abstractmethod
    def run(self) -> CheckReport:
        """Run the check.

        Returns:
            CheckReport: What it checked and found.
        """


def json_path(parts: Sequence[Union[str, int]]) -> str:
    """Return a JSON path, ``$.needs[0].sources``, from the keys and indexes leading to a value.

    Args:
        parts (Sequence[Union[str, int]]): The keys and list indexes, from the root.

    Returns:
        str: The JSON path.
    """
    path = "$"
    for part in parts:
        path += f"[{part}]" if isinstance(part, int) else f".{part}"
    return path
