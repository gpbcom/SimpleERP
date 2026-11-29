from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.python_packages import PythonPackages


class FailingFiles:
    """The routing of a failed check to the ticket's files its output names, so that the right task fixes it.

    Attributes:
        FAILING_FILES_MAX (int): The most files one failure goes to.
        HIT_LINES_MAX (int): The most output lines kept for one file.
        LIST_LINE_FILES (int): The most changed files a line may name and still be a failure, not a list.
        PRINTED_PATH (re.Pattern[str]): A path of at least two components, as a tool prints it.
        IMAGE_TESTS (str): The folder of a package's image tests.
        logger (Logger): Logger instance.

    Notes:
        A tool reports the file it fails on (``backend/services/sales/tests/service/test_x.py:27:18``), which is rarely
        the first file it was given (L-32).
    """

    FAILING_FILES_MAX: ClassVar[int] = 10
    HIT_LINES_MAX: ClassVar[int] = 12
    LIST_LINE_FILES: ClassVar[int] = 2
    PRINTED_PATH: ClassVar[re.Pattern[str]] = re.compile(r"[\w.\-]+(?:/[\w.\-]+)+")
    IMAGE_TESTS: ClassVar[str] = "/tests/image/"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the routing.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def names_file(self, line: str, name: str) -> bool:
        """Tell whether an output line names a changed file (L-34 d).

        Args:
            line (str): A line of the output.
            name (str): A changed file.

        Returns:
            bool: True when the line holds the whole path, or a path printed from a package root that the changed
            file's path ends with (``src/app.ts`` names ``frontend/backoffice/src/app.ts``).
        """
        if name in line:
            return True
        return any(name.endswith("/" + printed) for printed in self.PRINTED_PATH.findall(line))

    def failing_files(self, out: str, changed: List[str]) -> List[Tuple[str, str]]:
        """Return the ticket's files a failed check's output names, each with the output lines that name it (L-32).

        Args:
            out (str): The output of the check.
            changed (List[str]): The files the ticket changed.

        Returns:
            List[Tuple[str, str]]: Each file named, in the order of ``changed``, with its lines.

        Notes:
            A line naming many of the ticket's files is a list (an echoed command, a list of files checked), not a
            failure.
        """
        lines = [
            line
            for line in out.splitlines()
            if sum(self.names_file(line, name) for name in changed) <= self.LIST_LINE_FILES
        ]
        found: List[Tuple[str, str]] = []
        for name in sorted(changed, key=len, reverse=True):
            hits = [line for line in lines if self.names_file(line, name)]
            if hits and not any(name in other for other, _ in found):
                found.append((name, "\n".join(hits[: self.HIT_LINES_MAX])))
        order = {name: index for index, name in enumerate(changed)}
        return sorted(found, key=lambda pair: order.get(pair[0], 0))[: self.FAILING_FILES_MAX]

    def image_test_dockerfiles(self, out: str, files: List[str], root: Path) -> List[str]:
        """Return the Dockerfile of each package whose image tests (``<package>/tests/image/``) a failed check names.

        Args:
            out (str): The output of the check.
            files (List[str]): The files the failure goes to.
            root (Path): The tree the check ran in.

        Returns:
            List[str]: The Dockerfiles.

        Notes:
            An image test builds the package's image and starts it: when it fails, the cause is as often the
            ``Dockerfile`` as the test (T0.14: the service crashed in its container, and the fix rounds went to the
            test only). The failure goes to the owners of both. The paths are those of the failure and those the output
            prints, absolute ones included (a traceback in the clean tree).
        """
        printed = ["/" + path for path in [*files, *self.PRINTED_PATH.findall(out)] if self.IMAGE_TESTS in "/" + path]
        found = []
        for pattern in PythonPackages.PACKAGE_GLOBS:
            for folder in sorted(root.glob(pattern)):
                package = str(folder.relative_to(root))
                if (folder / "Dockerfile").is_file() and any(
                    f"/{package}{self.IMAGE_TESTS}" in path for path in printed
                ):
                    found.append(f"{package}/Dockerfile")
        self.logger.debug("%d Dockerfiles share the failure of an image test.", len(found))
        return found
