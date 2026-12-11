from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Tuple

from tests.conventions.helpers import DOMAIN_AREAS, ENTITY_NAMED_FILES, SKIPPED_FOLDERS, package_folders


class LayerNameScanner:
    """The file-name rule of the product packages: a file names its entity, never its layer or kind (D579, D584).

    A file whose name ends in ``_service``, ``_repository``, ``_store``, ``_response``, ``_request``, ``_router``,
    ``_handler``, ``_middleware``, ``_lifespan`` or ``_factory`` is reported, unless it is a key of the listed files,
    whose entity itself ends so. A file below ``api/v1/`` that holds a router is reported unless it is
    ``<entity>/<entity>.py`` with the entity in the singular, or, below an ``api/v1`` folder that is a domain area,
    ``<domain>/[<sub-domain>/...]<entity>.py`` with every folder and the file in the singular and the file not
    repeating its folder's prefix (``api/v1/github/user/ticket/ticket.py``, ``api/v1/agent/devops_agent.py``).
    Only the ``src/`` and ``tests/`` folders of the packages found through ``package_folders`` are read. Each rule
    returns its offenders as texts, sorted, so that a test asserts the list is empty.

    Attributes:
        SUFFIXES (Tuple[str, ...]): The endings a file name must not have.
        SOURCE_FOLDERS (Tuple[str, ...]): The folders of a package that are read.
        ROUTER_FOLDERS (Tuple[str, str]): The folders, one inside the other, below which routers are judged.
        ROUTER_NAME (str): The module-level name that makes a file hold a router.
        ROUTER_CLASS_SUFFIX (str): The ending of a module-level class that makes a file hold a router.
        ROUTER_BASES (FrozenSet[str]): The router base classes, which are no router themselves.
        root (Path): The repository tree read.
        listed (Dict[str, str]): The files allowed to end so, by path relative to the root, with their entity.
        areas (Dict[str, FrozenSet[str]]): The folders grouped by domain, by path relative to the root.
    """

    SUFFIXES: ClassVar[Tuple[str, ...]] = (
        "_service",
        "_repository",
        "_store",
        "_response",
        "_request",
        "_router",
        "_handler",
        "_middleware",
        "_lifespan",
        "_factory",
    )
    SOURCE_FOLDERS: ClassVar[Tuple[str, ...]] = ("src", "tests")
    ROUTER_FOLDERS: ClassVar[Tuple[str, str]] = ("api", "v1")
    ROUTER_NAME: ClassVar[str] = "router"
    ROUTER_CLASS_SUFFIX: ClassVar[str] = "Router"
    ROUTER_BASES: ClassVar[FrozenSet[str]] = frozenset({"ResourceRouter"})

    def __init__(
        self,
        root: Path,
        listed: Optional[Dict[str, str]] = None,
        areas: Optional[Dict[str, FrozenSet[str]]] = None,
    ) -> None:
        self.root = root
        self.listed = dict(ENTITY_NAMED_FILES) if listed is None else listed
        self.areas = dict(DOMAIN_AREAS) if areas is None else areas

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
        """Return the forbidden ending of a file name, or None when it has none, a test file's ``test_`` left out."""
        stem = relative.rsplit("/", 1)[-1][: -len(".py")].removeprefix("test_")
        return next((suffix for suffix in self.SUFFIXES if stem.endswith(suffix)), None)

    def _singular(self, name: str) -> str:
        """Return the singular of a name, which recognises a plural folder."""
        if name.endswith("status"):
            return name
        if name.endswith("ies"):
            return f"{name[:-3]}y"
        if name.endswith(("sses", "statuses")):
            return name[:-2]
        if name.endswith("s") and not name.endswith("ss"):
            return name[:-1]
        return name

    def _is_domain_area(self, package: Path, path: Path) -> bool:
        """Tell whether the ``api/v1`` folder above a path is a domain area."""
        parts = path.relative_to(self.root).parts
        depth = len(package.relative_to(self.root).parts) + 1
        rest = parts[depth:]
        first, second = self.ROUTER_FOLDERS
        for index in range(len(rest) - 2):
            if rest[index] == first and rest[index + 1] == second:
                return "/".join(parts[: depth + index + 2]) in self.areas
        return False

    def _well_named(self, below: List[str], grouped: bool) -> bool:
        """Tell whether the parts of a router path below ``api/v1`` name it as the rule wants."""
        folders = below[:-1]
        if not folders or any(self._singular(folder) != folder for folder in folders):
            return False
        if not grouped and len(folders) != 1:
            return False
        if below[-1] == f"{folders[-1]}.py":
            return True
        stem = below[-1][: -len(".py")]
        return grouped and self._singular(stem) == stem and not stem.startswith(f"{folders[-1]}_")

    def _holds_router(self, path: Path) -> bool:
        """Tell whether a file has a module-level router assignment or router class."""
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError, OSError):
            return False
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                if node.name.endswith(self.ROUTER_CLASS_SUFFIX) and node.name not in self.ROUTER_BASES:
                    return True
                continue
            targets = node.targets if isinstance(node, ast.Assign) else []
            if isinstance(node, ast.AnnAssign):
                targets = [node.target]
            if any(isinstance(target, ast.Name) and target.id == self.ROUTER_NAME for target in targets):
                return True
        return False

    def _below_router_folder(self, package: Path, path: Path) -> Optional[List[str]]:
        """Return the parts of a path below its ``api/v1/`` folder, or None when it is not below one."""
        parts = path.relative_to(package / "src").parts
        first, second = self.ROUTER_FOLDERS
        for index in range(len(parts) - 2):
            if parts[index] == first and parts[index + 1] == second:
                return list(parts[index + 2 :])
        return None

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

    def misnamed_routers(self) -> List[str]:
        """Return the router files below ``api/v1/`` that are not ``<entity>/<entity>.py``."""
        offenders: List[str] = []
        for package in package_folders(self.root):
            if not (package / "src").is_dir():
                continue
            for path in (package / "src").rglob("*.py"):
                relative = path.relative_to(self.root)
                if path.name == "__init__.py" or SKIPPED_FOLDERS.intersection(relative.parts):
                    continue
                below = self._below_router_folder(package, path)
                if below is None or not self._holds_router(path):
                    continue
                if not self._well_named(below, self._is_domain_area(package, path)):
                    offenders.append(f"{relative.as_posix()}: not api/v1/<entity>/<entity>.py")
        return sorted(set(offenders))
