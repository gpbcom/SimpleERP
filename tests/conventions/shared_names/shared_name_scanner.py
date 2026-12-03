from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Set

from tests.conventions.helpers import package_folders


class SharedNameScanner:
    """The rule that classes of one layer sharing a public method name share a base class, read from one tree.

    The rule is scoped to one layer as D576 sets: the first folder under a package's own folder, or the package itself
    for a file that sits directly in it. Classes of different layers never clash. Packages whose entity layers are still
    pending are skipped.

    Attributes:
        NEUTRAL_BASES (FrozenSet[str]): The bases that relate no two classes.
        VALIDATOR_DECORATORS (FrozenSet[str]): The decorators of a Pydantic validator, whose method is not public API.
        FACTORIES_FOLDER (str): The folder of the concrete factories of a layer, which is a group of its own.
        root (Path): The repository tree read.
    """

    NEUTRAL_BASES: ClassVar[FrozenSet[str]] = frozenset({"object", "ABC", "Generic", "Protocol"})
    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"field_validator", "model_validator"})
    FACTORIES_FOLDER: ClassVar[str] = "factories"

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _expression_name(self, node: ast.expr) -> str:
        """Return the name an expression ends with: a name, an attribute, a call's or a subscript's target."""
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Attribute):
            return node.attr
        if isinstance(node, ast.Call):
            return self._expression_name(node.func)
        if isinstance(node, ast.Subscript):
            return self._expression_name(node.value)
        return ""

    def _is_public(self, node: ast.stmt) -> bool:
        """Tell whether a statement is a public method that is not a validator."""
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) or node.name.startswith("_"):
            return False
        names = {self._expression_name(decorator) for decorator in node.decorator_list}
        return not names & self.VALIDATOR_DECORATORS

    def _group(self, source: Path, file: Path) -> Path:
        """Return the layer folder of a file, its ``factories`` folder, or the package folder when it sits in it."""
        relative = file.relative_to(source)
        if len(relative.parts) > 2 and relative.parts[1] == self.FACTORIES_FOLDER:
            return source / relative.parts[0] / self.FACTORIES_FOLDER
        return source / relative.parts[0] if len(relative.parts) > 1 else source

    def _classes(self, package_folder: Path) -> Dict[Path, Dict[str, ast.ClassDef]]:
        """Return the top-level classes of a package by layer folder and name."""
        groups: Dict[Path, Dict[str, ast.ClassDef]] = {}
        for source in sorted((package_folder / "src").glob("*")):
            if not source.is_dir():
                continue
            for file in sorted(source.rglob("*.py")):
                tree = ast.parse(file.read_text(encoding="utf-8"))
                group = self._group(source, file)
                for node in tree.body:
                    if isinstance(node, ast.ClassDef):
                        groups.setdefault(group, {})[node.name] = node
        return groups

    def _direct_bases(self, node: ast.ClassDef) -> Set[str]:
        """Return the names of the direct bases of a class, without the neutral ones."""
        names = {self._expression_name(base) for base in node.bases}
        return {name for name in names if name and name not in self.NEUTRAL_BASES}

    def _ancestors(self, name: str, known: Dict[str, Set[str]]) -> Set[str]:
        """Return the ancestors of a class: its bases, and those of each base that is a class of the package."""
        found: Set[str] = set()
        pending = list(known.get(name, set()))
        while pending:
            base = pending.pop()
            if base in found:
                continue
            found.add(base)
            pending.extend(known.get(base, set()))
        return found

    def _package_ancestors(self, groups: Dict[Path, Dict[str, ast.ClassDef]]) -> Dict[str, Set[str]]:
        """Return the ancestors of every class of a package by class name."""
        direct: Dict[str, Set[str]] = {}
        for classes in groups.values():
            for name, node in classes.items():
                direct.setdefault(name, set()).update(self._direct_bases(node))
        return {name: self._ancestors(name, direct) for name in direct}

    def _related(self, first: str, second: str, ancestors: Dict[str, Set[str]]) -> bool:
        """Tell whether two classes are related by name or by a shared ancestor."""
        if first in ancestors[second] or second in ancestors[first]:
            return True
        return bool(ancestors[first] & ancestors[second])

    def _public_names(self, node: ast.ClassDef) -> Set[str]:
        """Return the public method names of a class."""
        return {item.name for item in node.body if self._is_public(item)}

    def _group_offenders(
        self, group: Path, classes: Dict[str, ast.ClassDef], ancestors: Dict[str, Set[str]]
    ) -> List[str]:
        """Return the offenders of one layer."""
        offenders: List[str] = []
        names = sorted(classes)
        label = group.relative_to(self.root).as_posix()
        for index, first in enumerate(names):
            for second in names[index + 1 :]:
                if self._related(first, second, ancestors):
                    continue
                shared = self._public_names(classes[first]) & self._public_names(classes[second])
                offenders.extend(f"{label}: {first} and {second} share {name} but no base class" for name in shared)
        return offenders

    ############################
    # Publicly Exposed Methods #
    ############################

    def unrelated_shared_names(self) -> List[str]:
        """Return one offender per pair of unrelated classes of a layer and per public name they share."""
        offenders: List[str] = []
        for folder in package_folders(self.root):
            groups = self._classes(folder)
            ancestors = self._package_ancestors(groups)
            for group, classes in groups.items():
                offenders.extend(self._group_offenders(group, classes, ancestors))
        return sorted(offenders)
