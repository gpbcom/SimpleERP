from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, Iterator, List

from tests.conventions.helpers import SKIPPED_FOLDERS


class UnionScanner:
    """The rule of ``AGENT.md`` that a union is written ``Union[...]`` or ``Optional[...]``, never ``X | Y``.

    Every Python file of the repository is read, the harness's included: the annotations of every signature and
    variable, string annotations, and the types given to ``isinstance``, ``issubclass`` and ``cast``. A ``|`` between
    two sets, two dictionaries or two numbers is left alone, since it is no type.

    Attributes:
        TYPE_CALLS (FrozenSet[str]): The calls whose arguments are types.
        root (Path): The repository tree read.
    """

    TYPE_CALLS: ClassVar[FrozenSet[str]] = frozenset({"isinstance", "issubclass", "cast"})

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _files(self) -> Iterator[Path]:
        for path in sorted(self.root.rglob("*.py")):
            if not SKIPPED_FOLDERS & set(path.relative_to(self.root).parts[:-1]):
                yield path

    def _types(self, tree: ast.Module) -> Iterator[ast.expr]:
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                arguments = node.args
                every = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]
                every += [argument for argument in (arguments.vararg, arguments.kwarg) if argument]
                yield from (argument.annotation for argument in every if argument.annotation)
                if node.returns:
                    yield node.returns
            elif isinstance(node, ast.AnnAssign):
                yield node.annotation
            elif isinstance(node, ast.TypeAlias):
                yield node.value
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in self.TYPE_CALLS:
                yield from node.args[1:] if node.func.id != "cast" else node.args[:1]

    def _has_pipe(self, annotation: ast.expr) -> bool:
        if isinstance(annotation, ast.Constant) and isinstance(annotation.value, str):
            try:
                annotation = ast.parse(annotation.value, mode="eval").body
            except SyntaxError:
                return False
        return any(isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr) for node in ast.walk(annotation))

    ############################
    # Publicly Exposed Methods #
    ############################

    def pipe_unions(self) -> List[str]:
        """Return every type written with ``|``, as ``<file>:<line>``."""
        found: List[str] = []
        for path in self._files():
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for annotation in self._types(tree):
                if self._has_pipe(annotation):
                    found.append(f"{path.relative_to(self.root).as_posix()}:{annotation.lineno}")
        return found
