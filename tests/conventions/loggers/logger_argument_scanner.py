from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple


class LoggerArgumentScanner:
    """The rule of ``AGENT.md``, "Logging", that a class which logs takes the logger as its last constructor argument.

    It reads every Python file under ``src/`` of the services of ``backend/``, of ``backend/shared/*``, of
    ``plugins/*`` and of ``sdk``, and skips every ``models/`` package, since models never log. A class logs when its
    body reads ``self.logger``, or when a scanned base class does. Each breach is a text
    ``<path>:<line> <Class>: <reason>``, so that a test asserts the list is empty.

    Attributes:
        ASSIGNMENT (ClassVar[str]): The statement that stores the logger in the constructor.
        ANNOTATION (ClassVar[str]): The annotation of the ``logger`` parameter.
        PARAMETER (ClassVar[str]): The name of the logger parameter.
        SOURCE_PATTERNS (ClassVar[Tuple[str, ...]]): The ``src/`` folders scanned, as globs from the root.
        D578_BASES (ClassVar[Tuple[str, ...]]): The abstract bases of D578, which define no constructor.
        D578_FOLDER (ClassVar[str]): The folder of the source that defines the D578 bases.
        root (Path): The repository tree read.
    """

    ASSIGNMENT: ClassVar[str] = "self.logger = logger if logger else getLogger(__name__)"
    ANNOTATION: ClassVar[str] = "Optional[Logger]"
    PARAMETER: ClassVar[str] = "logger"
    SOURCE_PATTERNS: ClassVar[Tuple[str, ...]] = ("backend/*/src", "backend/shared/*/src", "plugins/*/src", "sdk/src")

    D578_BASES: ClassVar[Tuple[str, ...]] = ("BaseService", "BaseRepository")
    D578_FOLDER: ClassVar[str] = "backend/shared/entities/src/"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _source_files(self) -> List[Path]:
        """Return the Python files to scan, without the ones of a ``models/`` package."""
        folders = {folder for pattern in self.SOURCE_PATTERNS for folder in self.root.glob(pattern) if folder.is_dir()}
        files = [path for folder in sorted(folders) for path in folder.rglob("*.py")]
        return sorted(path for path in files if "models" not in path.relative_to(self.root).parts)

    def _classes(self) -> List[Tuple[str, ast.ClassDef]]:
        """Return every scanned class with the relative path of its file."""
        found: List[Tuple[str, ast.ClassDef]] = []
        for path in self._source_files():
            tree = ast.parse(path.read_text(encoding="utf-8"))
            relative = path.relative_to(self.root).as_posix()
            found.extend((relative, node) for node in ast.walk(tree) if isinstance(node, ast.ClassDef))
        return found

    def _reads_logger(self, node: ast.ClassDef) -> bool:
        """Return whether the body of a class reads ``self.logger``."""
        for child in ast.walk(node):
            if (
                isinstance(child, ast.Attribute)
                and isinstance(child.ctx, ast.Load)
                and child.attr == self.PARAMETER
                and isinstance(child.value, ast.Name)
                and child.value.id == "self"
            ):
                return True
        return False

    def _base_names(self, node: ast.ClassDef) -> List[str]:
        """Return the simple names of the bases of a class."""
        names: List[str] = []
        for base in node.bases:
            if isinstance(base, ast.Name):
                names.append(base.id)
            elif isinstance(base, ast.Attribute):
                names.append(base.attr)
        return names

    def _logging_names(self, classes: List[Tuple[str, ast.ClassDef]]) -> Dict[str, bool]:
        """Return, by class name, whether the class logs itself or through a scanned base."""
        logging = {node.name: self._reads_logger(node) for _, node in classes}
        changed = True
        while changed:
            changed = False
            for _, node in classes:
                if not logging[node.name] and any(logging.get(base, False) for base in self._base_names(node)):
                    logging[node.name] = True
                    changed = True
        return logging

    def _init_of(self, node: ast.ClassDef) -> Optional[ast.FunctionDef]:
        """Return the ``__init__`` of a class, if it has one."""
        for child in node.body:
            if isinstance(child, ast.FunctionDef) and child.name == "__init__":
                return child
        return None

    def _logger_parameter(self, init: ast.FunctionDef) -> Tuple[Optional[ast.arg], Optional[ast.expr], bool]:
        """Return the ``logger`` parameter, its default and whether it is the last one."""
        args = init.args
        positional = [arg for arg in args.posonlyargs + args.args if arg.arg != "self"]
        padding: List[Optional[ast.expr]] = [None] * (len(args.posonlyargs + args.args) - len(args.defaults))
        defaults: List[Optional[ast.expr]] = padding + list(args.defaults)
        by_name: Dict[str, Optional[ast.expr]] = dict(
            zip([a.arg for a in args.posonlyargs + args.args], defaults, strict=False)
        )
        by_name.update(zip([a.arg for a in args.kwonlyargs], args.kw_defaults, strict=False))
        ordered = positional + list(args.kwonlyargs)
        for arg in ordered:
            if arg.arg == self.PARAMETER:
                return arg, by_name.get(arg.arg), ordered[-1] is arg
        return None, None, False

    def _passes_logger_last(self, call: ast.Call) -> bool:
        """Return whether a call passes ``logger`` as its last argument."""
        last: Optional[ast.expr] = None
        if call.keywords:
            last = call.keywords[-1].value
        elif call.args:
            last = call.args[-1]
        return isinstance(last, ast.Name) and last.id == self.PARAMETER

    def _is_super_init(self, call: ast.Call) -> bool:
        """Return whether a call is ``super().__init__(...)`` with the logger as its last argument."""
        return (
            isinstance(call.func, ast.Attribute)
            and call.func.attr == "__init__"
            and isinstance(call.func.value, ast.Call)
            and isinstance(call.func.value.func, ast.Name)
            and call.func.value.func.id == "super"
            and self._passes_logger_last(call)
        )

    def _stores_logger(self, init: ast.FunctionDef) -> bool:
        """Return whether a constructor assigns the logger as ``ASSIGNMENT`` or passes it last to ``super()``."""
        for child in ast.walk(init):
            if isinstance(child, ast.Assign) and ast.unparse(child) == self.ASSIGNMENT:
                return True
            if isinstance(child, ast.Call) and self._is_super_init(child):
                return True
        return False

    def _init_reasons(self, init: ast.FunctionDef) -> List[str]:
        """Return the reasons a constructor breaks the rule."""
        reasons: List[str] = []
        arg, default, last = self._logger_parameter(init)
        if arg is None or not last:
            reasons.append("the logger must be the last parameter of __init__")
        if arg is not None:
            annotation = ast.unparse(arg.annotation) if arg.annotation is not None else ""
            if annotation != self.ANNOTATION:
                reasons.append(f"the logger must be annotated {self.ANNOTATION}")
            if not (isinstance(default, ast.Constant) and default.value is None):
                reasons.append("the logger must default to None")
        if not self._stores_logger(init):
            reasons.append(f"__init__ must contain {self.ASSIGNMENT!r} or pass logger last to super().__init__")
        return reasons

    def _is_d578_base(self, path: str, node: ast.ClassDef) -> bool:
        """Return whether a class is one of the abstract bases of D578, whose subclasses set the logger."""
        return node.name in self.D578_BASES and path.startswith(self.D578_FOLDER)

    def _class_reasons(self, node: ast.ClassDef, subclassed: Dict[str, bool], scanned: Dict[str, bool]) -> List[str]:
        """Return the reasons a class that logs breaks the rule."""
        init = self._init_of(node)
        if init is not None:
            return self._init_reasons(init)
        if not self._reads_logger(node) or subclassed.get(node.name, False):
            return []
        if any(scanned.get(base, False) for base in self._base_names(node)):
            return []
        return ["a class that logs without its own __init__ needs a scanned subclass that takes the logger"]

    ###############################
    # Publicly Exposed Methods    #
    ###############################

    def breaches(self) -> List[str]:
        """Return the breaches of the rule, sorted.

        Returns:
            One ``<path>:<line> <Class>: <reason>`` text per breach.
        """
        classes = self._classes()
        logging = self._logging_names(classes)
        subclassed = {base: True for _, node in classes for base in self._base_names(node)}
        scanned = {node.name: True for _, node in classes}
        found: List[str] = []
        for path, node in classes:
            if logging[node.name]:
                if self._init_of(node) is None and self._is_d578_base(path, node):
                    continue
                reasons = self._class_reasons(node, subclassed, scanned)
                found.extend(f"{path}:{node.lineno} {node.name}: {reason}" for reason in reasons)
        return sorted(found)
