from __future__ import annotations

import ast
import importlib
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Union

from pydantic import BaseModel

from tests.conventions.helpers import service_folders


class ResponseScanner:
    """The response rules of the ``api/`` layer of a micro-service (D587), read from a tree.

    Every endpoint returns a Pydantic model of ``erp_models``, or a list of one, builds no ``*Response`` and
    returns ``None`` only with a 204 status. Each rule returns its offenders as texts, sorted, so that a test
    asserts the list is empty. Nothing is raised: a file that cannot be parsed is skipped.

    Attributes:
        ROUTE_METHODS (FrozenSet[str]): The router methods that make a function an endpoint.
        API_FOLDER (str): The folder of a package that holds the endpoints.
        EXEMPT_FOLDERS (FrozenSet[str]): The folders of ``api/`` that the rules leave out.
        LIST_NAMES (FrozenSet[str]): The names of a list annotation.
        MODELS_PACKAGE (str): The package whose models an endpoint may return.
        NO_CONTENT (int): The status code of an empty answer.
        NO_CONTENT_NAME (str): The name of the status code of an empty answer.
        root (Path): The repository tree read.
    """

    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset(
        {"get", "post", "put", "patch", "delete", "head", "options", "api_route"}
    )
    API_FOLDER: ClassVar[str] = "api"
    EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset(
        {"a2a_agent", "assistant_mcp_server", "copy_mcp_server", "mcp_server", "exception_handlers"}
    )
    LIST_NAMES: ClassVar[FrozenSet[str]] = frozenset({"List", "list"})
    MODELS_PACKAGE: ClassVar[str] = "erp_models"
    NO_CONTENT: ClassVar[int] = 204
    NO_CONTENT_NAME: ClassVar[str] = "HTTP_204_NO_CONTENT"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the syntax tree of a file, or None when it cannot be read or parsed."""
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError, ValueError):
            return None

    def _api_folders(self) -> List[Path]:
        """Return the ``api/`` folder of each package of each service, sorted."""
        folders: List[Path] = []
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(folder for folder in source.iterdir() if folder.is_dir()):
                if (package / self.API_FOLDER).is_dir():
                    folders.append(package / self.API_FOLDER)
        return folders

    def _files(self) -> List[Path]:
        """Return every Python file of every ``api/`` folder that the rules cover, sorted."""
        files: List[Path] = []
        for folder in self._api_folders():
            for path in sorted(folder.rglob("*.py")):
                parts = path.relative_to(folder).parts[:-1]
                if not self.EXEMPT_FOLDERS.intersection(parts):
                    files.append(path)
        return files

    def _route_decorator(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> Optional[ast.Call]:
        """Return the route decorator of a function, or None when it is no endpoint."""
        for decorator in node.decorator_list:
            if not isinstance(decorator, ast.Call) or not isinstance(decorator.func, ast.Attribute):
                continue
            if isinstance(decorator.func.value, ast.Name) and decorator.func.attr in self.ROUTE_METHODS:
                return decorator
        return None

    def _endpoints(self, tree: ast.Module) -> List[Union[ast.FunctionDef, ast.AsyncFunctionDef]]:
        """Return the endpoints of a tree, the module-level functions with a route decorator."""
        return [
            node
            for node in tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and self._route_decorator(node) is not None
        ]

    def _imports(self, tree: ast.Module) -> Dict[str, str]:
        """Return the module of each name that the file imports with ``from ... import``."""
        modules: Dict[str, str] = {}
        for node in tree.body:
            if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                for alias in node.names:
                    modules[alias.asname or alias.name] = node.module
        return modules

    def _is_model(self, module: str, name: str) -> bool:
        """Return whether ``name`` of ``module`` is a Pydantic model of the models package."""
        if module != self.MODELS_PACKAGE and not module.startswith(f"{self.MODELS_PACKAGE}."):
            return False
        try:
            found = getattr(importlib.import_module(module), name)
        except (ImportError, AttributeError):
            return False
        return isinstance(found, type) and issubclass(found, BaseModel)

    def _is_model_name(self, node: ast.expr, imports: Dict[str, str]) -> bool:
        """Return whether an annotation is the name of an imported model."""
        return isinstance(node, ast.Name) and node.id in imports and self._is_model(imports[node.id], node.id)

    def _accepted(self, annotation: Optional[ast.expr], imports: Dict[str, str]) -> bool:
        """Return whether a return annotation is a model, a list of one, or ``None``."""
        if annotation is None:
            return False
        if isinstance(annotation, ast.Constant):
            return annotation.value is None
        if isinstance(annotation, ast.Subscript):
            container = annotation.value
            if isinstance(container, ast.Name) and container.id in self.LIST_NAMES:
                return self._is_model_name(annotation.slice, imports)
            return False
        return self._is_model_name(annotation, imports)

    def _returns_none(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Return whether the return annotation of a function is the constant ``None``."""
        return isinstance(node.returns, ast.Constant) and node.returns.value is None

    def _has_no_content(self, decorator: ast.Call) -> bool:
        """Return whether a route decorator sets the 204 status code."""
        for keyword in decorator.keywords:
            if keyword.arg != "status_code":
                continue
            value = keyword.value
            if isinstance(value, ast.Constant) and value.value == self.NO_CONTENT:
                return True
            if isinstance(value, ast.Attribute) and value.attr == self.NO_CONTENT_NAME:
                return True
        return False

    def _builds_a_response(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Return whether the body of a function calls a ``*Response``."""
        for child in ast.walk(node):
            if not isinstance(child, ast.Call):
                continue
            function = child.func
            name = ""
            if isinstance(function, ast.Name):
                name = function.id
            elif isinstance(function, ast.Attribute):
                name = function.attr
            if name.endswith("Response"):
                return True
        return False

    def _where(self, path: Path, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> str:
        """Return the path relative to the root, the line of the def and the function name."""
        return f"{path.relative_to(self.root).as_posix()}:{node.lineno} {node.name}"

    ############################
    # Publicly Exposed Methods #
    ############################

    def endpoints_not_returning_a_model(self) -> List[str]:
        """Return each endpoint whose return annotation is no ``erp_models`` model, list of one, or ``None``."""
        found: List[str] = []
        for path in self._files():
            tree = self._parse(path)
            if tree is None:
                continue
            imports = self._imports(tree)
            for node in self._endpoints(tree):
                if not self._accepted(node.returns, imports):
                    found.append(self._where(path, node))
        return sorted(found)

    def endpoints_building_a_response(self) -> List[str]:
        """Return each endpoint whose body builds a ``*Response``."""
        found: List[str] = []
        for path in self._files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in self._endpoints(tree):
                if self._builds_a_response(node):
                    found.append(self._where(path, node))
        return sorted(found)

    def none_returns_without_no_content(self) -> List[str]:
        """Return each endpoint annotated ``-> None`` whose route decorator has no 204 status code."""
        found: List[str] = []
        for path in self._files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in self._endpoints(tree):
                decorator = self._route_decorator(node)
                if decorator is not None and self._returns_none(node) and not self._has_no_content(decorator):
                    found.append(self._where(path, node))
        return sorted(found)
