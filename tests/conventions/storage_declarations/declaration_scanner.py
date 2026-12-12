from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Set

import yaml

from tests.conventions.helpers import STORAGE_LIBRARY, backend_source_files


class DeclarationScanner:
    """Find what only the storage library declares: tables, engines and the settings of a database (D601).

    Attributes:
        EXEMPT (FrozenSet[str]): The folders, relative to the root, that may declare them.
        CALLS (FrozenSet[str]): The calls that build a table, a metadata or an engine.
        DATABASE_KEYS (FrozenSet[str]): The keys a ``database:`` section of a service may hold.
        root (Path): The root of the tree.
    """

    EXEMPT: ClassVar[FrozenSet[str]] = frozenset({STORAGE_LIBRARY, "backend/shared/testing"})
    CALLS: ClassVar[FrozenSet[str]] = frozenset({"Table", "MetaData", "create_engine", "create_async_engine"})
    DATABASE_KEYS: ClassVar[FrozenSet[str]] = frozenset({"name", "host"})

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _exempt(self, path: Path) -> bool:
        """Tell whether a file is in a folder that may declare tables.

        Args:
            path (Path): The file.

        Returns:
            bool: ``True`` when it is in the library or in the test support.
        """
        name = path.relative_to(self.root).as_posix()
        return any(name.startswith(f"{folder}/") for folder in self.EXEMPT)

    def _name(self, node: ast.expr) -> str:
        """Return the last name of an expression.

        Args:
            node (ast.expr): A function or a base class.

        Returns:
            str: The name, or an empty text when it has none.
        """
        if isinstance(node, ast.Name):
            return node.id
        return node.attr if isinstance(node, ast.Attribute) else ""

    def _scan(self, path: Path) -> Set[str]:
        """Return the findings of one Python file.

        Args:
            path (Path): The file.

        Returns:
            Set[str]: The findings, as ``<path>:<line>: <reason>``.
        """
        name = path.relative_to(self.root).as_posix()
        found: Set[str] = set()
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            line = getattr(node, "lineno", 0)
            if isinstance(node, ast.ClassDef) and any(self._name(base) == "DeclarativeBase" for base in node.bases):
                found.add(f"{name}:{line}: declares a DeclarativeBase outside the library.")
            elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                if any(
                    self._name(target) == "__tablename__" or getattr(target, "id", "") == "__tablename__"
                    for target in targets
                ):
                    found.add(f"{name}:{line}: declares a __tablename__ outside the library.")
            elif isinstance(node, ast.Call) and self._name(node.func) in self.CALLS:
                found.add(f"{name}:{line}: calls {self._name(node.func)} outside the library.")
        return found

    def _scan_configuration(self, path: Path) -> Set[str]:
        """Return the findings of one configuration file.

        Args:
            path (Path): The file.

        Returns:
            Set[str]: The findings, as ``<path>:<line>: <reason>``.
        """
        text = path.read_text(encoding="utf-8")
        loaded = yaml.safe_load(text)
        section = loaded.get("database") if isinstance(loaded, dict) else None
        extra = sorted(set(section) - self.DATABASE_KEYS) if isinstance(section, dict) else []
        if not extra:
            return set()
        lines = text.splitlines()
        line = next((number for number, content in enumerate(lines, 1) if content.startswith("database:")), 1)
        name = path.relative_to(self.root).as_posix()
        return {
            f"{name}:{line}: the database section holds {', '.join(extra)}, and only name and host belong to a service."
        }

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def findings(self) -> List[str]:
        """Return the declarations found outside the library.

        Returns:
            List[str]: The findings, as ``<path>:<line>: <reason>``, sorted.
        """
        found: Set[str] = set()
        for path in backend_source_files(self.root):
            if not self._exempt(path):
                found |= self._scan(path)
        for path in (self.root / "backend").glob("*/conf/*.yaml"):
            if not self._exempt(path):
                found |= self._scan_configuration(path)
        return sorted(found)
