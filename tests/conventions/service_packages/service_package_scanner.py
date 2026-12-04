from __future__ import annotations

from pathlib import Path
from typing import ClassVar, FrozenSet, List

from tests.conventions.helpers import service_source_folders


class ServicePackageScanner:
    """The D581 rule that a service package holds only its layers and utils, read from one repository tree.

    Attributes:
        LAYERS (FrozenSet[str]): The folders a service package may hold.
        IGNORED (FrozenSet[str]): The folders left out of the check.
        UTILS (str): The folder of the helpers, which holds sub-folders only.
        root (Path): The repository tree read.

    Notes:
        - Services are found by their ``Dockerfile``, so a new service needs no change.
        - Each rule returns its offenders as posix paths relative to the root, sorted.
    """

    LAYERS: ClassVar[FrozenSet[str]] = frozenset({"api", "service", "storage", "utils"})
    IGNORED: ClassVar[FrozenSet[str]] = frozenset({"__pycache__"})
    UTILS: ClassVar[str] = "utils"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _packages(self) -> List[Path]:
        """Return every service package, a folder of a service's ``src/`` that holds an ``__init__.py``."""
        packages: List[Path] = []
        for source in service_source_folders(self.root):
            packages.extend(
                folder for folder in sorted(source.iterdir()) if folder.is_dir() and (folder / "__init__.py").is_file()
            )
        return packages

    def _relative(self, path: Path) -> str:
        """Return a path relative to the root, in posix form."""
        return path.relative_to(self.root).as_posix()

    ############################
    # Publicly Exposed Methods #
    ############################

    def extra_folders(self) -> List[str]:
        """Return each folder of a service package that is not a layer, nor ignored, nor hidden."""
        found: List[str] = []
        for package in self._packages():
            found.extend(
                self._relative(folder)
                for folder in package.iterdir()
                if folder.is_dir()
                and folder.name not in self.LAYERS
                and folder.name not in self.IGNORED
                and not folder.name.startswith(".")
            )
        return sorted(found)

    def loose_utils_files(self) -> List[str]:
        """Return each file directly in a service package's ``utils/`` folder other than ``__init__.py``."""
        found: List[str] = []
        for package in self._packages():
            utils = package / self.UTILS
            if utils.is_dir():
                found.extend(
                    self._relative(path) for path in utils.iterdir() if path.is_file() and path.name != "__init__.py"
                )
        return sorted(found)
