from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple, Union

from tests.conventions.helpers import service_folders


class TagScanner:
    """The tag rules of the ``api/`` layer of a micro-service (D586, rule 1), read from a tree.

    Every endpoint carries exactly one tag, in kebab case (D583), named in the ``TAGS`` of the service's
    ``AppFactory``. Each rule returns its offenders as texts, sorted, so that a test asserts the list is empty.
    Nothing is raised: a file that cannot be parsed is skipped.

    Attributes:
        KEBAB_CASE (re.Pattern[str]): The pattern of a tag.
        ROUTE_METHODS (FrozenSet[str]): The router methods that make a function an endpoint.
        APP_FILE (str): The file of ``api/`` that holds the application factory.
        APP_CLASS (str): The class of the application factory.
        TAGS_NAME (str): The attribute of the application factory that lists the tags.
        API_FOLDER (str): The folder of a package that holds the endpoints.
        ROUTER_CLASS (str): The class whose call makes a router.
        root (Path): The repository tree read.
    """

    KEBAB_CASE: ClassVar[re.Pattern[str]] = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset(
        {"get", "post", "put", "patch", "delete", "head", "options", "api_route"}
    )
    APP_FILE: ClassVar[str] = "app.py"
    APP_CLASS: ClassVar[str] = "AppFactory"
    TAGS_NAME: ClassVar[str] = "TAGS"
    API_FOLDER: ClassVar[str] = "api"
    ROUTER_CLASS: ClassVar[str] = "APIRouter"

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

    def _tag_strings(self, call: ast.Call) -> List[Tuple[int, str]]:
        """Return the line and text of each string of the ``tags`` keyword of a call."""
        found: List[Tuple[int, str]] = []
        for keyword in call.keywords:
            if keyword.arg != "tags" or not isinstance(keyword.value, (ast.List, ast.Tuple)):
                continue
            for element in keyword.value.elts:
                if isinstance(element, ast.Constant) and isinstance(element.value, str):
                    found.append((element.lineno, element.value))
        return found

    def _is_router_call(self, call: ast.Call) -> bool:
        """Return whether a call builds an ``APIRouter``."""
        function = call.func
        if isinstance(function, ast.Name):
            return function.id == self.ROUTER_CLASS
        return isinstance(function, ast.Attribute) and function.attr == self.ROUTER_CLASS

    def _route_decorator(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> Optional[ast.Call]:
        """Return the route decorator of a function, or None when it is no endpoint."""
        for decorator in node.decorator_list:
            if not isinstance(decorator, ast.Call) or not isinstance(decorator.func, ast.Attribute):
                continue
            if isinstance(decorator.func.value, ast.Name) and decorator.func.attr in self.ROUTE_METHODS:
                return decorator
        return None

    def _router_tags(self, tree: ast.Module) -> Dict[str, List[str]]:
        """Return the tags of each module-level router of a tree, by variable name."""
        routers: Dict[str, List[str]] = {}
        for node in tree.body:
            if not isinstance(node, ast.Assign) or not isinstance(node.value, ast.Call):
                continue
            if not self._is_router_call(node.value):
                continue
            for target in node.targets:
                if isinstance(target, ast.Name):
                    routers[target.id] = [text for _, text in self._tag_strings(node.value)]
        return routers

    def _endpoint_tags(self, tree: ast.Module) -> List[Tuple[Union[ast.FunctionDef, ast.AsyncFunctionDef], List[str]]]:
        """Return each endpoint of a tree with its tags, the router's then the decorator's."""
        routers = self._router_tags(tree)
        found: List[Tuple[Union[ast.FunctionDef, ast.AsyncFunctionDef], List[str]]] = []
        for node in tree.body:
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            decorator = self._route_decorator(node)
            if decorator is None:
                continue
            name = ""
            if isinstance(decorator.func, ast.Attribute) and isinstance(decorator.func.value, ast.Name):
                name = decorator.func.value.id
            tags = list(routers.get(name, [])) + [text for _, text in self._tag_strings(decorator)]
            found.append((node, tags))
        return found

    def _class_assignment(self, statement: ast.stmt) -> Tuple[Optional[ast.expr], str]:
        """Return the value and the name of a class-level assignment, or None and an empty name."""
        if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
            return statement.value, statement.target.id
        if isinstance(statement, ast.Assign) and len(statement.targets) == 1:
            target = statement.targets[0]
            if isinstance(target, ast.Name):
                return statement.value, target.id
        return None, ""

    def _entry_name(self, entry: ast.expr) -> List[Tuple[int, str]]:
        """Return the line and text of the ``name`` key of one tag entry."""
        found: List[Tuple[int, str]] = []
        if not isinstance(entry, ast.Dict):
            return found
        for key, value in zip(entry.keys, entry.values, strict=True):
            named = isinstance(key, ast.Constant) and key.value == "name"
            if named and isinstance(value, ast.Constant) and isinstance(value.value, str):
                found.append((value.lineno, value.value))
        return found

    def _app_tag_names(self, folder: Path) -> Tuple[Optional[Path], List[Tuple[int, str]]]:
        """Return the application file of an ``api/`` folder and the name of each tag of its ``TAGS``."""
        path = folder / self.APP_FILE
        tree = self._parse(path) if path.is_file() else None
        if tree is None:
            return None, []
        names: List[Tuple[int, str]] = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef) or node.name != self.APP_CLASS:
                continue
            for statement in node.body:
                value, target = self._class_assignment(statement)
                if target != self.TAGS_NAME or not isinstance(value, (ast.List, ast.Tuple)):
                    continue
                for entry in value.elts:
                    names.extend(self._entry_name(entry))
        return path, names

    ############################
    # Publicly Exposed Methods #
    ############################

    def tags_not_in_kebab_case(self) -> List[str]:
        """Return each tag of a router, a decorator or ``AppFactory.TAGS`` that is not in kebab case."""
        found: List[str] = []
        for folder in self._api_folders():
            for path in sorted(folder.rglob("*.py")):
                tree = self._parse(path)
                if tree is None:
                    continue
                for node in ast.walk(tree):
                    if not isinstance(node, ast.Call):
                        continue
                    for line, text in self._tag_strings(node):
                        if not self.KEBAB_CASE.match(text):
                            found.append(f"{self._where(path, line)} {text!r}")
            app, names = self._app_tag_names(folder)
            for line, text in names:
                if app is not None and not self.KEBAB_CASE.match(text):
                    found.append(f"{self._where(app, line)} {text!r}")
        return sorted(set(found))

    def endpoints_without_one_tag(self) -> List[str]:
        """Return each endpoint whose tags, its router's and its decorator's together, are not exactly one."""
        found: List[str] = []
        for folder in self._api_folders():
            for path in sorted(folder.rglob("*.py")):
                tree = self._parse(path)
                if tree is None:
                    continue
                for node, tags in self._endpoint_tags(tree):
                    if len(tags) != 1:
                        found.append(f"{self._where(path, node.lineno)} {node.name} has {len(tags)} tags")
        return sorted(found)

    def tags_missing_from_app_tags(self) -> List[str]:
        """Return each tag of an endpoint that is no ``name`` of the service's ``AppFactory.TAGS``."""
        found: List[str] = []
        for folder in self._api_folders():
            _, names = self._app_tag_names(folder)
            known: Set[str] = {text for _, text in names}
            for path in sorted(folder.rglob("*.py")):
                tree = self._parse(path)
                if tree is None:
                    continue
                for node, tags in self._endpoint_tags(tree):
                    found.extend(f"{self._where(path, node.lineno)} {tag!r}" for tag in tags if tag not in known)
        return sorted(found)
