from __future__ import annotations

import ast
import inspect
import re
from pathlib import Path
from typing import ClassVar, List, Set, Tuple, Union

from tests.conventions.docstrings.docstring_section_scanner import DocstringSectionScanner


class DocstringCompletenessScanner:
    """The completeness rule (D576, Endpoints and docstrings): a docstring lists its Args, Returns and Raises.

    Every function and method that has a docstring, nested ones included, is read with ``ast`` from the files that
    ``DocstringSectionScanner`` discovers. Each of its parameters, ``self`` and ``cls`` apart, must be an entry of its
    ``Args:`` section, a ``return`` of a value needs ``Returns:`` (or ``Yields:``), and a ``raise`` needs ``Raises:``.
    A ``return``, ``yield`` or ``raise`` of a nested definition belongs to that definition. A return annotation other
    than ``None`` and ``NoReturn`` also needs ``Returns:``. A definition without a docstring is not judged, but for an
    ``@overload`` stub: ruff's D1 rules leave stubs out, so a stub without a docstring is reported here, and a stub's
    docstring is judged like any other.

    Attributes:
        SKIPPED_PARAMETERS (Tuple[str, ...]): The parameters that need no entry.
        NO_VALUE (Tuple[str, ...]): The return annotations of a function that returns no value.
        ENTRY (re.Pattern[str]): The start of an ``Args:`` entry, the parameter name.
        OVERLOAD (str): The name of the decorator of a stub, which must have its own docstring.
        root (Path): The repository tree read.
    """

    SKIPPED_PARAMETERS: ClassVar[Tuple[str, ...]] = ("self", "cls")
    NO_VALUE: ClassVar[Tuple[str, ...]] = ("None", "NoReturn")
    ENTRY: ClassVar[re.Pattern[str]] = re.compile(r"^\*{0,2}(\w+)")
    OVERLOAD: ClassVar[str] = "overload"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _parameters(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> List[str]:
        """Return the names of the parameters of a function that need an entry, in signature order."""
        arguments = node.args
        every = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]
        names = [argument.arg for argument in every]
        if arguments.vararg is not None:
            names.append(arguments.vararg.arg)
        if arguments.kwarg is not None:
            names.append(arguments.kwarg.arg)
        return [name for name in names if name not in self.SKIPPED_PARAMETERS]

    def _own_statements(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> List[ast.AST]:
        """Return every node of a function's body that is not inside a nested definition."""
        found: List[ast.AST] = []
        pending: List[ast.AST] = list(node.body)
        while pending:
            current = pending.pop()
            found.append(current)
            if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
                continue
            pending.extend(ast.iter_child_nodes(current))
        return found

    def _section_lines(self, lines: List[str], header: str) -> List[str]:
        """Return the lines indented under a section header of a cleaned docstring, empty when it has none."""
        if header not in [line.rstrip() for line in lines]:
            return []
        found: List[str] = []
        for line in lines[[line.rstrip() for line in lines].index(header) + 1 :]:
            if line.strip() and not line[0].isspace():
                break
            found.append(line)
        return found

    def _documented(self, lines: List[str]) -> Set[str]:
        """Return the parameter names listed as entries of the ``Args:`` section."""
        body = [line for line in self._section_lines(lines, "Args:") if line.strip()]
        if not body:
            return set()
        indent = len(body[0]) - len(body[0].lstrip())
        names: Set[str] = set()
        for line in body:
            if len(line) - len(line.lstrip()) != indent:
                continue
            match = self.ENTRY.match(line.strip())
            if match:
                names.add(match.group(1))
        return names

    def _breaches(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef], docstring: str) -> List[str]:
        """Return the breaches of one documented function, as ``<section>: <what>`` texts."""
        lines = inspect.cleandoc(docstring).split("\n")
        headers = {line.rstrip() for line in lines}
        own = self._own_statements(node)
        found: List[str] = []
        missing = [name for name in self._parameters(node) if name not in self._documented(lines)]
        if missing:
            found.append(f"Args: missing {', '.join(missing)}")
        annotation = ast.unparse(node.returns) if node.returns is not None else "None"
        returns = annotation not in self.NO_VALUE or any(
            (isinstance(item, ast.Return) and item.value is not None) or isinstance(item, (ast.Yield, ast.YieldFrom))
            for item in own
        )
        if returns and "Returns:" not in headers and "Yields:" not in headers:
            found.append("Returns: missing")
        if any(isinstance(item, ast.Raise) for item in own) and "Raises:" not in headers:
            found.append("Raises: missing")
        return found

    def _is_overload(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Return whether a function is an ``@overload`` stub, decorated ``overload`` or ``typing.overload``."""
        for decorator in node.decorator_list:
            if (isinstance(decorator, ast.Name) and decorator.id == self.OVERLOAD) or (
                isinstance(decorator, ast.Attribute) and decorator.attr == self.OVERLOAD
            ):
                return True
        return False

    def _report(self, path: Path, tree: ast.Module) -> List[str]:
        """Return one text per breach of every documented function of a parsed file."""
        found: List[str] = []
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            place = f"{path.relative_to(self.root).as_posix()}:{node.lineno} {node.name}"
            docstring = ast.get_docstring(node, clean=False)
            if docstring is None:
                if self._is_overload(node):
                    found.append(f"{place}: docstring: missing on an overload")
                continue
            found.extend(f"{place}: {breach}" for breach in self._breaches(node, docstring))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def incomplete_docstrings(self) -> List[str]:
        """Return one text per missing Args entry, Returns or Raises of a documented function or method.

        Returns:
            List[str]: ``<path>:<line> <name>: <section>: missing <what>``, sorted, and empty when clean.
        """
        found: List[str] = []
        for path in DocstringSectionScanner(self.root)._files():
            found.extend(self._report(path, ast.parse(path.read_text(encoding="utf-8"))))
        return sorted(found)
