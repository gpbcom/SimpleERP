from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import ClassVar, List

# First-party imports
from tests.conventions.helpers import source_folders


class TypeMarkerScanner:
    """The rule that every Python package of the repository ships a ``py.typed`` marker, read from one tree.

    Attributes:
        MARKER (str): The file name of the PEP 561 marker.
        INIT (str): The file that makes a folder of ``src/`` an import package.
        root (Path): The repository tree read.

    Notes:
        - **Without the marker, mypy run on another package alone reads this one as untyped**: a class it defines
          becomes ``Any``, so a ``TypedDict`` that extends it fails, as CI's per-package mypy found on T1.76.
        - A package is a folder of a ``src/`` folder holding an ``__init__.py``; packages are found by
          ``source_folders``, so a new package needs no change here.
    """

    MARKER: ClassVar[str] = "py.typed"
    INIT: ClassVar[str] = "__init__.py"

    def __init__(self, root: Path) -> None:
        """Keep the repository tree to read.

        Args:
            root (Path): The repository tree read.
        """
        self.root = root

    ############################
    # Publicly Exposed Methods #
    ############################

    def unmarked_packages(self) -> List[str]:
        """Return every import package of a ``src/`` folder that has no ``py.typed`` marker.

        Returns:
            List[str]: The package folders without the marker, as posix paths relative to the root, sorted.
        """
        found: List[str] = []
        for source in source_folders(self.root):
            found.extend(
                folder.relative_to(self.root).as_posix()
                for folder in source.iterdir()
                if folder.is_dir() and (folder / self.INIT).is_file() and not (folder / self.MARKER).is_file()
            )
        return sorted(found)
