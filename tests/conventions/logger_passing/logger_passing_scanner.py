from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple


class LoggerPassingScanner:
    """The rule that no class is built with a logger: each class makes its own (``AGENT.md``, "Logging").

    It reads the Python files of the given ``src`` folders and reports each call that builds a class, a callee named
    in CapWords or ``cls``, with an argument named ``logger`` or ``self.logger``, positional or keyword. Each offender
    is a text ``<path>:<line> <Callee>: a logger is passed.``, so that a test asserts the list is empty.

    Attributes:
        NAMES (ClassVar[Tuple[str, ...]]): The dotted names of an argument that is a logger.
        MESSAGE (ClassVar[str]): The reason written after each callee.
        root (Path): The tree the folders are read from.
        folders (Tuple[str, ...]): The ``src`` folders scanned, relative to the root.
    """

    NAMES: ClassVar[Tuple[str, ...]] = ("logger", "self.logger")
    MESSAGE: ClassVar[str] = "a logger is passed."

    def __init__(self, root: Path, folders: Tuple[str, ...]) -> None:
        self.root = root
        self.folders = folders

    ############################
    # Internal Helpers Methods #
    ############################

    def _dotted(self, node: ast.expr) -> Optional[str]:
        """Return the dotted name of a name or an attribute chain, or None for any other expression."""
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Attribute):
            head = self._dotted(node.value)
            return f"{head}.{node.attr}" if head else None
        return None

    def _callee(self, node: ast.Call) -> Optional[str]:
        """Return the name of a called class, or None when the callee is not a class."""
        func = node.func
        name = func.id if isinstance(func, ast.Name) else func.attr if isinstance(func, ast.Attribute) else None
        if name and (name == "cls" or name[:1].isupper()):
            return name
        return None

    def _passes_logger(self, node: ast.Call) -> bool:
        """Return whether a call has a logger among its positional or keyword arguments."""
        values = [*node.args, *(keyword.value for keyword in node.keywords)]
        return any(self._dotted(value) in self.NAMES for value in values)

    def _files(self) -> List[Path]:
        """Return the Python files of the scanned folders, sorted."""
        return sorted(path for folder in self.folders for path in (self.root / folder).rglob("*.py"))

    ############################
    # Publicly Exposed Methods #
    ############################

    def offenders(self) -> List[str]:
        """Return each call that builds a class with a logger.

        Returns:
            List[str]: One ``<path>:<line> <Callee>: a logger is passed.`` text per call.
        """
        found: List[str] = []
        for path in self._files():
            relative = path.relative_to(self.root).as_posix()
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if not isinstance(node, ast.Call):
                    continue
                callee = self._callee(node)
                if callee and self._passes_logger(node):
                    found.append(f"{relative}:{node.lineno} {callee}: {self.MESSAGE}")
        return found
