from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Set, Tuple

from tests.conventions.helpers import service_folders
from tests.conventions.logs.log_scanner import FunctionNode, LogScanner


class EndpointLogScanner(LogScanner):
    """The rule of D576 that an endpoint of the ``api/`` layer logs at INFO what it did.

    An endpoint is a module-level function decorated with a route method of a router, or a method of a class that is
    registered through ``add_api_route``. One that holds no INFO log call is a breach.

    Attributes:
        ROUTE_METHODS (FrozenSet[str]): The router methods that make a decorated function an endpoint.
        REGISTER_METHOD (str): The method that registers a handler on a router.
        API_FOLDER (str): The folder of a package that holds the endpoints.
        INFO_METHODS (FrozenSet[str]): The logger methods that count as an INFO log.
        ENDPOINT_KEYWORD (str): The keyword of ``add_api_route`` that names the handler.
        ENDPOINT_POSITION (int): The position of the handler among the positional arguments of ``add_api_route``.
    """

    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset(
        {"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"}
    )
    REGISTER_METHOD: ClassVar[str] = "add_api_route"
    API_FOLDER: ClassVar[str] = "api"
    INFO_METHODS: ClassVar[FrozenSet[str]] = frozenset({"info"})
    ENDPOINT_KEYWORD: ClassVar[str] = "endpoint"
    ENDPOINT_POSITION: ClassVar[int] = 1

    ############################
    # Internal Helpers Methods #
    ############################

    def _api_files(self) -> List[Path]:
        """Return the Python files under the ``api/`` folder of each package of each service, sorted."""
        files: Set[Path] = set()
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(folder for folder in source.iterdir() if folder.is_dir()):
                api = package / self.API_FOLDER
                if api.is_dir():
                    files.update(api.rglob("*.py"))
        return sorted(files)

    def _is_route(self, node: FunctionNode) -> bool:
        """Return whether a function is decorated with ``@<name>.<route method>(...)``."""
        for decorator in node.decorator_list:
            if (
                isinstance(decorator, ast.Call)
                and isinstance(decorator.func, ast.Attribute)
                and isinstance(decorator.func.value, ast.Name)
                and decorator.func.attr in self.ROUTE_METHODS
            ):
                return True
        return False

    def _handler_name(self, call: ast.Call) -> str:
        """Return the method named ``self.<method>`` as the handler of an ``add_api_route`` call, or an empty text."""
        handler = None
        if len(call.args) > self.ENDPOINT_POSITION:
            handler = call.args[self.ENDPOINT_POSITION]
        for keyword in call.keywords:
            if keyword.arg == self.ENDPOINT_KEYWORD:
                handler = keyword.value
        if isinstance(handler, ast.Attribute) and isinstance(handler.value, ast.Name) and handler.value.id == "self":
            return handler.attr
        return ""

    def _registered(self, node: ast.ClassDef) -> Set[str]:
        """Return the names of the methods of a class that are registered with ``add_api_route`` inside it."""
        names: Set[str] = set()
        for child in ast.walk(node):
            if (
                isinstance(child, ast.Call)
                and isinstance(child.func, ast.Attribute)
                and child.func.attr == self.REGISTER_METHOD
            ):
                names.add(self._handler_name(child))
        names.discard("")
        return names

    def _endpoints(self, tree: ast.Module) -> List[Tuple[str, FunctionNode]]:
        """Return the endpoints of a tree with their qualified names."""
        found: List[Tuple[str, FunctionNode]] = []
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and self._is_route(node):
                found.append((node.name, node))
            elif isinstance(node, ast.ClassDef):
                registered = self._registered(node)
                for child in node.body:
                    if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)) and child.name in registered:
                        found.append((f"{node.name}.{child.name}", child))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def breaches(self, under: str = "") -> List[str]:
        """Return each endpoint that logs nothing at INFO, sorted.

        Args:
            under (str): Keep only the files whose path relative to the root starts with it, all of them when empty.

        Returns:
            One ``<path>:<line> <qualified name>: the endpoint logs nothing at INFO`` text per breach.
        """
        found: List[str] = []
        for path in self._api_files():
            tree = self._parse(path)
            if tree is None or not self._kept(path, under):
                continue
            for name, node in self._endpoints(tree):
                if not self._has_log_call(node, self.INFO_METHODS):
                    found.append(f"{self._where(path, node.lineno)} {name}: the endpoint logs nothing at INFO")
        return sorted(found)
