from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, List, Optional, Set, Tuple

from tests.conventions.helpers import service_folders


class RouterClassScanner:
    """The router class rules of the ``api/v1/`` layer of a micro-service (D585), read from a tree.

    A ``ResourceRouter`` subclass is only in ``api/v1/routers/``, a router module holds no class, and
    ``api/v1/resource.py`` exists only while a subclass uses it. Each rule returns its offenders as texts, sorted, so
    that a test asserts the list is empty. Nothing is raised: a file that cannot be parsed is skipped.

    Attributes:
        ROUTER_BASE (str): The name of the base class that only ``api/v1/routers/`` may subclass.
        ROUTERS_FOLDER (Tuple[str, str, str]): The folders of a package that hold the subclasses.
        RESOURCE_FILE (str): The file of ``api/v1/`` that holds the base class.
        root (Path): The repository tree read.
    """

    ROUTER_BASE: ClassVar[str] = "ResourceRouter"
    ROUTERS_FOLDER: ClassVar[Tuple[str, str, str]] = ("api", "v1", "routers")
    RESOURCE_FILE: ClassVar[str] = "resource.py"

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

    def _packages(self) -> List[Path]:
        """Return the package folder of every service, sorted."""
        found: Set[Path] = set()
        for service in service_folders(self.root):
            source = service / "src"
            if source.is_dir():
                found.update(folder for folder in source.iterdir() if folder.is_dir())
        return sorted(found)

    def _is_router_subclass(self, node: ast.ClassDef) -> bool:
        """Return whether a class has a base named after the router base class."""
        for base in node.bases:
            if isinstance(base, ast.Name) and base.id == self.ROUTER_BASE:
                return True
            if isinstance(base, ast.Attribute) and base.attr == self.ROUTER_BASE:
                return True
        return False

    def _holds_router(self, tree: ast.Module) -> bool:
        """Return whether a module assigns ``router`` at its top level."""
        for node in tree.body:
            if isinstance(node, ast.Assign):
                if any(isinstance(target, ast.Name) and target.id == "router" for target in node.targets):
                    return True
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "router":
                return True
        return False

    def _subclasses(self, package: Path, inside: bool) -> List[Tuple[Path, ast.ClassDef]]:
        """Return the router subclasses of a package, inside or outside its routers folder."""
        routers = package.joinpath(*self.ROUTERS_FOLDER)
        found: List[Tuple[Path, ast.ClassDef]] = []
        for path in sorted(package.rglob("*.py")):
            if path.is_relative_to(routers) != inside:
                continue
            tree = self._parse(path)
            if tree is None:
                continue
            for node in ast.walk(tree):
                if isinstance(node, ast.ClassDef) and self._is_router_subclass(node):
                    found.append((path, node))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def misplaced_router_classes(self) -> List[str]:
        """Return each ``ResourceRouter`` subclass outside ``api/v1/routers/``."""
        found: List[str] = []
        for package in self._packages():
            for path, node in self._subclasses(package, inside=False):
                found.append(f"{self._where(path, node.lineno)} {node.name}")
        return sorted(found)

    def router_modules_with_classes(self) -> List[str]:
        """Return each module-level class of a router module of ``api/v1/``, ``routers/`` left out."""
        found: List[str] = []
        for package in self._packages():
            version = package / self.ROUTERS_FOLDER[0] / self.ROUTERS_FOLDER[1]
            routers = package.joinpath(*self.ROUTERS_FOLDER)
            if not version.is_dir():
                continue
            for path in sorted(version.rglob("*.py")):
                if path.is_relative_to(routers):
                    continue
                tree = self._parse(path)
                if tree is None or not self._holds_router(tree):
                    continue
                for node in tree.body:
                    if isinstance(node, ast.ClassDef):
                        found.append(f"{self._where(path, node.lineno)} {node.name}")
        return sorted(found)

    def unused_resource_bases(self) -> List[str]:
        """Return each ``api/v1/resource.py`` whose ``routers/`` folder holds no subclass."""
        found: List[str] = []
        for package in self._packages():
            resource = package / self.ROUTERS_FOLDER[0] / self.ROUTERS_FOLDER[1] / self.RESOURCE_FILE
            if resource.is_file() and not self._subclasses(package, inside=True):
                found.append(resource.relative_to(self.root).as_posix())
        return sorted(found)
