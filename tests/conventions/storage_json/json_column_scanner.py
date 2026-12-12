from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Set

from tests.conventions.helpers import STORAGE_LIBRARY_PACKAGE, backend_source_files


class JsonColumnScanner:
    """Find the JSON that D601 rules out of the database: a JSON column, a JSON function and a JSON write.

    Attributes:
        TYPES (FrozenSet[str]): The names of the JSON column types.
        SQL_CALLS (FrozenSet[str]): The constructors whose SQL text is read.
        SQL_JSON (re.Pattern[str]): A JSON function or operator in a SQL text.
        WRITERS (FrozenSet[str]): The folders whose modules write to the database.
        root (Path): The root of the tree.
    """

    TYPES: ClassVar[FrozenSet[str]] = frozenset({"JSON", "JSONB"})
    SQL_CALLS: ClassVar[FrozenSet[str]] = frozenset({"CheckConstraint", "Computed"})
    SQL_JSON: ClassVar[re.Pattern[str]] = re.compile(r"\bjsonb?_\w+|->")
    WRITERS: ClassVar[FrozenSet[str]] = frozenset({"storage", STORAGE_LIBRARY_PACKAGE})

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _name(self, node: ast.expr) -> str:
        """Return the last name of a call's function.

        Args:
            node (ast.expr): The function of a call.

        Returns:
            str: The name, or an empty text when the function has none.
        """
        if isinstance(node, ast.Name):
            return node.id
        return node.attr if isinstance(node, ast.Attribute) else ""

    def _texts(self, node: ast.AST) -> List[str]:
        """Return every text constant below a node.

        Args:
            node (ast.AST): The node to search.

        Returns:
            List[str]: The texts.
        """
        return [
            child.value for child in ast.walk(node) if isinstance(child, ast.Constant) and isinstance(child.value, str)
        ]

    def _is_json_text(self, node: ast.AST) -> bool:
        """Tell whether a node holds a text with a JSON function or operator.

        Args:
            node (ast.AST): The node to search.

        Returns:
            bool: ``True`` when one of its texts has one.
        """
        return any(self.SQL_JSON.search(text) for text in self._texts(node))

    def _writes_to_database(self, tree: ast.Module) -> bool:
        """Tell whether a module can write to PostgreSQL, because it imports ``sqlalchemy`` or the library.

        Args:
            tree (ast.Module): The syntax tree of the module.

        Returns:
            bool: ``True`` when it imports one of them.
        """
        roots = {"sqlalchemy", STORAGE_LIBRARY_PACKAGE}
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and str(node.module).split(".")[0] in roots:
                return True
            if isinstance(node, ast.Import) and any(item.name.split(".")[0] in roots for item in node.names):
                return True
        return False

    def _scan(self, path: Path, tree: ast.Module) -> Set[str]:
        """Return the findings of one parsed file.

        Args:
            path (Path): The file.
            tree (ast.Module): Its syntax tree.

        Returns:
            Set[str]: The findings, as ``<path>:<line>: <reason>``.
        """
        name = path.relative_to(self.root).as_posix()
        writer = bool(self.WRITERS & set(path.relative_to(self.root).parts[:-1]))
        writer = writer and self._writes_to_database(tree)
        found: Set[str] = set()
        for node in ast.walk(tree):
            line = getattr(node, "lineno", 0)
            if isinstance(node, ast.ImportFrom) and str(node.module).startswith("sqlalchemy"):
                found |= {f"{name}:{line}: imports the JSON type {a.name}." for a in node.names if a.name in self.TYPES}
            elif isinstance(node, ast.Attribute) and node.attr in self.TYPES:
                found.add(f"{name}:{line}: uses the JSON type {node.attr}.")
            elif isinstance(node, ast.Call):
                called = self._name(node.func)
                if called in self.SQL_CALLS and self._is_json_text(node):
                    found.add(f"{name}:{line}: {called} holds a JSON function or operator.")
                found |= {
                    f"{name}:{line}: a server_default holds a JSON function or operator."
                    for keyword in node.keywords
                    if keyword.arg == "server_default" and self._is_json_text(keyword.value)
                }
                if (
                    writer
                    and called in {"dumps", "model_dump_json"}
                    and (called != "dumps" or "json" in ast.dump(node.func))
                ):
                    found.add(f"{name}:{line}: a storage module writes JSON with {called}.")
        return found

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def findings(self) -> List[str]:
        """Return the JSON found in the ``src/`` folders of ``backend/``.

        Returns:
            List[str]: The findings, as ``<path>:<line>: <reason>``, sorted.
        """
        found: Set[str] = set()
        for path in backend_source_files(self.root):
            found |= self._scan(path, ast.parse(path.read_text(encoding="utf-8")))
        return sorted(found)
