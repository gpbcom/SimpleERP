from __future__ import annotations

# Standard library imports
import ast
from pathlib import Path
from typing import ClassVar, Dict, Iterator, List, Optional, Set, Tuple, Union

# First-party imports
from tests.conventions.helpers import service_folders


class SqlQueryScanner:
    """Scan the storage layers of the services for the queries D596 and D593 forbid.

    Attributes:
        SQL_FUNCTIONS (Tuple[str, ...]): The functions and methods that take SQL text.
        BASE_CLASS (str): The base class of the SQL repositories.
        SKIPPED_STORAGE (Tuple[str, ...]): The storage sub-folders that are not scanned.
        NOTES (Dict[str, str]): The Notes lines that document an unbounded list, with the call each one needs.
        root (Path): The repository root.
    """

    SQL_FUNCTIONS: ClassVar[Tuple[str, ...]] = ("text", "literal_column", "exec_driver_sql")
    BASE_CLASS: ClassVar[str] = "SqlRepository"
    SKIPPED_STORAGE: ClassVar[Tuple[str, ...]] = ("tables", "migrations")
    NOTES: ClassVar[Dict[str, str]] = {
        "- Rows of one parent:": "where",
        "- Rows of the keys given:": "where",
        "- Aggregated rows:": "group_by",
    }

    def __init__(self, root: Path) -> None:
        """Keep the root of the repository to scan.

        Args:
            root (Path): The repository root.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _relative(self, path: Path) -> str:
        """Return a path relative to the root, in posix form.

        Args:
            path (Path): A path below the root.

        Returns:
            str: The relative path.
        """
        return path.relative_to(self.root).as_posix()

    def _storage_files(self) -> Iterator[Tuple[str, Path]]:
        """Yield the storage files of every service, but those of the tables and the migrations.

        Yields:
            Tuple[str, Path]: The package name and the file, in sorted order.
        """
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(item for item in source.iterdir() if item.is_dir()):
                storage = package / "storage"
                if not storage.is_dir():
                    continue
                for path in sorted(storage.rglob("*.py")):
                    if set(self.SKIPPED_STORAGE).intersection(path.relative_to(storage).parts[:-1]):
                        continue
                    yield package.name, path

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Parse one Python file.

        Args:
            path (Path): The file.

        Returns:
            Optional[ast.Module]: The syntax tree, or ``None`` when the file cannot be read or parsed.
        """
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            return None

    def _callee(self, node: ast.Call) -> str:
        """Return the name a call is made on.

        Args:
            node (ast.Call): The call.

        Returns:
            str: The function name or the attribute name, or an empty string.
        """
        if isinstance(node.func, ast.Name):
            return node.func.id
        if isinstance(node.func, ast.Attribute):
            return node.func.attr
        return ""

    def _is_repository(self, node: ast.ClassDef) -> bool:
        """Tell whether a class subclasses ``SqlRepository``.

        Args:
            node (ast.ClassDef): The class.

        Returns:
            bool: ``True`` for a SQL repository.
        """
        for base in node.bases:
            if isinstance(base, ast.Name) and base.id == self.BASE_CLASS:
                return True
            if isinstance(base, ast.Attribute) and base.attr == self.BASE_CLASS:
                return True
        return False

    def _returns_list(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Tell whether a method is annotated to return a ``List``.

        Args:
            node (Union[ast.FunctionDef, ast.AsyncFunctionDef]): The method.

        Returns:
            bool: ``True`` when the return annotation is ``List[...]``.
        """
        annotation = node.returns
        if isinstance(annotation, ast.Subscript):
            annotation = annotation.value
        return isinstance(annotation, ast.Name) and annotation.id == "List"

    def _called_names(self, node: ast.AST) -> Set[str]:
        """Collect the names called in a node.

        Args:
            node (ast.AST): The node.

        Returns:
            Set[str]: The function and attribute names called.
        """
        return {self._callee(child) for child in ast.walk(node) if isinstance(child, ast.Call)}

    def _called_with_helpers(
        self, method: Union[ast.FunctionDef, ast.AsyncFunctionDef], methods: Dict[str, ast.AST]
    ) -> Set[str]:
        """Collect the names a method calls, and those its private helpers call, however deep.

        Args:
            method (Union[ast.FunctionDef, ast.AsyncFunctionDef]): The method.
            methods (Dict[str, ast.AST]): The methods of the class, by name.

        Returns:
            Set[str]: The function and attribute names called.
        """
        called = self._called_names(method)
        pending = list(called)
        seen: Set[str] = set()
        while pending:
            name = pending.pop()
            helper = methods.get(name)
            if helper is None or not name.startswith("_") or name in seen:
                continue
            seen.add(name)
            names = self._called_names(helper)
            called |= names
            pending.extend(names)
        return called

    def _unbounded(
        self, method: Union[ast.FunctionDef, ast.AsyncFunctionDef], methods: Dict[str, ast.AST]
    ) -> Optional[str]:
        """Give the reason a public method returns an unbounded list of rows.

        Args:
            method (Union[ast.FunctionDef, ast.AsyncFunctionDef]): A public method of a SQL repository.
            methods (Dict[str, ast.AST]): The methods of its class, by name.

        Returns:
            Optional[str]: The reason, or ``None`` when the method is bounded or selects no rows.
        """
        called = self._called_with_helpers(method, methods)
        if "select" not in called or "limit" in called:
            return None
        lines = [line.strip() for line in (ast.get_docstring(method) or "").splitlines()]
        for prefix, needed in self.NOTES.items():
            if any(line.startswith(prefix) for line in lines):
                if needed in called:
                    return None
                return f"is documented '{prefix}' without a {needed}() call"
        return "returns a list of rows without limit()"

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def sql_texts(self) -> List[str]:
        """List the SQL texts written in the repositories.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` entry per text, sorted.
        """
        found: List[str] = []
        for _, path in self._storage_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if not isinstance(node, ast.Call):
                    continue
                name = self._callee(node)
                first = node.args[0] if node.args else None
                is_text = isinstance(first, ast.JoinedStr) or (
                    isinstance(first, ast.Constant) and isinstance(first.value, str)
                )
                if name in self.SQL_FUNCTIONS:
                    found.append(f"{self._relative(path)}:{node.lineno} {name}() writes SQL text")
                elif name == "execute" and is_text:
                    found.append(f"{self._relative(path)}:{node.lineno} execute() is given SQL text")
        return sorted(found)

    def lists_without_limit(self) -> List[str]:
        """List the public methods of the SQL repositories that return unbounded lists of selected rows.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` entry per method, sorted.
        """
        found: List[str] = []
        for _, path in self._storage_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if not isinstance(node, ast.ClassDef) or not self._is_repository(node):
                    continue
                methods: Dict[str, ast.AST] = {
                    item.name: item for item in node.body if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
                }
                for item in node.body:
                    if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        continue
                    if item.name.startswith("_") or not self._returns_list(item):
                        continue
                    reason = self._unbounded(item, methods)
                    if reason is not None:
                        found.append(f"{self._relative(path)}:{item.lineno} {node.name}.{item.name} {reason}")
        return sorted(found)

    def tables_of_other_services(self) -> List[str]:
        """List the imports of the tables of another service and the tables built in a repository.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` entry per finding, sorted.
        """
        found: List[str] = []
        for package, path in self._storage_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                modules: List[str] = []
                if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                    modules = [node.module]
                elif isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                for module in modules:
                    parts = module.split(".")
                    if parts[0] != package and parts[1:3] == ["storage", "tables"]:
                        line = getattr(node, "lineno", 0)
                        found.append(f"{self._relative(path)}:{line} imports the tables of {parts[0]}")
                if isinstance(node, ast.Call) and self._callee(node) == "Table":
                    found.append(f"{self._relative(path)}:{node.lineno} builds a Table() in a repository")
        return sorted(found)
