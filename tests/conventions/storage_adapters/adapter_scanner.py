from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Tuple

from tests.conventions.helpers import STORAGE_LIBRARY, STORAGE_LIBRARY_PACKAGE


class AdapterScanner:
    """Find the tables of the storage library that have no adapter (D601).

    Attributes:
        BASES (FrozenSet[str]): The adapter bases an adapter subclasses.
        SHARED (str): The folder of the bases, which holds no schema.
        root (Path): The root of the tree.
    """

    BASES: ClassVar[FrozenSet[str]] = frozenset({"TableAdapter", "DocumentAdapter", "TranslationAdapter"})
    SHARED: ClassVar[str] = "base"

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _package(self) -> Path:
        """Return the folder of the library's package.

        Returns:
            Path: The folder ``src/common_storage_lib`` of the library.
        """
        return self.root / STORAGE_LIBRARY / "src" / STORAGE_LIBRARY_PACKAGE

    def _base_names(self, node: ast.ClassDef) -> List[str]:
        """Return the names of the bases of a class.

        Args:
            node (ast.ClassDef): The class.

        Returns:
            List[str]: The last name of each base.
        """
        names: List[str] = []
        for base in node.bases:
            target = base.value if isinstance(base, ast.Subscript) else base
            names.append(target.id if isinstance(target, ast.Name) else getattr(target, "attr", ""))
        return names

    def _classes(self, path: Path) -> List[ast.ClassDef]:
        """Return the classes of a module, or none when it does not exist.

        Args:
            path (Path): The module.

        Returns:
            List[ast.ClassDef]: Its classes.
        """
        if not path.is_file():
            return []
        return [
            node for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))) if isinstance(node, ast.ClassDef)
        ]

    def _returns_table(self, node: ast.ClassDef, table: str) -> bool:
        """Tell whether the ``table`` property of an adapter returns a table class.

        Args:
            node (ast.ClassDef): The adapter.
            table (str): The name of the table class.

        Returns:
            bool: ``True`` when the property returns that name.
        """
        for method in node.body:
            if isinstance(method, ast.FunctionDef) and method.name == "table":
                decorated = any(ast.unparse(decorator) == "property" for decorator in method.decorator_list)
                returned = [
                    ast.unparse(item.value) for item in ast.walk(method) if isinstance(item, ast.Return) and item.value
                ]
                return decorated and table in returned
        return False

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def tables(self) -> List[Tuple[Path, int, str]]:
        """Return the tables the library declares.

        Returns:
            List[Tuple[Path, int, str]]: The path of the module relative to ``tables/``, the line and the name of each
                ``TableBase`` subclass named ``<Name>Table``, sorted.
        """
        folder = self._package() / "tables"
        found: List[Tuple[Path, int, str]] = []
        for path in sorted(folder.rglob("*.py")) if folder.is_dir() else []:
            relative = path.relative_to(folder)
            if len(relative.parts) < 2 or relative.parts[0] == self.SHARED:
                continue
            found += [
                (relative, node.lineno, node.name)
                for node in self._classes(path)
                if "TableBase" in self._base_names(node) and node.name.endswith("Table")
            ]
        return found

    def findings(self) -> List[str]:
        """Return the tables that have no adapter.

        Returns:
            List[str]: The findings, as ``<path>:<line>: <reason>``, sorted.
        """
        package = self._package()
        found: List[str] = []
        for relative, line, name in self.tables():
            adapter = f"{name.removesuffix('Table')}Adapter"
            candidates = [
                node
                for node in self._classes(package / "adapters" / relative)
                if node.name == adapter and self.BASES & set(self._base_names(node)) and self._returns_table(node, name)
            ]
            if not candidates:
                path = (package / "tables" / relative).relative_to(self.root).as_posix()
                found.append(
                    f"{path}:{line}: the table {name} has no {adapter} in adapters/{relative.as_posix()} "
                    f"whose table property returns {name}."
                )
        return sorted(found)
