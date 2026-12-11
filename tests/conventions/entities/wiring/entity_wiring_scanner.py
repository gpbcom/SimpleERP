from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple

from tests.conventions.helpers import service_folders, source_folders


class EntityWiringScanner:
    """The wiring rules of the entity services and repositories of a tree (D578), read from one tree.

    Each rule returns its offenders as ``<path>:<line> <reason>`` texts, sorted, and an empty list when the tree is
    clean. Nothing is raised: a file that cannot be parsed is reported by ``constructors_without_logger`` and skipped
    by the other rules. Entity classes are found by their class name and their layer folder, never by file name, in
    every service found through ``service_folders``.

    Attributes:
        SERVICE_OPERATIONS (Tuple[str, ...]): The operations of an entity service.
        REPOSITORY_OPERATIONS (Tuple[str, ...]): The operations of an entity repository.
        LOGGER_PARAMETER (str): The name of the last constructor parameter.
        LOGGER_ANNOTATION (str): The annotation of the logger parameter.
        FORBIDDEN_ATTRIBUTE (str): The attribute name a service never gives to a repository.
        REPOSITORY_SUFFIX (str): What the name of a repository class ends with.
        UNSUPPORTED_TESTS (str): The name of the file that tests the unsupported operations.
        UNSUPPORTED_FOLDER (str): The folder whose ``test_operations.py`` also tests the unsupported operations.
        SERVICE_SUFFIX (str): What the name of an entity service class ends with.
        SERVICE_LAYER (str): The folder of the business rules.
        STORAGE_LAYER (str): The folder of the repositories.
        BASE_NAMES (Tuple[str, ...]): The names of the abstract bases, which define no constructor.
        UNSUPPORTED_CALL (str): The method a refused operation raises through.
        PARAMETRIZE (str): The text a refusal test must hold.
        REFUSAL_ERROR (str): The exception a refusal test must hold.
        NOTES_HEADER (str): The header of the section that names the unsupported operations.
        root (Path): The repository tree read.
    """

    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "get", "update", "delete", "list")
    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "read", "update", "delete", "list")
    LOGGER_PARAMETER: ClassVar[str] = "logger"
    LOGGER_ANNOTATION: ClassVar[str] = "Optional[Logger]"
    FORBIDDEN_ATTRIBUTE: ClassVar[str] = "repository"
    REPOSITORY_SUFFIX: ClassVar[str] = "Repository"
    UNSUPPORTED_TESTS: ClassVar[str] = "test_unsupported_operations.py"
    UNSUPPORTED_FOLDER: ClassVar[str] = "unsupported"
    SERVICE_SUFFIX: ClassVar[str] = "Service"
    SERVICE_LAYER: ClassVar[str] = "service"
    STORAGE_LAYER: ClassVar[str] = "storage"
    BASE_NAMES: ClassVar[Tuple[str, ...]] = ("BaseService", "BaseRepository")
    UNSUPPORTED_CALL: ClassVar[str] = "_unsupported"
    PARAMETRIZE: ClassVar[str] = "pytest.mark.parametrize"
    REFUSAL_ERROR: ClassVar[str] = "SEOperationNotSupportedError"
    NOTES_HEADER: ClassVar[str] = "Notes:"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _where(self, path: Path, line: int) -> str:
        """Return the path of a file relative to the root, with a line."""
        return f"{path.relative_to(self.root).as_posix()}:{line}"

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the tree of a Python file, or None when it cannot be read or parsed."""
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError, OSError):
            return None

    def _classes(self, tree: ast.Module) -> List[ast.ClassDef]:
        """Return the module-level classes of a tree."""
        return [node for node in tree.body if isinstance(node, ast.ClassDef)]

    def _layer_files(self) -> List[Tuple[Path, Path, str]]:
        """Return each Python file of a ``service/`` or ``storage/`` layer, with its package folder and its layer."""
        found: List[Tuple[Path, Path, str]] = []
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(folder for folder in source.iterdir() if folder.is_dir()):
                for layer in (self.SERVICE_LAYER, self.STORAGE_LAYER):
                    if (package / layer).is_dir():
                        found += [(path, package, layer) for path in sorted((package / layer).rglob("*.py"))]
        return found

    def _is_entity(self, node: ast.ClassDef, layer: str) -> bool:
        """Tell whether a class is an entity service or repository, by its name and its layer."""
        suffix = self.SERVICE_SUFFIX if layer == self.SERVICE_LAYER else self.REPOSITORY_SUFFIX
        return node.name not in self.BASE_NAMES and node.name.endswith(suffix)

    def _entities(self) -> List[Tuple[Path, Path, str, ast.ClassDef]]:
        """Return every entity class with its file, its package folder and its layer."""
        found: List[Tuple[Path, Path, str, ast.ClassDef]] = []
        for path, package, layer in self._layer_files():
            tree = self._parse(path)
            if tree is None:
                continue
            found += [(path, package, layer, node) for node in self._classes(tree) if self._is_entity(node, layer)]
        return found

    def _constructor(self, node: ast.ClassDef) -> Optional[ast.FunctionDef]:
        """Return the ``__init__`` a class defines itself, or None."""
        for child in node.body:
            if isinstance(child, ast.FunctionDef) and child.name == "__init__":
                return child
        return None

    def _last_parameter(self, constructor: ast.FunctionDef) -> Optional[Tuple[ast.arg, bool]]:
        """Return the last parameter of a constructor with whether it has a default, or None."""
        arguments = constructor.args
        if arguments.kwarg is not None:
            return None
        if arguments.kwonlyargs:
            return arguments.kwonlyargs[-1], arguments.kw_defaults[-1] is not None
        positional = [*arguments.posonlyargs, *arguments.args]
        if arguments.vararg is not None or len(positional) < 2:
            return None
        return positional[-1], bool(arguments.defaults)

    def _logger_problem(self, node: ast.ClassDef) -> Optional[str]:
        """Return why a class constructor does not end with the logger, or None when it does."""
        constructor = self._constructor(node)
        if constructor is None:
            return f"{node.name} has no constructor of its own."
        last = self._last_parameter(constructor)
        if last is None or last[0].arg != self.LOGGER_PARAMETER:
            return f"{node.name} constructor must end with the parameter ``{self.LOGGER_PARAMETER}``."
        annotation = ast.unparse(last[0].annotation) if last[0].annotation is not None else ""
        if annotation != self.LOGGER_ANNOTATION or not last[1]:
            return f"{node.name} parameter ``{self.LOGGER_PARAMETER}`` must be ``{self.LOGGER_ANNOTATION} = None``."
        return None

    def _optional_defaults(self, constructor: ast.FunctionDef) -> Dict[str, str]:
        """Return the annotation of each constructor parameter that is annotated and defaults to None."""
        arguments = constructor.args
        positional = [*arguments.posonlyargs, *arguments.args]
        defaulted = positional[len(positional) - len(arguments.defaults) :]
        pairs = list(zip(defaulted, arguments.defaults, strict=True)) + [
            (parameter, default)
            for parameter, default in zip(arguments.kwonlyargs, arguments.kw_defaults, strict=True)
            if default is not None
        ]
        return {
            parameter.arg: ast.unparse(parameter.annotation)
            for parameter, default in pairs
            if parameter.annotation is not None and isinstance(default, ast.Constant) and default.value is None
        }

    def _call_name(self, call: ast.Call) -> str:
        """Return the name a call invokes, or an empty text when it is neither a name nor an attribute."""
        if isinstance(call.func, ast.Name):
            return call.func.id
        if isinstance(call.func, ast.Attribute):
            return call.func.attr
        return ""

    def _fallbacks(self, node: ast.ClassDef) -> Set[int]:
        """Return the ids of the repository calls that are the fallback of an injected, optional repository."""
        constructor = self._constructor(node)
        if constructor is None:
            return set()
        optional = self._optional_defaults(constructor)
        allowed: Set[int] = set()
        for statement in constructor.body:
            if not isinstance(statement, ast.Assign) or not isinstance(statement.value, ast.IfExp):
                continue
            value = statement.value
            if not (isinstance(value.test, ast.Name) and isinstance(value.body, ast.Name)):
                continue
            if value.test.id != value.body.id or not isinstance(value.orelse, ast.Call):
                continue
            name = self._call_name(value.orelse)
            if name.endswith(self.REPOSITORY_SUFFIX) and optional.get(value.test.id) == f"Optional[{name}]":
                allowed.add(id(value.orelse))
        return allowed

    def _wiring_problems(self, path: Path, node: ast.ClassDef) -> List[str]:
        """Return the repository wiring offenders of a service class."""
        allowed = self._fallbacks(node)
        problems: List[str] = []
        for child in ast.walk(node):
            if isinstance(child, ast.Attribute):
                is_self = isinstance(child.value, ast.Name) and child.value.id == "self"
                if is_self and child.attr == self.FORBIDDEN_ATTRIBUTE:
                    problems.append(f"{self._where(path, child.lineno)} attribute ``{self.FORBIDDEN_ATTRIBUTE}``.")
            elif isinstance(child, ast.Call):
                is_repository = self._call_name(child).endswith(self.REPOSITORY_SUFFIX)
                if is_repository and id(child) not in allowed:
                    problems.append(f"{self._where(path, child.lineno)} repository built outside its fallback.")
        return problems

    def _unsupported(self, node: ast.ClassDef) -> List[str]:
        """Return the names of the operations a class refuses through ``raise self._unsupported(...)``."""
        names: List[str] = []
        for child in node.body:
            if not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for statement in child.body:
                if not (isinstance(statement, ast.Raise) and isinstance(statement.exc, ast.Call)):
                    continue
                function = statement.exc.func
                if isinstance(function, ast.Attribute) and function.attr == self.UNSUPPORTED_CALL:
                    names.append(child.name)
        return names

    def _commands(self, node: ast.ClassDef, layer: str) -> List[str]:
        """Return the public methods of a service beyond its operations, and none for a repository."""
        if layer != self.SERVICE_LAYER:
            return []
        return [
            child.name
            for child in node.body
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef))
            and not child.name.startswith("_")
            and child.name not in self.SERVICE_OPERATIONS
        ]

    def _notes(self, node: ast.ClassDef) -> str:
        """Return the text of the ``Notes:`` section of a class docstring, cleaned, or an empty text."""
        docstring = ast.get_docstring(node, clean=True) or ""
        lines = docstring.splitlines()
        for index, line in enumerate(lines):
            if line.strip() == self.NOTES_HEADER:
                return "\n".join(lines[index + 1 :])
        return ""

    def _tests_folder(self, path: Path, package: Path) -> Path:
        """Return the tests folder that mirrors the folder of a class module."""
        service = package.parent.parent
        return service / "tests" / path.parent.relative_to(package)

    def _has_refusal_tests(self, folder: Path) -> bool:
        """Tell whether a tests folder, or a sub-folder, holds a complete unsupported-operations test file.

        Notes:
            - A domain tree (D582) puts an entity's tests in a folder of its name below the domain folders, so the
              search goes down, and ``unsupported/test_operations.py`` counts like ``test_unsupported_operations.py``.
        """
        if not folder.is_dir():
            return False
        candidates = [
            *folder.rglob(self.UNSUPPORTED_TESTS),
            *folder.rglob(f"{self.UNSUPPORTED_FOLDER}/test_operations.py"),
        ]
        for candidate in candidates:
            text = candidate.read_text(encoding="utf-8")
            if self.PARAMETRIZE in text and self.REFUSAL_ERROR in text:
                return True
        return False

    ############################
    # Publicly Exposed Methods #
    ############################

    def constructors_without_logger(self) -> List[str]:
        """Return the entity classes whose constructor does not end with ``logger``, and the bases that have one.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` text per offender, sorted.
        """
        offenders: Set[str] = set()
        for path, _package, _layer in self._layer_files():
            if self._parse(path) is None:
                offenders.add(f"{self._where(path, 1)} the file cannot be parsed.")
        for path, _package, _layer, node in self._entities():
            problem = self._logger_problem(node)
            if problem:
                offenders.add(f"{self._where(path, node.lineno)} {problem}")
        for source in source_folders(self.root):
            for path in sorted(source.rglob("*.py")):
                tree = self._parse(path)
                for node in self._classes(tree) if tree is not None else []:
                    if node.name in self.BASE_NAMES and self._constructor(node) is not None:
                        offenders.add(f"{self._where(path, node.lineno)} {node.name} must define no constructor.")
        return sorted(offenders)

    def repositories_not_injected(self) -> List[str]:
        """Return the services that name a repository attribute ``repository`` or build one outside its fallback.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` text per offender, sorted.
        """
        offenders: Set[str] = set()
        for path, _package, layer, node in self._entities():
            if layer == self.SERVICE_LAYER:
                offenders.update(self._wiring_problems(path, node))
        return sorted(offenders)

    def notes_missing_operations(self) -> List[str]:
        """Return the entity classes whose ``Notes:`` section omits an unsupported operation or a command.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` text per offender, sorted.
        """
        offenders: List[str] = []
        for path, _package, layer, node in self._entities():
            notes = self._notes(node)
            required = sorted(set(self._unsupported(node)) | set(self._commands(node, layer)))
            missing = [name for name in required if f"``{name}``" not in notes]
            if missing:
                listed = ", ".join(f"``{name}``" for name in missing)
                offenders.append(f"{self._where(path, node.lineno)} {node.name} Notes omit {listed}.")
        return sorted(offenders)

    def missing_unsupported_tests(self) -> List[str]:
        """Return the entity classes with an unsupported operation and no complete refusal test file.

        Returns:
            List[str]: One ``<path>:<line> <reason>`` text per offender, sorted.
        """
        offenders: List[str] = []
        for path, package, _layer, node in self._entities():
            if self._unsupported(node) and not self._has_refusal_tests(self._tests_folder(path, package)):
                offenders.append(f"{self._where(path, node.lineno)} {node.name} has no {self.UNSUPPORTED_TESTS}.")
        return sorted(offenders)
