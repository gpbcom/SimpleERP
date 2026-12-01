from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import PurePosixPath
from typing import ClassVar, Optional, Tuple


class DottedNames:
    """Give the dotted module name of a repository path, and the package root that holds it.

    Attributes:
        MARKERS (Tuple[str, ...]): The folder names under which Python code is rooted.
        logger (Logger): Logger instance.

    Notes:
        - The first ``src`` or ``tests`` folder of the path marks the root: modules under ``src`` are named from
          the folder below it, and modules under ``tests`` from ``tests`` itself.
    """

    MARKERS: ClassVar[Tuple[str, ...]] = ("src", "tests")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the helper.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _marker(self, path: str) -> Optional[int]:
        """Find the index of the first ``src`` or ``tests`` part of a path.

        Args:
            path (str): A repository-relative POSIX path.

        Returns:
            Optional[int]: The index, or ``None`` when no part is a marker.
        """
        for index, part in enumerate(PurePosixPath(path).parts):
            if part in self.MARKERS:
                return index
        return None

    ############################
    # Publicly Exposed Methods #
    ############################

    def module_of(self, path: str) -> Optional[str]:
        """Name the module or package a path holds.

        Args:
            path (str): A repository-relative POSIX path.

        Returns:
            Optional[str]: The dotted name, or ``None`` for a path under no ``src/`` or ``tests/``.
        """
        index = self._marker(path)
        pure = PurePosixPath(path)
        if index is None or pure.suffix not in ("", ".py"):
            self.logger.debug("%s is under no src or tests folder.", path)
            return None
        parts = list(pure.parts)
        if pure.suffix == ".py":
            parts[-1] = pure.stem
        if parts[-1] == "__init__":
            parts.pop()
        start = index + 1 if parts[index] == "src" else index
        if start >= len(parts):
            return None
        return ".".join(parts[start:])

    def package_root_of(self, path: str) -> Optional[str]:
        """Find the folder that holds the ``src/`` or ``tests/`` of a path.

        Args:
            path (str): A repository-relative POSIX path.

        Returns:
            Optional[str]: The folder, ``""`` for the repository's own ``tests/``, ``None`` for any other path.
        """
        index = self._marker(path)
        if index is None or self.module_of(path) is None:
            return None
        return "/".join(PurePosixPath(path).parts[:index])
