from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Pattern, Set, Tuple

from tests.conventions.helpers import (
    DOMAIN_AREAS,
    NO_ENTITY_FOLDERS,
    SKIPPED_FOLDERS,
    is_storage_internals,
    package_folders,
)


class EntityFolderScanner:
    """The one-folder-per-entity rule of D580, read from every package of one repository tree.

    Below each layer folder (below each kind folder of ``erp_models``), a folder is named after one entity and holds
    only that entity's files. Each rule returns its offenders as texts, sorted, so that a test asserts the list is
    empty.

    Attributes:
        LAYERS (FrozenSet[str]): The layer folders of a package.
        SHARED_MODELS (str): The folder of the shared models package, whose kind folders play the layers.
        VERSION (Pattern[str]): The version folder of the API layer, which is no entity.
        EXEMPT_FILES (FrozenSet[str]): The file names that belong to any entity folder.
        TEST_PREFIX (str): The start of a test file's name, left out before the entity is compared.
        SCHEMA_FOLDER (str): The kind folder of ``erp_models`` that holds the request and response schemas.
        SCHEMA_KINDS (FrozenSet[str]): The folders below ``schema`` that are kinds, so the entity is the folder below.
        STRUCTURAL_FOLDERS (FrozenSet[str]): The folders below an area that are no entity, and hold their own files.
        root (Path): The repository tree read.
        areas (Dict[str, FrozenSet[str]]): The domain areas (D582), judged by their domains instead of D580.

    Notes:
        - A file below a domain area is judged by D582, not by D580.
        - A file belongs to an entity when its name starts with the entity's name.
        - **In ``erp_models``, D588 turns this round**: a file of an entity folder is named without the entity's
          prefix, so a file whose name repeats one of its folders followed by an underscore is reported instead.
        - A folder's entity is its own name (``request_budget/`` holds the ``request_budget`` files).
        - A folder named in the plural of its files' entity (``request_budgets/``) is reported.
        - Files directly in a layer folder are about no entity and pass.
        - A folder named ``internals`` below a ``storage`` folder (D602), and everything below it, is about no entity
          and no domain, so no rule judges it.
    """

    LAYERS: ClassVar[FrozenSet[str]] = frozenset({"api", "service", "storage", "models"})
    SHARED_MODELS: ClassVar[str] = "backend/models"
    VERSION: ClassVar[Pattern[str]] = re.compile(r"v\d+")
    EXEMPT_FILES: ClassVar[FrozenSet[str]] = frozenset(
        {"__init__.py", "conftest.py", "helpers.py", "enums.py", "test_enums.py", "test_unsupported_operations.py"}
    )
    TEST_PREFIX: ClassVar[str] = "test_"
    SCHEMA_FOLDER: ClassVar[str] = "schema"
    SCHEMA_KINDS: ClassVar[FrozenSet[str]] = frozenset({"requests", "responses"})

    STRUCTURAL_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions"})

    def __init__(self, root: Path, areas: Optional[Dict[str, FrozenSet[str]]] = None) -> None:
        self.root = root
        self.areas = dict(DOMAIN_AREAS) if areas is None else dict(areas)

    ############################
    # Internal Helpers Methods #
    ############################

    def _relative(self, path: Path) -> str:
        """Return a path relative to the root, in posix form."""
        return path.relative_to(self.root).as_posix()

    def _singular(self, name: str) -> str:
        """Return the singular of a name, which recognises a plural folder."""
        if name.endswith("ies"):
            return f"{name[:-3]}y"
        if name.endswith(("sses", "statuses")):
            return name[:-2]
        if name.endswith("s") and not name.endswith("ss"):
            return name[:-1]
        return name

    def _bases(self) -> List[Tuple[Path, bool]]:
        """Return each folder whose children are judged, with whether its kind folders play the layers."""
        bases: List[Tuple[Path, bool]] = []
        for package in package_folders(self.root):
            shared = self._relative(package) == self.SHARED_MODELS
            sources = sorted(folder for folder in (package / "src").glob("*") if folder.is_dir())
            bases.extend((source, shared) for source in sources)
            if (package / "tests").is_dir():
                bases.append((package / "tests", shared))
        return bases

    def _skipped(self, path: Path) -> bool:
        """Tell whether a file is in a folder of no entity, or in a folder that holds installed or generated code."""
        if SKIPPED_FOLDERS.intersection(path.relative_to(self.root).parts):
            return True
        if is_storage_internals(path.relative_to(self.root).parts):
            return True
        relative = self._relative(path)
        if any(relative.startswith(f"{area}/") for area in self.areas):
            return True
        return any(relative.startswith(f"{folder}/") for folder in NO_ENTITY_FOLDERS)

    def _repeats(self, area: str, path: Path) -> Optional[str]:
        """Return the folder prefix a folder or file name repeats, or None when it repeats none."""
        base = self.root / area
        parts = path.relative_to(base).parts
        folders = list(parts[:-1])
        if (
            is_storage_internals(path.relative_to(self.root).parts)
            or SKIPPED_FOLDERS.intersection(parts)
            or any(part.startswith(".") for part in parts)
            or self.STRUCTURAL_FOLDERS.intersection(folders)
            or path.name in self.EXEMPT_FILES
        ):
            return None
        if folders and folders[0] not in self.areas[area]:
            return None
        if path.is_dir():
            return None if self._holds_files(path) else self._prefix(path.name, folders)
        stem = path.stem.removeprefix(self.TEST_PREFIX)
        return self._prefix(stem, folders) or (self._prefix(folders[-1], folders[:-1]) if folders else None)

    def _prefix(self, name: str, folders: List[str]) -> Optional[str]:
        """Return the nearest folder of a list whose name followed by an underscore starts a name."""
        for folder in reversed(folders):
            if name.startswith(f"{folder}_"):
                return f"{folder}_"
        return None

    def _holds_files(self, folder: Path) -> bool:
        """Tell whether a folder holds a file that is judged by name, one that is not exempt."""
        return any(
            entry.is_file() and entry.suffix == ".py" and entry.name not in self.EXEMPT_FILES
            for entry in folder.iterdir()
        )

    def _judged(self, base: Path, shared: bool, path: Path) -> Optional[Tuple[str, str]]:
        """Return the entity folder and the stem of a judged file, or None when the file is not judged."""
        if path.name in self.EXEMPT_FILES:
            return None
        parts = path.relative_to(base).parts
        if not shared and parts[0] not in self.LAYERS:
            return None
        rest = parts[1:]
        if parts[0] == "api" and rest and self.VERSION.fullmatch(rest[0]):
            rest = rest[1:]
        if shared and parts[0] == self.SCHEMA_FOLDER and rest and rest[0] in self.SCHEMA_KINDS:
            rest = rest[1:]
        if len(rest) < 2:
            return None
        depth = len(parts) - len(rest)
        folder = self._relative(base.joinpath(*parts[: depth + 1]))
        return folder, path.name.removeprefix(self.TEST_PREFIX)

    def _mixed(self, base: Path, shared: bool, path: Path, item: Tuple[str, str]) -> Optional[str]:
        """Return why a judged file breaks its folder's rule, or None when it keeps it.

        Notes:
            - Outside ``erp_models`` (D580), a file's name starts with its entity folder's name.
            - In ``erp_models`` (D588), a file's name repeats none of the folders between its kind and itself, but
              in an ``exceptions`` folder, whose files are named after their model.
        """
        if not shared:
            name = Path(item[0]).name
            return None if item[1].startswith(name) else f"not of {name}"
        folders = list(path.relative_to(base).parts[1:-1])
        if self.STRUCTURAL_FOLDERS.intersection(folders):
            return None
        prefix = self._prefix(path.stem.removeprefix(self.TEST_PREFIX), folders)
        return f"repeats {prefix}" if prefix else None

    def _walk(self) -> List[Tuple[str, str]]:
        """Return the entity folder and the stem of every judged file."""
        judged: List[Tuple[str, str]] = []
        for base, shared in self._bases():
            for path in base.rglob("*.py"):
                if path.is_file() and not self._skipped(path):
                    item = self._judged(base, shared, path)
                    if item:
                        judged.append(item)
        return judged

    ############################
    # Publicly Exposed Methods #
    ############################

    def mixed_entity_folders(self) -> List[str]:
        """Return each file that breaks its folder's rule, as ``path: not of <folder>`` or ``path: repeats <prefix>``.

        Notes:
            - ``not of`` is a file of another entity than its folder's (D580), ``repeats`` a file of ``erp_models``
              named with one of its folders' prefixes (D588).
        """
        found: Set[str] = set()
        for base, shared in self._bases():
            for path in base.rglob("*.py"):
                if path.is_file() and not self._skipped(path):
                    item = self._judged(base, shared, path)
                    problem = self._mixed(base, shared, path, item) if item else None
                    if problem:
                        found.add(f"{self._relative(path)}: {problem}")
        return sorted(found)

    def plural_entity_folders(self) -> List[str]:
        """Return each folder named in the plural of its files' entity, as ``path: plural of <singular>``."""
        found: Set[str] = set()
        for folder, stem in self._walk():
            name = Path(folder).name
            singular = self._singular(name)
            if singular != name and stem.startswith(singular) and not stem.startswith(name):
                found.add(f"{folder}: plural of {singular}")
        return sorted(found)

    def stale_no_entity_folders(self) -> List[str]:
        """Return each path of ``NO_ENTITY_FOLDERS`` that names no folder."""
        return sorted(path for path in NO_ENTITY_FOLDERS if not (self.root / path).is_dir())

    def repeated_prefixes(self) -> List[str]:
        """Return each folder or file below an area whose name starts with a folder between it and the area."""
        found: List[str] = []
        for area in sorted(self.areas):
            base = self.root / area
            if not base.is_dir():
                continue
            for path in base.rglob("*"):
                if path.is_dir() or path.suffix == ".py":
                    prefix = self._repeats(area, path)
                    if prefix:
                        found.append(f"{self._relative(path)}: repeats {prefix}")
        return sorted(found)

    def flat_domain_rows(self) -> List[str]:
        """Return each sub-folder of an area whose name is not one of the area's domains."""
        found: List[str] = []
        for area, domains in self.areas.items():
            base = self.root / area
            if not base.is_dir():
                continue
            for folder in base.iterdir():
                if (
                    folder.is_dir()
                    and folder.name != "__pycache__"
                    and not folder.name.startswith(".")
                    and folder.name not in domains
                    and not is_storage_internals(folder.relative_to(self.root).parts)
                ):
                    found.append(f"{self._relative(folder)}: not a domain of {area}")
        return sorted(found)

    def stale_domain_areas(self) -> List[str]:
        """Return each area that names no folder."""
        return sorted(f"{area} names no folder" for area in self.areas if not (self.root / area).is_dir())
