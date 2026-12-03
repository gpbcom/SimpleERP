from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Set, Tuple, Union

from tests.conventions.harness.harness_files import HarnessFiles
from tests.conventions.helpers import service_folders, source_folders


class EndpointScanner:
    """The endpoint rules of the ``api/`` layer of a micro-service (D576, "Endpoints and docstrings"), read from a tree.

    An endpoint is a module-level function of a file under ``<service>/src/<pkg>/api/`` decorated with a route method
    of a router. It is ``async``, and its docstring holds a description, a form feed line, then Google sections only.
    A form feed is nowhere else. Each rule returns its offenders as ``path:line reason`` texts, sorted, so that a test
    asserts the list is empty. Nothing is raised: a file that cannot be parsed is skipped.

    Attributes:
        ROUTE_METHODS (FrozenSet[str]): The router methods that make a function an endpoint.
        FORM_FEED (str): The character that stands alone on the line that ends an endpoint's description.
        GOOGLE_SECTIONS (Tuple[str, ...]): The section headers allowed after the form feed.
        API_FOLDER (str): The folder of a package that holds the endpoints.
        INDENT_CHARACTERS (str): The characters that indent a line, which a form feed is not.
        root (Path): The repository tree read.
    """

    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset(
        {"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"}
    )
    FORM_FEED: ClassVar[str] = "\f"
    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = ("Attributes:", "Args:", "Returns:", "Yields:", "Raises:", "Notes:")
    API_FOLDER: ClassVar[str] = "api"
    INDENT_CHARACTERS: ClassVar[str] = " \t"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _where(self, path: Path, line: int) -> str:
        """Return the path of a file relative to the root, with a line."""
        return f"{path.relative_to(self.root).as_posix()}:{line}"

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the syntax tree of a file, or None when it cannot be read or parsed."""
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError, ValueError):
            return None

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

    def _is_route(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Return whether a function is decorated with a route method of a router."""
        for decorator in node.decorator_list:
            if not isinstance(decorator, ast.Call) or not isinstance(decorator.func, ast.Attribute):
                continue
            if isinstance(decorator.func.value, ast.Name) and decorator.func.attr in self.ROUTE_METHODS:
                return True
        return False

    def _endpoints(self, tree: ast.Module) -> List[Union[ast.FunctionDef, ast.AsyncFunctionDef]]:
        """Return the module-level functions of a tree that are endpoints."""
        found: List[Union[ast.FunctionDef, ast.AsyncFunctionDef]] = []
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and self._is_route(node):
                found.append(node)
        return found

    def _indent(self, line: str) -> int:
        """Return the number of leading spaces and tabs of a line."""
        return len(line) - len(line.lstrip(self.INDENT_CHARACTERS))

    def _docstring_problem(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> Optional[str]:
        """Return why the docstring of an endpoint breaches the shape, or None when it holds."""
        text = ast.get_docstring(node, clean=False)
        if text is None:
            return "The endpoint has no docstring."
        lines = text.split("\n")
        marks = [index for index, line in enumerate(lines) if line.strip(self.INDENT_CHARACTERS) == self.FORM_FEED]
        if not marks:
            return "The docstring has no form feed line."
        mark = marks[0]
        if not any(line.strip(self.INDENT_CHARACTERS) for line in lines[:mark]):
            return "The docstring has no description before the form feed."
        indent = self._indent(lines[mark])
        for line in lines[mark + 1 :]:
            if not line.strip() or self._indent(line) > indent:
                continue
            if line.strip() not in self.GOOGLE_SECTIONS:
                return f"The docstring holds {line.strip()!r} after the form feed, which is no Google section."
        return None

    def _form_feed_lines(self, tree: ast.Module, skipped: Set[int]) -> List[int]:
        """Return the line of each docstring of a tree that holds a form feed, but the nodes whose id is skipped."""
        found: List[int] = []
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if id(node) in skipped:
                continue
            text = ast.get_docstring(node, clean=False)
            if text is not None and self.FORM_FEED in text:
                found.append(1 if isinstance(node, ast.Module) else node.lineno)
        return found

    def _scanned_files(self) -> List[Path]:
        """Return the source files of every package and every harness file, tests left out, sorted."""
        files = {path for source in source_folders(self.root) for path in source.rglob("*.py")}
        files.update(HarnessFiles(self.root).all_files())
        return sorted(path for path in files if "tests" not in path.relative_to(self.root).parts)

    ############################
    # Publicly Exposed Methods #
    ############################

    def sync_endpoints(self) -> List[str]:
        """Return each endpoint written ``def`` instead of ``async def``."""
        found: List[str] = []
        for path in self._api_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in self._endpoints(tree):
                if isinstance(node, ast.FunctionDef):
                    found.append(f"{self._where(path, node.lineno)} The endpoint {node.name} must be async.")
        return sorted(found)

    def endpoint_docstrings_without_form_feed(self) -> List[str]:
        """Return each endpoint whose docstring breaches the description, form feed and sections shape."""
        found: List[str] = []
        for path in self._api_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in self._endpoints(tree):
                problem = self._docstring_problem(node)
                if problem:
                    found.append(f"{self._where(path, node.lineno)} {problem}")
        return sorted(found)

    def form_feeds_outside_endpoints(self) -> List[str]:
        """Return each docstring that holds a form feed without being an endpoint's."""
        api = set(self._api_files())
        found: List[str] = []
        for path in self._scanned_files():
            tree = self._parse(path)
            if tree is None:
                continue
            skipped = {id(node) for node in self._endpoints(tree)} if path in api else set()
            for line in self._form_feed_lines(tree, skipped):
                found.append(f"{self._where(path, line)} A form feed belongs only to the docstring of an endpoint.")
        return sorted(found)
