from __future__ import annotations

import ast
import inspect
from pathlib import Path
from typing import ClassVar, List, Optional, Set, Tuple, Union

from tests.conventions.harness.harness_files import HarnessFiles
from tests.conventions.helpers import source_folders


class DocstringSectionScanner:
    """The docstring rule (D576, Endpoints and docstrings): a summary line, then only Google sections.

    Every module, class, function and method docstring, nested ones included, of the ``src/`` folders of every package
    and of every harness file is read with ``ast``, and its indentation with ``inspect.cleandoc``. After the summary
    line, a line at the docstring's own indentation must be a section header, and the lines indented under a header
    belong to it. An endpoint's docstring may hold its OpenAPI description before a form feed line.

    Attributes:
        GOOGLE_SECTIONS (Tuple[str, ...]): The section headers a docstring may hold after its summary.
        FORM_FEED (str): The line that ends an endpoint's OpenAPI description.
        MAX_LINE (int): The length an offending line is cut to in a report.
        root (Path): The repository tree read.
    """

    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = ("Attributes:", "Args:", "Returns:", "Yields:", "Raises:", "Notes:")
    FORM_FEED: ClassVar[str] = "\f"
    MAX_LINE: ClassVar[int] = 60

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _files(self) -> List[Path]:
        """Return the source files of every package and the harness files, without any tests folder."""
        found: Set[Path] = set()
        for folder in source_folders(self.root):
            found.update(folder.rglob("*.py"))
        found.update(HarnessFiles(self.root).all_files())
        return sorted(path for path in found if "tests" not in path.relative_to(self.root).parts)

    def _offender(self, docstring: str) -> Optional[Tuple[int, str]]:
        """Return the index and text of the first line outside the Google sections, or None when there is none."""
        lines = inspect.cleandoc(docstring).split("\n")
        start = 1
        for index, line in enumerate(lines):
            if line.strip(" \t") == self.FORM_FEED:
                start = index + 1
                break
        for index in range(start, len(lines)):
            line = lines[index]
            if line.strip() and not line[0].isspace() and line.strip() not in self.GOOGLE_SECTIONS:
                return index, line.strip()
        return None

    def _report(self, path: Path, tree: ast.Module) -> List[str]:
        """Return one text per docstring of a parsed file that holds prose outside the Google sections."""
        found: List[str] = []
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for statement, text in self._docstring_statements(node):
                offender = self._offender(text)
                if offender is not None:
                    found.append(self._text(path, node, statement, offender))
        return found

    def _docstring_statements(
        self, node: Union[ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef]
    ) -> List[Tuple[ast.Expr, str]]:
        """Return the string statements read as the docstring of a node.

        Returns:
            List[Tuple[ast.Expr, str]]: The first statement when it is a string, and for a module the string that
                follows its ``from __future__`` import, where the file shape puts it.
        """
        found: List[Tuple[ast.Expr, str]] = []
        for index, statement in enumerate(node.body[:2]):
            if not (
                isinstance(statement, ast.Expr)
                and isinstance(statement.value, ast.Constant)
                and isinstance(statement.value.value, str)
            ):
                continue
            after_future = (
                index == 1
                and isinstance(node, ast.Module)
                and isinstance(node.body[0], ast.ImportFrom)
                and node.body[0].module == "__future__"
            )
            if index == 0 or after_future:
                found.append((statement, str(statement.value.value)))
        return found

    def _text(
        self,
        path: Path,
        node: Union[ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef],
        statement: ast.Expr,
        offender: Tuple[int, str],
    ) -> str:
        """Return the report of one offending docstring: its place, its owner and its first offending line."""
        name = "module" if isinstance(node, ast.Module) else node.name
        first = statement.lineno
        return f"{path.relative_to(self.root).as_posix()}:{first + offender[0]} {name}: {offender[1][: self.MAX_LINE]}"

    ############################
    # Publicly Exposed Methods #
    ############################

    def prose_outside_sections(self) -> List[str]:
        """Return one text per docstring that holds a line after its summary that is not a Google section.

        Returns:
            List[str]: ``<path>:<line> <name>: <first offending line>``, sorted, and empty when clean.
        """
        found: List[str] = []
        for path in self._files():
            found.extend(self._report(path, ast.parse(path.read_text(encoding="utf-8"))))
        return sorted(found)
