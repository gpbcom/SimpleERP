from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Set, Tuple

from tests.conventions.helpers import source_folders
from tests.conventions.logs.endpoint_logs.endpoint_log_scanner import EndpointLogScanner
from tests.conventions.logs.log_scanner import FunctionNode


class EntryLogScanner(EndpointLogScanner):
    """The rule of D589 that every entry point starts with an INFO log whose message starts with ``Start``.

    An entry point is an endpoint, a public async method of a class of an ``api/`` folder that inherits from
    ``MountedApp``, or a public method of a ``...Service`` class of a ``service/`` folder or of a ``...Repository``
    class of a ``storage/`` folder. Its first statement, its docstring left out, must be that log.

    Attributes:
        MOUNTED_BASE (str): The name of the base class of the mounted applications.
        PER_EVENT_MARK (str): The text of a docstring that marks a method which runs for every event.
        START_PREFIX (str): The start of the message of the log.
        EXEMPT_DECORATORS (FrozenSet[str]): The decorators that leave a method out.
        MODELS_PACKAGE (str): The package whose files are left out, because models never log.
        LAYER_SUFFIXES (Dict[str, str]): The class-name ending of each layer folder.
    """

    MOUNTED_BASE: ClassVar[str] = "MountedApp"
    PER_EVENT_MARK: ClassVar[str] = "- Runs for every event"
    START_PREFIX: ClassVar[str] = "Start "
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"property", "abstractmethod", "overload"})
    MODELS_PACKAGE: ClassVar[str] = "erp_models"
    LAYER_SUFFIXES: ClassVar[Dict[str, str]] = {"service": "Service", "storage": "Repository"}

    ############################
    # Internal Helpers Methods #
    ############################

    def _is_start_log(self, node: ast.stmt) -> bool:
        """Return whether a statement is ``<logger>.info("Start ...")`` with a plain string constant."""
        if not isinstance(node, ast.Expr) or not self._is_log_call(node.value, self.INFO_METHODS):
            return False
        call = node.value
        return (
            isinstance(call, ast.Call)
            and bool(call.args)
            and isinstance(call.args[0], ast.Constant)
            and isinstance(call.args[0].value, str)
            and call.args[0].value.startswith(self.START_PREFIX)
        )

    def _starts_with_log(self, node: FunctionNode) -> bool:
        """Return whether the first statement of a function, its docstring left out, is the start log."""
        body = list(node.body)
        first = body[0] if body else None
        if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
            body = body[1:]
        return bool(body) and self._is_start_log(body[0])

    def _is_public(self, node: FunctionNode) -> bool:
        """Return whether a method is public and not decorated with one of the exempt decorators."""
        return not node.name.startswith("_") and not self.EXEMPT_DECORATORS & self._decorator_names(node)

    def _mounted_classes(self) -> Set[str]:
        """Return the names of the classes of the ``api/`` folders that inherit, directly or not, from the base."""
        bases: Dict[str, Set[str]] = {}
        for path in self._api_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef):
                    bases.setdefault(node.name, set()).update(self._name_of(base) for base in node.bases)
        mounted: Set[str] = set()
        grew = True
        while grew:
            grew = False
            for name, parents in bases.items():
                if name not in mounted and (self.MOUNTED_BASE in parents or mounted & parents):
                    mounted.add(name)
                    grew = True
        return mounted

    def _mounted_methods(self, tree: ast.Module, mounted: Set[str]) -> List[Tuple[str, FunctionNode]]:
        """Return the public async methods of the mounted applications of a tree, with their qualified names."""
        found: List[Tuple[str, FunctionNode]] = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef) or node.name not in mounted:
                continue
            for child in node.body:
                if (
                    isinstance(child, ast.AsyncFunctionDef)
                    and self._is_public(child)
                    and self.PER_EVENT_MARK not in (ast.get_docstring(child) or "")
                ):
                    found.append((f"{node.name}.{child.name}", child))
        return found

    def _layer_methods(self, path: Path, tree: ast.Module) -> List[Tuple[str, FunctionNode]]:
        """Return the public methods of the services and repositories of a file, with their qualified names."""
        parts = path.relative_to(self.root).parts[:-1]
        found: List[Tuple[str, FunctionNode]] = []
        for layer, suffix in self.LAYER_SUFFIXES.items():
            if layer not in parts:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and node.name.endswith(suffix):
                    for child in node.body:
                        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)) and self._is_public(child):
                            found.append((f"{node.name}.{child.name}", child))
        return found

    def _package_files(self) -> List[Path]:
        """Return the Python files of every package source folder, ``erp_models`` left out."""
        files = {path for source in source_folders(self.root) for path in source.rglob("*.py")}
        return sorted(path for path in files if self.MODELS_PACKAGE not in path.relative_to(self.root).parts)

    def _entry_points(
        self, path: Path, tree: ast.Module, mounted: Set[str], api: Set[Path]
    ) -> List[Tuple[str, FunctionNode]]:
        """Return the entry points of a file, with their qualified names."""
        found = self._layer_methods(path, tree)
        if path in api:
            found.extend(self._endpoints(tree))
            found.extend(self._mounted_methods(tree, mounted))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def breaches(self, under: str = "") -> List[str]:
        """Return each entry point that does not start with the INFO log, sorted.

        Args:
            under (str): Keep only the files whose path relative to the root starts with it, all of them when empty.

        Returns:
            One ``<path>:<line> <qualified name>: the first statement is not an INFO log that starts with Start``
            text per breach.
        """
        found: Set[str] = set()
        api = set(self._api_files())
        mounted = self._mounted_classes()
        for path in sorted(api | set(self._package_files())):
            tree = self._parse(path)
            if tree is None or not self._kept(path, under):
                continue
            for name, node in self._entry_points(path, tree, mounted, api):
                if not self._starts_with_log(node):
                    reason = "the first statement is not an INFO log that starts with Start"
                    found.add(f"{self._where(path, node.lineno)} {name}: {reason}")
        return sorted(found)
