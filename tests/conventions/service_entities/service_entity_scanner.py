from __future__ import annotations

import ast
from itertools import combinations
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple

from tests.conventions.helpers import NO_ENTITY_FOLDERS, service_folders


class ServiceEntityScanner:
    """The one-folder-and-one-class-per-entity rules of D581 and D578, read from every service of a tree.

    Each rule returns its offenders as texts, sorted, so that a test asserts the list is empty.

    Attributes:
        LAYER_SUFFIXES (Dict[str, str]): The class suffix of each layer folder that holds entities.
        SHARED_FOLDERS (FrozenSet[str]): The folders of a layer that are no entity.
        SERVICE_SUFFIXES (Tuple[str, ...]): The class name endings that make a class a service.
        SERVICE_BASES (FrozenSet[str]): The base classes that make a class a service.
        PREFIX_WORDS (int): The number of leading words two folders share when they hold one entity.
        root (Path): The repository tree read.

    Notes:
        - A service is a folder of ``backend/`` that holds a ``Dockerfile``.
        - A service package is each folder of the service's ``src/`` that holds an ``__init__.py``.
        - No method raises: a file that cannot be read or parsed is left out.
    """

    LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {"service": "Service", "storage": "Repository"}
    SHARED_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "__pycache__"})
    SERVICE_SUFFIXES: ClassVar[Tuple[str, ...]] = ("Service", "Services")
    SERVICE_BASES: ClassVar[FrozenSet[str]] = frozenset({"BaseService", "AuditingService"})
    PREFIX_WORDS: ClassVar[int] = 2

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _relative(self, path: Path) -> str:
        """Return a path relative to the root, in posix form."""
        return path.relative_to(self.root).as_posix()

    def _singular(self, name: str) -> str:
        """Return a folder name made singular."""
        if name.endswith("ies"):
            return f"{name[:-3]}y"
        if name.endswith(("sses", "statuses")):
            return name[:-2]
        if name.endswith("s") and not name.endswith("ss"):
            return name[:-1]
        return name

    def _packages(self) -> List[Path]:
        """Return the package folder of every service."""
        packages: List[Path] = []
        for service in service_folders(self.root):
            source = service / "src"
            if source.is_dir():
                packages.extend(
                    sorted(
                        folder for folder in source.iterdir() if folder.is_dir() and (folder / "__init__.py").is_file()
                    )
                )
        return packages

    def _entity_folders(self) -> List[Tuple[Path, str]]:
        """Return each entity folder with the class suffix of its layer."""
        found: List[Tuple[Path, str]] = []
        for package in self._packages():
            for layer, suffix in self.LAYER_SUFFIXES.items():
                base = package / layer
                if not base.is_dir():
                    continue
                for folder in sorted(base.iterdir()):
                    if (
                        folder.is_dir()
                        and folder.name not in self.SHARED_FOLDERS
                        and not folder.name.startswith(".")
                        and self._relative(folder) not in NO_ENTITY_FOLDERS
                    ):
                        found.append((folder, suffix))
        return found

    def _same_entity(self, first: str, second: str) -> bool:
        """Tell whether two folder names hold one entity."""
        if self._singular(first) == self._singular(second):
            return True
        words = (first.split("_"), second.split("_"))
        if all(len(word) >= self.PREFIX_WORDS for word in words) and (
            words[0][: self.PREFIX_WORDS] == words[1][: self.PREFIX_WORDS]
        ):
            return True
        return second.startswith(f"{first}_") or first.startswith(f"{second}_")

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the syntax tree of a file, or None when it cannot be read."""
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            return None

    def _base_name(self, base: ast.expr) -> str:
        """Return the last dotted name of a base class, subscripts removed."""
        node = base
        while isinstance(node, ast.Subscript):
            node = node.value
        if isinstance(node, ast.Attribute):
            return node.attr
        if isinstance(node, ast.Name):
            return node.id
        return ""

    def _is_service(self, node: ast.ClassDef) -> bool:
        """Tell whether a class is named or based like a service."""
        if node.name.endswith(self.SERVICE_SUFFIXES):
            return True
        names = [self._base_name(base) for base in node.bases]
        return any(name in self.SERVICE_BASES or name.endswith("Service") for name in names)

    def _class_count(self, folder: Path, suffix: str) -> int:
        """Return the number of module-level classes ending with a suffix in a folder, exceptions left out."""
        count = 0
        for path in folder.rglob("*.py"):
            relative = path.relative_to(folder).parts
            if "exceptions" in relative[:-1] or not path.is_file():
                continue
            tree = self._parse(path)
            if tree is None:
                continue
            count += sum(1 for node in tree.body if isinstance(node, ast.ClassDef) and node.name.endswith(suffix))
        return count

    ############################
    # Publicly Exposed Methods #
    ############################

    def twin_entity_folders(self) -> List[str]:
        """Return each pair of entity folders of one layer folder that hold one entity.

        Returns:
            List[str]: The ``<layer path>: <a>/ and <b>/`` reports, sorted.
        """
        by_layer: Dict[Path, List[str]] = {}
        for folder, _ in self._entity_folders():
            by_layer.setdefault(folder.parent, []).append(folder.name)
        found: Set[str] = set()
        for layer, names in by_layer.items():
            for first, second in combinations(sorted(names), 2):
                if self._same_entity(first, second):
                    found.add(f"{self._relative(layer)}: {first}/ and {second}/")
        return sorted(found)

    def entity_class_counts(self) -> List[str]:
        """Return each entity folder that does not define exactly one class of its layer's suffix.

        Returns:
            List[str]: The ``<folder path>: <n> <Suffix> classes`` reports, sorted.
        """
        found: List[str] = []
        for folder, suffix in self._entity_folders():
            count = self._class_count(folder, suffix)
            if count != 1:
                found.append(f"{self._relative(folder)}: {count} {suffix} classes")
        return sorted(found)

    def init_only_packages(self) -> List[str]:
        """Return each folder below a service or storage layer whose only entry is one ``__init__.py``.

        Returns:
            List[str]: The folder paths, sorted.
        """
        found: List[str] = []
        for package in self._packages():
            for layer in self.LAYER_SUFFIXES:
                base = package / layer
                if not base.is_dir():
                    continue
                for folder in base.rglob("*"):
                    if not folder.is_dir() or folder.name == "__pycache__":
                        continue
                    entries = [entry.name for entry in folder.iterdir() if entry.name != "__pycache__"]
                    if entries == ["__init__.py"]:
                        found.append(self._relative(folder))
        return sorted(found)

    def services_outside_service_layer(self) -> List[str]:
        """Return each service class defined in a service package outside its ``service/`` folder.

        Returns:
            List[str]: The ``<file path>:<line> <ClassName>`` reports, sorted.
        """
        found: List[str] = []
        for package in self._packages():
            for path in package.rglob("*.py"):
                if path.relative_to(package).parts[0] == "service" or not path.is_file():
                    continue
                tree = self._parse(path)
                if tree is None:
                    continue
                found.extend(
                    f"{self._relative(path)}:{node.lineno} {node.name}"
                    for node in ast.walk(tree)
                    if isinstance(node, ast.ClassDef) and self._is_service(node)
                )
        return sorted(found)
