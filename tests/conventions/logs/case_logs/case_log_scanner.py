from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, List

from tests.conventions.helpers import source_folders
from tests.conventions.logs.log_scanner import LogScanner


class CaseLogScanner(LogScanner):
    """The rule of D589 that every ``case`` of a ``match`` logs at INFO what it did.

    A case whose block holds no INFO log call, at any depth, is a breach. Left out: ``erp_models`` and the harness.
    In a function whose docstring says it runs for every event, a DEBUG log is enough.

    Attributes:
        PER_EVENT_MARK (str): The text of a docstring that marks code which runs for every event.
        MODELS_PACKAGE (str): The package whose files are left out, because models never log.
        INFO_METHODS (FrozenSet[str]): The logger methods that count as an INFO log.
        EVENT_METHODS (FrozenSet[str]): The logger methods that are enough in a function that runs for every event.
    """

    PER_EVENT_MARK: ClassVar[str] = "- Runs for every event"
    MODELS_PACKAGE: ClassVar[str] = "erp_models"
    INFO_METHODS: ClassVar[FrozenSet[str]] = frozenset({"info"})
    EVENT_METHODS: ClassVar[FrozenSet[str]] = frozenset({"debug", "info"})

    ############################
    # Internal Helpers Methods #
    ############################

    def _package_files(self) -> List[Path]:
        """Return the Python files of every package source folder, ``erp_models`` left out."""
        files = {path for source in source_folders(self.root) for path in source.rglob("*.py")}
        return sorted(path for path in files if self.MODELS_PACKAGE not in path.relative_to(self.root).parts)

    ############################
    # Publicly Exposed Methods #
    ############################

    def breaches(self, under: str = "") -> List[str]:
        """Return each ``case`` that logs nothing at INFO, sorted.

        Args:
            under (str): Keep only the files whose path relative to the root starts with it, all of them when empty.

        Returns:
            One ``<path>:<line> <qualified name>: the case logs nothing at INFO`` text per breach.
        """
        found: List[str] = []
        for path in self._package_files():
            tree = self._parse(path)
            if tree is None or not self._kept(path, under):
                continue
            for name, function, _ in self._functions(tree.body):
                per_event = self.PER_EVENT_MARK in (ast.get_docstring(function) or "")
                methods = self.EVENT_METHODS if per_event else self.INFO_METHODS
                for node in ast.walk(function):
                    if not isinstance(node, ast.Match):
                        continue
                    for case in node.cases:
                        if not any(self._has_log_call(statement, methods) for statement in case.body):
                            where = self._where(path, case.pattern.lineno)
                            found.append(f"{where} {name}: the case logs nothing at INFO")
        return sorted(found)
