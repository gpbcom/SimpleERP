from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, List

from tests.conventions.helpers import REVISION_FUNCTIONS, is_migration_versions_folder
from tests.conventions.logs.log_scanner import FunctionNode, LogScanner


class SilentFunctionScanner(LogScanner):
    """The rule of ``AGENT.md``, "Logging", that every method logs, but the ones that have nothing to report.

    Attributes:
        PER_EVENT_MARK (str): The text of a docstring that marks code which runs for every event.
        EXEMPT_NAMES (FrozenSet[str]): The function names that are left out.
        EXEMPT_DECORATORS (FrozenSet[str]): The decorators that leave a function out.

    Notes:
        A function or method of more than one statement, its docstring left out, that holds no log call is a breach.
        Left out: constructors, abstract and overloaded functions, the methods of a data holder, and a function whose
        docstring says it runs for every event.
    """

    PER_EVENT_MARK: ClassVar[str] = "Runs for every event"
    EXEMPT_NAMES: ClassVar[FrozenSet[str]] = frozenset({"__init__"})
    EXEMPT_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"abstractmethod", "overload"})

    ############################
    # Internal Helpers Methods #
    ############################

    def _statement_count(self, node: FunctionNode) -> int:
        """Count the top-level statements of a function, its leading docstring left out.

        Args:
            node (FunctionNode): The function to count.

        Returns:
            The number of statements.
        """
        body = node.body
        has_docstring = (
            bool(body)
            and isinstance(body[0], ast.Expr)
            and isinstance(body[0].value, ast.Constant)
            and isinstance(body[0].value.value, str)
        )
        return len(body) - 1 if has_docstring else len(body)

    def _is_exempt(self, node: FunctionNode, holder: bool) -> bool:
        """Tell whether a function is left out of the rule.

        Args:
            node (FunctionNode): The function to check.
            holder (bool): Whether the function belongs to a data holder.

        Returns:
            ``True`` when the function is a data holder method, an exempt name or decorator, or runs for every event.
        """
        if holder or node.name in self.EXEMPT_NAMES or self.EXEMPT_DECORATORS & self._decorator_names(node):
            return True
        return self.PER_EVENT_MARK in (ast.get_docstring(node) or "")

    def _is_revision_function(self, path: Path, name: str) -> bool:
        """Tell whether a function is the ``upgrade`` or ``downgrade`` of an Alembic revision, which asks for them.

        Args:
            path (Path): The file of the function.
            name (str): The name of the function.

        Returns:
            ``True`` when the file is a migration version and the name is a revision function.
        """
        return name in REVISION_FUNCTIONS and is_migration_versions_folder(path.relative_to(self.root).parts[-4:-1])

    ############################
    # Publicly Exposed Methods #
    ############################

    def breaches(self, under: str = "") -> List[str]:
        """Return each function of several statements that logs nothing, sorted.

        Args:
            under (str): Keep only the files whose path relative to the root starts with it, all of them when empty.

        Returns:
            One ``<path>:<line> <qualified name>: the function of <n> statements logs nothing`` text per breach.
        """
        found: List[str] = []
        for path in self._scanned_files():
            tree = self._parse(path)
            if tree is None or not self._kept(path, under):
                continue
            for name, node, holder in self._functions(tree.body):
                count = self._statement_count(node)
                if self._is_revision_function(path, name):
                    continue
                if count <= 1 or self._is_exempt(node, holder) or self._has_log_call(node, self.LOG_METHODS):
                    continue
                where = self._where(path, node.lineno)
                found.append(f"{where} {name}: the function of {count} statements logs nothing")
        return sorted(found)
