from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple

from tests.conventions.exceptions.exception_scanner import ExceptionScanner
from tests.conventions.helpers import layout_converted, package_folders


class ShapeScanner:
    """The shape rules of D576 (enums and exceptions), read from the converted packages of one repository tree.

    A package that still is on ``LAYOUT_PENDING``, and a tree with no manifest, are skipped. Each rule returns its
    offenders as ``path:line`` texts, or as paths, relative to the root and in posix form, so that a test asserts the
    list is empty.

    Attributes:
        ENUM_BASES (FrozenSet[str]): The bases that make a class an enum.
        ROOT_EXCEPTIONS (FrozenSet[str]): The built-in bases that make a class an exception.
        ENUMS_FILE (str): The one file name that holds enums.
        ENUMS_FOLDER (str): The folder name no converted package may have.
        EXCEPTIONS_FOLDER (str): The folder name every exception lives under.
        MODEL_SUFFIX (str): The end of the file name of a model's exceptions.
        FAMILY_SUFFIX (str): The end of the file name of a family of errors.
        MODEL_PREFIX (str): The start of the first class of a model's exceptions.
        MODEL_END (str): The end of the first class of a model's exceptions.
        FAMILY_PREFIX (str): The start of the first class of a family of errors.
        FAMILY_END (str): The end of the first class of a family of errors.
        SE_ROOTS_FILE (str): The one file, relative to the root, that holds the roots of the SE hierarchy.
        SE_ROOTS (FrozenSet[str]): The three root classes of the SE hierarchy, accepted in that file only.
        root (Path): The repository tree read.

    Notes:
        The roots of the SE hierarchy are the bases every grouped file derives from, so no grouped file can open with
        them: they fit neither the ``<model>_exceptions.py`` nor the ``<domain>_errors.py`` pattern.
        **The exemption is exactly these three names in exactly that file**, and nowhere else.
    """

    ENUM_BASES: ClassVar[FrozenSet[str]] = frozenset({"Enum", "StrEnum", "IntEnum", "Flag", "IntFlag"})
    ROOT_EXCEPTIONS: ClassVar[FrozenSet[str]] = frozenset({"Exception", "BaseException"})
    ENUMS_FILE: ClassVar[str] = "enums.py"
    ENUMS_FOLDER: ClassVar[str] = "enums"
    EXCEPTIONS_FOLDER: ClassVar[str] = "exceptions"
    MODEL_SUFFIX: ClassVar[str] = "_exceptions.py"
    FAMILY_SUFFIX: ClassVar[str] = "_errors.py"
    MODEL_PREFIX: ClassVar[str] = "SEInvalid"
    MODEL_END: ClassVar[str] = "Exception"
    FAMILY_PREFIX: ClassVar[str] = "SE"
    FAMILY_END: ClassVar[str] = "Error"
    SE_ROOTS_FILE: ClassVar[str] = "backend/models/src/erp_models/exceptions/base_exceptions.py"
    SE_ROOTS: ClassVar[FrozenSet[str]] = frozenset({"SEException", "SEError", "SEInvalidModelException"})

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _where(self, path: Path, line: int) -> str:
        """Return ``path:line``, with the path relative to the root."""
        return f"{self._relative(path)}:{line}"

    def _relative(self, path: Path) -> str:
        """Return a path relative to the root, in posix form."""
        return path.relative_to(self.root).as_posix()

    def _base_names(self, node: ast.ClassDef) -> Set[str]:
        """Return the names of the bases of a class that are plain or dotted names."""
        names: Set[str] = set()
        for base in node.bases:
            if isinstance(base, ast.Name):
                names.add(base.id)
            elif isinstance(base, ast.Attribute):
                names.add(base.attr)
        return names

    def _sources(self) -> List[Path]:
        """Return the ``src/`` folder of every converted package that has one."""
        return [source for folder in self.converted_folders() if (source := folder / "src").is_dir()]

    def _classes(self, path: Path) -> List[ast.ClassDef]:
        """Return the top-level classes of a file."""
        tree = ast.parse(path.read_text(encoding="utf-8"))
        return [node for node in tree.body if isinstance(node, ast.ClassDef)]

    def _source_classes(self) -> List[Tuple[Path, ast.ClassDef]]:
        """Return every top-level class of the converted sources, with its file."""
        found: List[Tuple[Path, ast.ClassDef]] = []
        for source in self._sources():
            for path in sorted(source.rglob("*.py")):
                found.extend((path, node) for node in self._classes(path))
        return found

    def _derived(self, classes: List[ast.ClassDef], roots: FrozenSet[str]) -> Set[str]:
        """Return the names of the classes whose base resolves, by name and transitively, to one of the roots."""
        names: Set[str] = set(roots)
        grown = True
        while grown:
            grown = False
            for node in classes:
                if node.name not in names and self._base_names(node) & names:
                    names.add(node.name)
                    grown = True
        return names - roots

    def _stem(self, name: str, prefix: str, end: str) -> Optional[str]:
        """Return the part of a class name between its prefix and its end, or None when it does not fit."""
        if not (name.startswith(prefix) and name.endswith(end)) or len(name) <= len(prefix) + len(end):
            return None
        return name[len(prefix) : len(name) - len(end)]

    def _breaks_shape(self, path: Path, node: ast.ClassDef, first: ast.ClassDef, derived: Set[str]) -> bool:
        """Tell whether an exception class breaks the shape of its file."""
        if self.EXCEPTIONS_FOLDER not in path.relative_to(self.root).parts[:-1]:
            return True
        if path.name.endswith(self.MODEL_SUFFIX):
            file_stem, prefix, end = path.name[: -len(self.MODEL_SUFFIX)], self.MODEL_PREFIX, self.MODEL_END
        elif path.name.endswith(self.FAMILY_SUFFIX):
            file_stem, prefix, end = path.name[: -len(self.FAMILY_SUFFIX)], self.FAMILY_PREFIX, self.FAMILY_END
        else:
            return True
        stem = self._stem(first.name, prefix, end)
        if stem is None or ExceptionScanner.WORD_BOUNDARY.sub("_", stem).lower() != file_stem:
            return True
        return node.name != first.name and node.name not in derived

    ############################
    # Publicly Exposed Methods #
    ############################

    def converted_folders(self) -> List[Path]:
        """Return the folder of every converted package of the tree, sorted."""
        return sorted(folder for folder in package_folders(self.root) if layout_converted(folder))

    def enum_folders(self) -> List[str]:
        """Return every folder named ``enums`` in the ``src/`` or ``tests/`` of a converted package, sorted."""
        found: Set[str] = set()
        for folder in self.converted_folders():
            for part in ("src", "tests"):
                base = folder / part
                if base.is_dir():
                    found.update(self._relative(path) for path in base.rglob(self.ENUMS_FOLDER) if path.is_dir())
        return sorted(found)

    def misplaced_enums(self) -> List[str]:
        """Return the enums defined in a file that is not named ``enums.py``."""
        classes = self._source_classes()
        enums = self._derived([node for _, node in classes], self.ENUM_BASES)
        return [
            self._where(path, node.lineno)
            for path, node in classes
            if node.name in enums and path.name != self.ENUMS_FILE
        ]

    def unsorted_enum_files(self) -> List[str]:
        """Return the ``enums.py`` files whose classes are not in sorted order."""
        offenders: List[str] = []
        for source in self._sources():
            for path in sorted(source.rglob(self.ENUMS_FILE)):
                names = [node.name for node in self._classes(path)]
                if names != sorted(names):
                    offenders.append(self._relative(path))
        return offenders

    def enum_files_without_tests(self) -> List[str]:
        """Return the ``enums.py`` files that have no ``test_enums.py`` in the mirrored folder of ``tests/``."""
        offenders: List[str] = []
        for source in self._sources():
            for path in sorted(source.rglob(self.ENUMS_FILE)):
                parts = path.relative_to(source).parts[1:-1]
                if not (source.parent / "tests" / Path(*parts) / f"test_{self.ENUMS_FILE}").is_file():
                    offenders.append(self._relative(path))
        return offenders

    def misplaced_exceptions(self) -> List[str]:
        """Return the exceptions of the converted sources that break the D576 shape."""
        classes = self._source_classes()
        exceptions = self._derived([node for _, node in classes], self.ROOT_EXCEPTIONS)
        firsts: Dict[Path, ast.ClassDef] = {}
        for path, node in classes:
            firsts.setdefault(path, node)
        offenders: List[str] = []
        for path, node in classes:
            if node.name not in exceptions:
                continue
            if self._relative(path) == self.SE_ROOTS_FILE and node.name in self.SE_ROOTS:
                continue
            first = firsts[path]
            derived = self._derived(self._classes(path), frozenset({first.name}))
            if self._breaks_shape(path, node, first, derived):
                offenders.append(self._where(path, node.lineno))
        return offenders
