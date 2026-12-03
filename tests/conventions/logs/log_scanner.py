from __future__ import annotations

import ast
from abc import ABC, abstractmethod
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Set, Tuple, Union

from tests.conventions.harness.harness_files import HarnessFiles
from tests.conventions.helpers import SKIPPED_FOLDERS, source_folders

FunctionNode = Union[ast.FunctionDef, ast.AsyncFunctionDef]


class LogScanner(ABC):
    """The base of the scanners of the logging rules of ``AGENT.md``, "Logging", read from a tree.

    A scanner reads a repository tree and returns its breaches as texts
    ``<path>:<line> <qualified name>: <reason>``, sorted, so that a test asserts the list is empty. Nothing is raised:
    a file that cannot be read or parsed is skipped. The base holds the file walking, the log-call detection and the
    data-holder detection that the scanners share.

    Attributes:
        LOG_METHODS (FrozenSet[str]): The logger methods that make a call a log call.
        ERROR_METHODS (FrozenSet[str]): The logger methods that log at ERROR or above.
        LOGGER_SUFFIX (str): The end of the name of an object that is a logger.
        SKIPPED_PARTS (FrozenSet[str]): The path parts whose files are left out: models never log, tests are tests.
        DATA_HOLDER_BASES (FrozenSet[str]): The base classes that make a class a data holder.
        DATA_HOLDER_DECORATOR (str): The decorator that makes a class a data holder.
        DATA_HOLDER_SUFFIXES (Tuple[str, ...]): The endings of a base name that make a class a data holder.
        DATA_HOLDER_PREFIX (str): The start of a class name that makes it a data holder.
        root (Path): The repository tree read.
    """

    LOG_METHODS: ClassVar[FrozenSet[str]] = frozenset({"debug", "info", "warning", "error", "exception", "critical"})
    ERROR_METHODS: ClassVar[FrozenSet[str]] = frozenset({"error", "exception", "critical"})
    LOGGER_SUFFIX: ClassVar[str] = "logger"
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"models", "tests"})
    DATA_HOLDER_BASES: ClassVar[FrozenSet[str]] = frozenset(
        {
            "NamedTuple",
            "TypedDict",
            "Protocol",
            "Enum",
            "StrEnum",
            "IntEnum",
            "BaseModel",
            "RootModel",
            "Exception",
            "BaseException",
        }
    )
    DATA_HOLDER_DECORATOR: ClassVar[str] = "dataclass"
    DATA_HOLDER_SUFFIXES: ClassVar[Tuple[str, ...]] = ("Error", "Exception")
    DATA_HOLDER_PREFIX: ClassVar[str] = "SE"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _where(self, path: Path, line: int) -> str:
        """Return the path of a file relative to the root, with a line."""
        return f"{path.relative_to(self.root).as_posix()}:{line}"

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the syntax tree of a file, or None when it cannot be read or parsed."""
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError, ValueError):
            return None

    def _scanned_files(self) -> List[Path]:
        """Return the source files of every package and every converted harness file, models and tests left out."""
        files = {path for source in source_folders(self.root) for path in source.rglob("*.py")}
        files.update(HarnessFiles(self.root).converted())
        skipped = self.SKIPPED_PARTS | SKIPPED_FOLDERS
        return sorted(path for path in files if not skipped & set(path.relative_to(self.root).parts))

    def _is_log_call(self, node: ast.AST, methods: FrozenSet[str]) -> bool:
        """Return whether a node is a call of one of the methods on an object whose name ends in ``logger``."""
        return (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr in methods
            and ast.unparse(node.func.value).endswith(self.LOGGER_SUFFIX)
        )

    def _has_log_call(self, node: ast.AST, methods: FrozenSet[str]) -> bool:
        """Return whether a log call of one of the methods is anywhere under a node."""
        return any(self._is_log_call(child, methods) for child in ast.walk(node))

    def _name_of(self, node: ast.AST) -> str:
        """Return the simple name of a decorator or a base: a name, an attribute, a call or a subscript."""
        if isinstance(node, ast.Call):
            return self._name_of(node.func)
        if isinstance(node, ast.Subscript):
            return self._name_of(node.value)
        if isinstance(node, ast.Attribute):
            return node.attr
        if isinstance(node, ast.Name):
            return node.id
        return ""

    def _decorator_names(self, node: Union[FunctionNode, ast.ClassDef]) -> Set[str]:
        """Return the names of the decorators of a function or a class."""
        return {self._name_of(decorator) for decorator in node.decorator_list}

    def _is_data_holder(self, node: ast.ClassDef) -> bool:
        """Return whether a class is a data holder: a dataclass, a model, an enum, an exception or an ``SE`` class."""
        if self.DATA_HOLDER_DECORATOR in self._decorator_names(node) or node.name.startswith(self.DATA_HOLDER_PREFIX):
            return True
        bases = [self._name_of(base) for base in node.bases]
        return any(base in self.DATA_HOLDER_BASES or base.endswith(self.DATA_HOLDER_SUFFIXES) for base in bases)

    def _functions(
        self, body: List[ast.stmt], prefix: str = "", holder: bool = False
    ) -> List[Tuple[str, FunctionNode, bool]]:
        """Return the functions of a statement list and of its classes at any depth, with their qualified names.

        Args:
            body (List[ast.stmt]): The statements of a module or of a class.
            prefix (str): The qualified name of the enclosing classes, with a trailing dot.
            holder (bool): Whether the enclosing class is a data holder.

        Returns:
            One ``(qualified name, function, whether its class is a data holder)`` per function.
        """
        found: List[Tuple[str, FunctionNode, bool]] = []
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                found.append((f"{prefix}{node.name}", node, holder))
            elif isinstance(node, ast.ClassDef):
                found.extend(self._functions(node.body, f"{prefix}{node.name}.", self._is_data_holder(node)))
        return found

    def _kept(self, path: Path, under: str) -> bool:
        """Return whether the relative path of a file starts with the ``under`` prefix."""
        return path.relative_to(self.root).as_posix().startswith(under)

    ############################
    # Publicly Exposed Methods #
    ############################

    @abstractmethod
    def breaches(self, under: str = "") -> List[str]:
        """Return the breaches of the rule, sorted.

        Args:
            under (str): Keep only the files whose path relative to the root starts with it, all of them when empty.

        Returns:
            One ``<path>:<line> <qualified name>: <reason>`` text per breach.
        """
