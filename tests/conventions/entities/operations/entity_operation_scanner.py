from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple, Union

from tests.conventions.helpers import service_folders, source_folders


class EntityOperationScanner:
    """The operation traits of the services and repositories of a tree (D578), read from one tree.

    A service writes its operations ``async def`` and names them ``create``, ``get``, ``update``, ``delete`` and
    ``list``. A repository does the same with ``read`` in place of ``get``. An operation an entity does not support
    is exactly an optional docstring, an optional INFO log, then ``raise self._unsupported("<its name>")``. Classes
    are found by their name and their layer folder (D579), never by the name of their file. Each rule returns its
    offenders as ``path:line reason`` texts, sorted,
    so that a test asserts the list is empty.

    Attributes:
        SERVICE_OPERATIONS (Tuple[str, ...]): The operations of a service.
        REPOSITORY_OPERATIONS (Tuple[str, ...]): The operations of a repository.
        UNSUPPORTED_HELPER (str): The method that builds the error of an unsupported operation.
        RAISING_HELPER (str): The former helper that raised the error itself, now forbidden.
        UNSUPPORTED_ERROR (str): The error of an unsupported operation.
        SERVICE_LAYER (str): The folder of the services.
        STORAGE_LAYER (str): The folder of the repositories.
        SERVICE_BASE (str): The name of the base service.
        REPOSITORY_BASE (str): The name of the base repository.
        SERVICE_KIND (str): The kind of a service class.
        REPOSITORY_KIND (str): The kind of a repository class.
        root (Path): The repository tree read.
    """

    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "get", "update", "delete", "list")
    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "read", "update", "delete", "list")
    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    RAISING_HELPER: ClassVar[str] = "_not_supported"
    UNSUPPORTED_ERROR: ClassVar[str] = "SEOperationNotSupportedError"
    SERVICE_LAYER: ClassVar[str] = "service"
    STORAGE_LAYER: ClassVar[str] = "storage"
    SERVICE_BASE: ClassVar[str] = "BaseService"
    REPOSITORY_BASE: ClassVar[str] = "BaseRepository"
    SERVICE_KIND: ClassVar[str] = "service"
    REPOSITORY_KIND: ClassVar[str] = "repository"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _where(self, path: Path, line: int, reason: str) -> str:
        """Return an offender text: the path relative to the root, the line and the reason."""
        return f"{path.relative_to(self.root).as_posix()}:{line} {reason}"

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the tree of a Python file, or None when it cannot be read or parsed."""
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError):
            return None

    def _layer_files(self) -> List[Tuple[Path, str]]:
        """Return each Python file of a service layer folder, with the layer it is in."""
        found: List[Tuple[Path, str]] = []
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(folder for folder in source.iterdir() if folder.is_dir()):
                for layer in (self.SERVICE_LAYER, self.STORAGE_LAYER):
                    found += [(path, layer) for path in sorted((package / layer).rglob("*.py"))]
        return found

    def _source_files(self) -> List[Path]:
        """Return each Python file of every src folder of the tree."""
        return [path for source in source_folders(self.root) for path in sorted(source.rglob("*.py"))]

    def _kind(self, name: str, layer: str) -> str:
        """Return the kind of a class from its name and its layer folder, or an empty text when it has none."""
        if name == self.SERVICE_BASE or (layer == self.SERVICE_LAYER and name.endswith("Service")):
            return self.SERVICE_KIND
        if name == self.REPOSITORY_BASE or (layer == self.STORAGE_LAYER and name.endswith("Repository")):
            return self.REPOSITORY_KIND
        return ""

    def _file_classes(self, path: Path, layer: str) -> List[Tuple[Path, ast.ClassDef, str]]:
        """Return the service and repository classes at the module level of a file."""
        tree = self._parse(path)
        if tree is None:
            return []
        found: List[Tuple[Path, ast.ClassDef, str]] = []
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and (kind := self._kind(node.name, layer)):
                found.append((path, node, kind))
        return found

    def _classes(self) -> List[Tuple[Path, ast.ClassDef, str]]:
        """Return every service and repository class, with its file and its kind, found by name and layer folder."""
        found: List[Tuple[Path, ast.ClassDef, str]] = []
        seen = set()
        for path, layer in self._layer_files():
            seen.add(path)
            found += self._file_classes(path, layer)
        for path in self._source_files():
            if path not in seen:
                found += self._file_classes(path, "")
        return found

    def _methods(self, node: ast.ClassDef) -> List[Union[ast.FunctionDef, ast.AsyncFunctionDef]]:
        """Return the methods of a class, sync and async."""
        return [item for item in node.body if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))]

    def _operations(self, kind: str) -> Tuple[str, ...]:
        """Return the operation names of a kind of class."""
        return self.SERVICE_OPERATIONS if kind == self.SERVICE_KIND else self.REPOSITORY_OPERATIONS

    def _is_helper_call(self, node: Optional[ast.AST], name: str) -> bool:
        """Tell whether a node is a call of ``self.<name>(...)``."""
        return (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == name
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "self"
        )

    def _is_unsupported(self, method: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Tell whether an operation raises the unsupported error or calls the unsupported helper."""
        for node in ast.walk(method):
            if self._is_helper_call(node, self.UNSUPPORTED_HELPER):
                return True
            if (
                isinstance(node, ast.Raise)
                and isinstance(node.exc, ast.Call)
                and isinstance(node.exc.func, ast.Name)
                and node.exc.func.id == self.UNSUPPORTED_ERROR
            ):
                return True
        return False

    def _is_info_log(self, node: Optional[ast.stmt]) -> bool:
        """Tell whether a statement is a call of ``.info`` on an object whose name ends in ``logger``."""
        return (
            isinstance(node, ast.Expr)
            and isinstance(node.value, ast.Call)
            and isinstance(node.value.func, ast.Attribute)
            and node.value.func.attr == "info"
            and ast.unparse(node.value.func.value).endswith("logger")
        )

    def _is_exact_body(self, method: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Tell whether a body is an optional docstring, an optional INFO log, then ``raise self._unsupported(...)``.

        The raise names the operation: ``raise self._unsupported("<its name>")``.
        """
        body = list(method.body)
        first = body[0] if body else None
        if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
            body = body[1:]
        if body and self._is_info_log(body[0]):
            body = body[1:]
        if len(body) != 1 or not isinstance(body[0], ast.Raise):
            return False
        call = body[0].exc
        if not isinstance(call, ast.Call) or not self._is_helper_call(call, self.UNSUPPORTED_HELPER):
            return False
        return (
            len(call.args) == 1
            and not call.keywords
            and isinstance(call.args[0], ast.Constant)
            and call.args[0].value == method.name
        )

    def _has_return_value(self, method: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Tell whether a method holds a ``return <value>``."""
        return any(isinstance(node, ast.Return) and node.value is not None for node in ast.walk(method))

    def _has_raise(self, method: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Tell whether a method holds a ``raise``."""
        return any(isinstance(node, ast.Raise) for node in ast.walk(method))

    ############################
    # Publicly Exposed Methods #
    ############################

    def sync_operations(self) -> List[str]:
        """Return the operations written ``def`` where they must be ``async def``."""
        offenders: List[str] = []
        for path, node, kind in self._classes():
            for method in self._methods(node):
                if isinstance(method, ast.FunctionDef) and method.name in self._operations(kind):
                    reason = f"{node.name}.{method.name} is a sync operation. Write it async def."
                    offenders.append(self._where(path, method.lineno, reason))
        return sorted(offenders)

    def misnamed_reads(self) -> List[str]:
        """Return the services that name a read ``read`` and the repositories that name it ``get``."""
        offenders: List[str] = []
        for path, node, kind in self._classes():
            wrong, right = ("read", "get") if kind == self.SERVICE_KIND else ("get", "read")
            for method in self._methods(node):
                if method.name == wrong:
                    reason = f"{node.name}.{wrong} is misnamed. Name it {right}."
                    offenders.append(self._where(path, method.lineno, reason))
        return sorted(offenders)

    def raising_unsupported_helpers(self) -> List[str]:
        """Return the unsupported helpers that raise, or that return no error."""
        offenders: List[str] = []
        for path in self._source_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if not isinstance(node, ast.ClassDef):
                    continue
                for method in self._methods(node):
                    if method.name == self.UNSUPPORTED_HELPER and (
                        self._has_raise(method) or not self._has_return_value(method)
                    ):
                        reason = f"{node.name}.{method.name} must return the error, not raise it."
                        offenders.append(self._where(path, method.lineno, reason))
        return sorted(offenders)

    def unsupported_bodies(self) -> List[str]:
        """Return the unsupported operations of another shape, and every call of the former raising helper."""
        offenders: List[str] = []
        for path, node, kind in self._classes():
            for method in self._methods(node):
                if method.name not in self._operations(kind) or not self._is_unsupported(method):
                    continue
                if not self._is_exact_body(method):
                    reason = f"{node.name}.{method.name} must be only raise self.{self.UNSUPPORTED_HELPER}."
                    offenders.append(self._where(path, method.lineno, reason))
        for path in self._source_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for call in ast.walk(tree):
                if isinstance(call, ast.Call) and self._is_helper_call(call, self.RAISING_HELPER):
                    reason = f"The call of {self.RAISING_HELPER} is forbidden. Raise self.{self.UNSUPPORTED_HELPER}."
                    offenders.append(self._where(path, call.lineno, reason))
        return sorted(offenders)
