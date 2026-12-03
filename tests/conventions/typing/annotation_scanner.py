from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, Iterator, List, Optional, Set

from tests.conventions.harness.harness_files import HarnessFiles
from tests.conventions.helpers import FORCED_ANNOTATIONS, SKIPPED_FOLDERS, package_test_folders, source_folders


class AnnotationScanner:
    """The rule of ``AGENT.md`` that ``Any`` and ``object`` are never written in a type annotation (D577).

    The ``src/`` and ``tests/`` folders of every package, the repository's ``tests/`` and every harness file are read:
    the annotations of every parameter, return and annotated assignment, bare, dotted, inside a subscript or inside a
    string annotation. Base classes and values are no annotation and are never reported.

    Attributes:
        BANNED (FrozenSet[str]): The names no annotation may use.
        LITERAL (str): The subscript whose strings are values, not types.
        root (Path): The repository tree read.
        forced (FrozenSet[str]): The functions whose parameters and return a third party forces to use a banned name.
    """

    BANNED: ClassVar[FrozenSet[str]] = frozenset({"Any", "object"})
    LITERAL: ClassVar[str] = "Literal"

    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None:
        self.root = root
        self.forced = FORCED_ANNOTATIONS if forced is None else forced

    ############################
    # Internal Helpers Methods #
    ############################

    def _files(self) -> List[Path]:
        folders = [*source_folders(self.root), *package_test_folders(self.root)]
        found: Set[Path] = {path for folder in folders for path in folder.rglob("*.py")}
        found.update(HarnessFiles(self.root).all_files())
        return sorted(path for path in found if not SKIPPED_FOLDERS & set(path.relative_to(self.root).parts[:-1]))

    def _signature(self, node: ast.AST) -> Iterator[ast.expr]:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) or node.name in self.forced:
            return
        arguments = node.args
        every = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]
        every += [argument for argument in (arguments.vararg, arguments.kwarg) if argument]
        yield from (argument.annotation for argument in every if argument.annotation)
        if node.returns:
            yield node.returns

    def _annotations(self, tree: ast.Module) -> Iterator[ast.expr]:
        for node in ast.walk(tree):
            if isinstance(node, ast.AnnAssign):
                yield node.annotation
            else:
                yield from self._signature(node)

    def _names(self, annotation: ast.expr) -> bool:
        if isinstance(annotation, ast.Constant):
            if not isinstance(annotation.value, str):
                return False
            try:
                return self._names(ast.parse(annotation.value, mode="eval").body)
            except SyntaxError:
                return False
        if isinstance(annotation, ast.Name):
            return annotation.id in self.BANNED
        if isinstance(annotation, ast.Attribute):
            return annotation.attr in self.BANNED
        if isinstance(annotation, ast.Subscript):
            value = annotation.value
            literal = (isinstance(value, ast.Name) and value.id == self.LITERAL) or (
                isinstance(value, ast.Attribute) and value.attr == self.LITERAL
            )
            return self._names(value) or (not literal and self._names(annotation.slice))
        return any(self._names(child) for child in ast.iter_child_nodes(annotation) if isinstance(child, ast.expr))

    ############################
    # Publicly Exposed Methods #
    ############################

    def any_or_object_annotations(self) -> List[str]:
        """Return every annotation that names ``Any`` or ``object``, as ``<file>:<line> <annotation>``, sorted."""
        found: List[str] = []
        for path in self._files():
            tree = ast.parse(path.read_text(encoding="utf-8"))
            relative = path.relative_to(self.root).as_posix()
            found.extend(
                f"{relative}:{annotation.lineno} {ast.unparse(annotation)}"
                for annotation in self._annotations(tree)
                if self._names(annotation)
            )
        return sorted(found)
