from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Set

from tests.conventions.docstrings.completeness.docstring_completeness_scanner import DocstringCompletenessScanner
from tests.conventions.docstrings.docstring_section_scanner import DocstringSectionScanner


class DocstringBacklogScanner:
    """The docstring rule of the tests (AGENT.md, Tests): every class, function and method of a test file has one.

    Attributes:
        ROOTS (FrozenSet[str]): The top folders whose ``tests`` folders are read.
        SKIPPED (FrozenSet[str]): The names of the folders never read.
        BACKLOG (str): The path of the list of the files written before the rule.
        root (Path): The repository tree read.

    Notes:
        - The docstrings are held to the rules of ``src/``: Google sections, with ``Args``, ``Returns`` and ``Raises``.
        - **A file of the backlog is not judged, and the backlog only shrinks**: ``stale_entries`` reports an entry
          whose file is gone or is now documented, so that its line is removed.
    """

    ROOTS: ClassVar[FrozenSet[str]] = frozenset({"backend", "plugins", "qa", "sdk", "tests"})
    SKIPPED: ClassVar[FrozenSet[str]] = frozenset({".venv", "__pycache__", "node_modules"})
    BACKLOG: ClassVar[str] = "tests/conventions/docstrings/backlog/backlog.txt"

    def __init__(self, root: Path) -> None:
        """Create the scanner.

        Args:
            root (Path): The repository tree to read.
        """
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _files(self) -> List[str]:
        """List the Python files of every ``tests`` folder.

        Returns:
            List[str]: Their paths from the root, sorted.
        """
        found: Set[str] = set()
        for name in self.ROOTS:
            for path in (self.root / name).rglob("*.py"):
                parts = path.relative_to(self.root).parts
                if "tests" in parts[:-1] and not self.SKIPPED.intersection(parts):
                    found.add("/".join(parts))
        return sorted(found)

    def _backlog(self) -> List[str]:
        """Read the paths of the backlog.

        Returns:
            List[str]: One path per line, or nothing when the tree has no backlog.
        """
        path = self.root / self.BACKLOG
        if not path.is_file():
            return []
        lines = path.read_text(encoding="utf-8").splitlines()
        return [line.strip() for line in lines if line.strip() and not line.startswith("#")]

    def _parse(self, relative: str) -> Optional[ast.Module]:
        """Parse a file.

        Args:
            relative (str): Its path from the root.

        Returns:
            Optional[ast.Module]: Its syntax tree, or ``None`` when it is no valid Python.
        """
        try:
            return ast.parse((self.root / relative).read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError, ValueError):
            return None

    def _breaches(self, relative: str) -> List[str]:
        """Judge the docstrings of one file.

        Args:
            relative (str): Its path from the root.

        Returns:
            List[str]: One text per missing, incomplete or badly shaped docstring.
        """
        tree = self._parse(relative)
        if tree is None:
            return []
        completeness = DocstringCompletenessScanner(self.root)
        found = [
            f"{relative}:{node.lineno} {node.name}: no docstring"
            for node in ast.walk(tree)
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
            and not ast.get_docstring(node)
            and not (isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and completeness._is_overload(node))
        ]
        path = self.root / relative
        found.extend(completeness._report(path, tree))
        found.extend(DocstringSectionScanner(self.root)._report(path, tree))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def undocumented(self) -> List[str]:
        """List the docstring breaches of the test files that are not in the backlog.

        Returns:
            List[str]: One text per breach, sorted, and nothing when every file follows the rule.
        """
        backlog = set(self._backlog())
        return sorted(breach for path in self._files() if path not in backlog for breach in self._breaches(path))

    def stale_entries(self) -> List[str]:
        """List the lines of the backlog to remove.

        Returns:
            List[str]: The entries listed twice, whose file is gone, or whose file now follows the rule.
        """
        entries = self._backlog()
        files = set(self._files())
        stale = {path for path in entries if entries.count(path) > 1 or path not in files}
        return sorted(stale | {path for path in set(entries) - stale if not self._breaches(path)})
