from __future__ import annotations

import ast
import importlib.util
import sys
from pathlib import Path
from typing import ClassVar, Dict, Iterator, List, Optional, Set, Tuple

from tests.conventions.helpers import SKIPPED_FOLDERS


class ImportGroupScanner:
    """The rule of ``AGENT.md`` that every import sits under the comment of its group.

    A file that writes the group comments (``# Standard library imports``, ``# Third-party imports``,
    ``# First-party imports``) has each top-level import under the comment of its own group: a module of Python's
    standard library, a module installed from a package index, or a module of the repository. Every package of the
    workspace (``erp_*``), the ``tests`` and ``backend`` namespaces, a relative import and a module of the repository
    loaded by path (a harness script) are first-party, whatever package imports them. A module that is not installed
    is first-party when the repository holds a module or a package of its name, and third-party otherwise, so that
    the verdict never depends on which packages the environment happens to hold.

    Attributes:
        STANDARD (str): The comment of the standard library imports.
        THIRD_PARTY (str): The comment of the third-party imports.
        FIRST_PARTY (str): The comment of the first-party imports.
        FIRST_PARTY_NAMESPACES (Tuple[str, ...]): The top-level names that are first-party wherever they are found.
        FIRST_PARTY_PREFIX (str): The prefix of every package of the workspace.
        root (Path): The repository tree read.
        groups (Dict[str, str]): The group found for each top-level module name, kept between files.
        local (Optional[Set[str]]): The names of the modules and packages of the repository, read once.
    """

    STANDARD: ClassVar[str] = "# Standard library imports"
    THIRD_PARTY: ClassVar[str] = "# Third-party imports"
    FIRST_PARTY: ClassVar[str] = "# First-party imports"
    FIRST_PARTY_NAMESPACES: ClassVar[Tuple[str, ...]] = ("tests", "backend", "common_storage_lib")
    FIRST_PARTY_PREFIX: ClassVar[str] = "erp_"

    def __init__(self, root: Path) -> None:
        self.root = root
        self.groups: Dict[str, str] = {}
        self.local: Optional[Set[str]] = None

    ############################
    # Internal Helpers Methods #
    ############################

    def _files(self) -> Iterator[Path]:
        for path in sorted(self.root.rglob("*.py")):
            if not SKIPPED_FOLDERS & set(path.relative_to(self.root).parts[:-1]):
                yield path

    def _local_names(self) -> Set[str]:
        if self.local is None:
            files = list(self._files())
            self.local = {path.stem for path in files} | {path.parent.name for path in files if path.stem == "__init__"}
        return self.local

    def _origin(self, name: str) -> Optional[Path]:
        try:
            spec = importlib.util.find_spec(name)
        except (ImportError, ValueError):
            return None
        if spec is None:
            return None
        if spec.origin and spec.origin not in ("built-in", "frozen"):
            return Path(spec.origin)
        locations = list(spec.submodule_search_locations or [])
        return Path(locations[0]) if locations else None

    def _group_of_module(self, name: str) -> str:
        if name not in self.groups:
            origin = self._origin(name)
            if name in sys.stdlib_module_names:
                group = self.STANDARD
            elif name in self.FIRST_PARTY_NAMESPACES or name.startswith(self.FIRST_PARTY_PREFIX):
                group = self.FIRST_PARTY
            elif origin is not None and "site-packages" in origin.parts:
                group = self.THIRD_PARTY
            elif origin is not None or name in self._local_names():
                group = self.FIRST_PARTY
            else:
                group = self.THIRD_PARTY
            self.groups[name] = group
        return self.groups[name]

    def _group_of(self, node: ast.stmt) -> Optional[str]:
        if isinstance(node, ast.ImportFrom):
            if node.level:
                return self.FIRST_PARTY
            if node.module == "__future__":
                return None
            return self._group_of_module(str(node.module).split(".")[0])
        if isinstance(node, ast.Import):
            return self._group_of_module(node.names[0].name.split(".")[0])
        return None

    def _comment_above(self, lines: List[str], line: int) -> Optional[str]:
        comments = (self.STANDARD, self.THIRD_PARTY, self.FIRST_PARTY)
        for text in reversed(lines[: line - 1]):
            if text.strip() in comments:
                return text.strip()
        return None

    ############################
    # Publicly Exposed Methods #
    ############################

    def misplaced_imports(self) -> List[str]:
        """Return every top-level import under another group's comment, as ``<file>:<line>: <group>``."""
        found: List[str] = []
        for path in self._files():
            text = path.read_text(encoding="utf-8")
            lines = text.splitlines()
            if not {self.STANDARD, self.THIRD_PARTY, self.FIRST_PARTY} & {line.strip() for line in lines}:
                continue
            for node in ast.parse(text).body:
                group = self._group_of(node)
                if group and self._comment_above(lines, node.lineno) != group:
                    found.append(f"{path.relative_to(self.root).as_posix()}:{node.lineno}: belongs under {group}")
        return found
