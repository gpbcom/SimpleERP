from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

from tests.conventions.helpers import ENTITY_NAMED_FILES, SKIPPED_FOLDERS, package_folders


class LayerNameScanner:
    """The file-name rule of the product packages: a file names its entity, never its layer or kind (D579).

    A file whose name ends in ``_service``, ``_repository``, ``_store``, ``_response`` or ``_request`` is reported,
    unless it is a key of the listed files, whose entity itself ends so. Only the ``src/`` and ``tests/`` folders of
    the packages found through ``package_folders`` are read. Each rule returns its offenders as texts, sorted, so that
    a test asserts the list is empty.

    Attributes:
        SUFFIXES (Tuple[str, ...]): The endings a file name must not have.
        SOURCE_FOLDERS (Tuple[str, ...]): The folders of a package that are read.
        root (Path): The repository tree read.
        listed (Dict[str, str]): The files allowed to end so, by path relative to the root, with their entity.
    """

    SUFFIXES: ClassVar[Tuple[str, ...]] = ("_service", "_repository", "_store", "_response", "_request")
    SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ("src", "tests")

    def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None:
        self.root = root
        self.listed = dict(ENTITY_NAMED_FILES) if listed is None else listed

    ############################
    # Internal Helpers Methods #
    ############################

    def _files(self) -> List[str]:
        """Return the POSIX paths, relative to the root, of the Python files of the packages' source and tests."""
        found: List[str] = []
        for package in package_folders(self.root):
            for name in self.SOURCE_FOLDERS:
                folder = package / name
                if not folder.is_dir():
                    continue
                for path in folder.rglob("*.py"):
                    relative = path.relative_to(self.root)
                    if not SKIPPED_FOLDERS.intersection(relative.parts):
                        found.append(relative.as_posix())
        return sorted(set(found))

    def _suffix(self, relative: str) -> Optional[str]:
        """Return the forbidden ending of a file name, or None when it has none."""
        stem = relative.rsplit("/", 1)[-1][: -len(".py")]
        return next((suffix for suffix in self.SUFFIXES if stem.endswith(suffix)), None)

    ############################
    # Publicly Exposed Methods #
    ############################

    def layer_named_files(self) -> List[str]:
        """Return the files named after their layer or kind, and not listed."""
        offenders: List[str] = []
        for relative in self._files():
            suffix = self._suffix(relative)
            if suffix is not None and relative not in self.listed:
                offenders.append(f"{relative} ends in {suffix}")
        return sorted(offenders)

    def listed_paths_missing(self) -> List[str]:
        """Return the listed paths that name no file under the root."""
        return sorted(
            f"{path} ({entity}) names no file"
            for path, entity in self.listed.items()
            if not (self.root / path).is_file()
        )
