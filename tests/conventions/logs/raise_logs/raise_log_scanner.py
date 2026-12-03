from __future__ import annotations

import ast
from typing import ClassVar, FrozenSet, List, Tuple

from tests.conventions.logs.log_scanner import LogScanner


class RaiseLogScanner(LogScanner):
    """The rule of ``AGENT.md``, "Logging", that a failure path logs at ERROR just before it raises.

    A ``raise`` is a breach when no earlier statement of the statement list that holds it is a log call at ERROR or
    above. The list is a function body or the body of an ``if``, loop, ``with``, ``try``, handler or ``match`` case.
    Left out: ``raise self._unsupported(...)``, the raises of an abstract function and the methods of a data holder.

    Attributes:
        UNSUPPORTED_HELPER (str): The helper that logs at ERROR and returns the error it is raised with.
        EXEMPT_DECORATORS (FrozenSet[str]): The decorators that leave the raises of a function out.
        BLOCK_FIELDS (Tuple[str, ...]): The fields of a statement that hold a statement list.
        NESTED_FIELDS (Tuple[str, ...]): The fields of a statement that hold handlers or cases, each with a body.
    """

    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod"})
    BLOCK_FIELDS: ClassVar[Tuple[str, ...]] = ("body", "orelse", "finalbody")
    NESTED_FIELDS: ClassVar[Tuple[str, ...]] = ("handlers", "cases")

    ############################
    # Internal Helpers Methods #
    ############################

    def _is_unsupported(self, node: ast.Raise) -> bool:
        """Return whether a raise is ``raise self._unsupported(...)``."""
        return isinstance(node.exc, ast.Call) and self._name_of(node.exc.func) == self.UNSUPPORTED_HELPER

    def _blocks(self, node: ast.stmt) -> List[List[ast.stmt]]:
        """Return the statement lists held by a statement, those of nested functions and classes left out."""
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            return []
        blocks: List[List[ast.stmt]] = []
        for field in self.BLOCK_FIELDS:
            block = getattr(node, field, None)
            if isinstance(block, list):
                blocks.append(block)
        for field in self.NESTED_FIELDS:
            for item in getattr(node, field, None) or []:
                blocks.append(item.body)
        return blocks

    def _unlogged_raises(self, block: List[ast.stmt]) -> List[ast.Raise]:
        """Return the raises of a statement list, and of the lists below it, with no ERROR log before them."""
        found: List[ast.Raise] = []
        logged = False
        for statement in block:
            if isinstance(statement, ast.Raise):
                if not logged and not self._is_unsupported(statement):
                    found.append(statement)
            elif isinstance(statement, ast.Expr) and self._is_log_call(statement.value, self.ERROR_METHODS):
                logged = True
            for nested in self._blocks(statement):
                found.extend(self._unlogged_raises(nested))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def breaches(self, under: str = "") -> List[str]:
        """Return each raise that has no ERROR log before it, sorted.

        Args:
            under (str): Keep only the files whose path relative to the root starts with it, all of them when empty.

        Returns:
            One ``<path>:<line> <qualified name>: the raise has no ERROR log before it`` text per breach.
        """
        found: List[str] = []
        for path in self._scanned_files():
            tree = self._parse(path)
            if tree is None or not self._kept(path, under):
                continue
            for name, node, holder in self._functions(tree.body):
                if holder or self.EXEMPT_DECORATORS & self._decorator_names(node):
                    continue
                found.extend(
                    f"{self._where(path, raised.lineno)} {name}: the raise has no ERROR log before it"
                    for raised in self._unlogged_raises(node.body)
                )
        return sorted(found)
