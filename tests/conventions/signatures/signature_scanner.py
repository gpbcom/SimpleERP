from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, FrozenSet, Iterator, List, Optional, Set, Union

from tests.conventions.helpers import FORCED_ANNOTATIONS, source_folders


class SignatureScanner:
    """The rule of D590 that no public signature uses a JSON dictionary, read from a tree.

    A JSON dictionary is ``Dict``, ``dict`` or ``Mapping`` subscripted with ``[str, JsonValue]``, anywhere inside an
    annotation, a string annotation or a module-level alias of the same file included. The ``src/`` folders under
    ``backend/``, ``plugins/`` and ``sdk/`` are read, never ``tests/``. Each rule returns its offenders as texts,
    sorted. Nothing is raised: a file that cannot be read or parsed is skipped.

    Attributes:
        JSON_DICTIONARY_NAMES (FrozenSet[str]): The names of a dictionary annotation.
        ROUTE_METHODS (FrozenSet[str]): The router methods that make a function an endpoint.
        VALIDATOR_DECORATORS (FrozenSet[str]): The decorators of the validators that the rule leaves out.
        FREE_FORM_BASES (FrozenSet[str]): The bases that hold a free-form document.
        ROOTS (FrozenSet[str]): The top folders whose ``src/`` folders are read.
        KEY_NAME (str): The name of the key type of a JSON dictionary.
        VALUE_NAME (str): The name of the value type of a JSON dictionary.
        root (Path): The repository tree read.
        forced (FrozenSet[str]): The methods whose signature a third party forces.
    """

    JSON_DICTIONARY_NAMES: ClassVar[FrozenSet[str]] = frozenset({"Dict", "dict", "Mapping"})
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset(
        {"get", "post", "put", "patch", "delete", "head", "options", "api_route"}
    )
    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"field_validator", "model_validator"})
    FREE_FORM_BASES: ClassVar[FrozenSet[str]] = frozenset({"RootModel"})
    ROOTS: ClassVar[FrozenSet[str]] = frozenset({"backend", "plugins", "sdk"})
    KEY_NAME: ClassVar[str] = "str"
    VALUE_NAME: ClassVar[str] = "JsonValue"

    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None:
        self.root = root
        self.forced = FORCED_ANNOTATIONS if forced is None else forced

    ############################
    # Internal Helpers Methods #
    ############################

    def _files(self) -> List[Path]:
        """Return every Python file of the ``src/`` folders under the scanned roots, sorted."""
        found: Set[Path] = set()
        for folder in source_folders(self.root):
            if folder.relative_to(self.root).parts[0] in self.ROOTS:
                found.update(folder.rglob("*.py"))
        return sorted(found)

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the syntax tree of a file, or None when it cannot be read or parsed."""
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError, ValueError):
            return None

    def _name_of(self, node: ast.expr) -> str:
        """Return the name of a bare or dotted name, or an empty text."""
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Attribute):
            return node.attr
        return ""

    def _is_json_dictionary(self, node: ast.Subscript) -> bool:
        """Return whether a subscript is a dictionary of ``[str, JsonValue]``."""
        if self._name_of(node.value) not in self.JSON_DICTIONARY_NAMES:
            return False
        arguments = node.slice
        if not isinstance(arguments, ast.Tuple) or len(arguments.elts) != 2:
            return False
        key, value = arguments.elts
        return self._name_of(key) == self.KEY_NAME and self._name_of(value) == self.VALUE_NAME

    def _has_dictionary(self, node: ast.AST, aliases: Set[str]) -> bool:
        """Return whether an annotation holds a JSON dictionary or an alias of one."""
        if isinstance(node, ast.Constant):
            if not isinstance(node.value, str):
                return False
            try:
                return self._has_dictionary(ast.parse(node.value, mode="eval").body, aliases)
            except SyntaxError:
                return False
        if isinstance(node, ast.Name) and node.id in aliases:
            return True
        if isinstance(node, ast.Subscript) and self._is_json_dictionary(node):
            return True
        return any(self._has_dictionary(child, aliases) for child in ast.iter_child_nodes(node))

    def _aliases(self, tree: ast.Module) -> Set[str]:
        """Return the module-level names bound to an annotation that holds a JSON dictionary."""
        aliases: Set[str] = set()
        changed = True
        while changed:
            changed = False
            for node in tree.body:
                name: Optional[str] = None
                value: Optional[ast.expr] = None
                if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                    name, value = node.targets[0].id, node.value
                elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                    name, value = node.target.id, node.value
                if name and value is not None and name not in aliases and self._has_dictionary(value, aliases):
                    aliases.add(name)
                    changed = True
        return aliases

    def _signature(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> Iterator[ast.expr]:
        """Yield the annotation of every parameter of a function and its return annotation."""
        arguments = node.args
        every = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]
        every += [argument for argument in (arguments.vararg, arguments.kwarg) if argument]
        yield from (argument.annotation for argument in every if argument.annotation)
        if node.returns:
            yield node.returns

    def _signature_has_dictionary(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef], aliases: Set[str]) -> bool:
        """Return whether the signature of a function holds a JSON dictionary."""
        return any(self._has_dictionary(annotation, aliases) for annotation in self._signature(node))

    def _decorator_name(self, decorator: ast.expr) -> str:
        """Return the name of a decorator, whether it is called or not."""
        return self._name_of(decorator.func if isinstance(decorator, ast.Call) else decorator)

    def _is_validator(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Return whether a function is decorated as a validator."""
        return any(self._decorator_name(item) in self.VALIDATOR_DECORATORS for item in node.decorator_list)

    def _is_endpoint(self, node: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Return whether a function is decorated with a route method."""
        return any(
            isinstance(item, ast.Call) and isinstance(item.func, ast.Attribute) and item.func.attr in self.ROUTE_METHODS
            for item in node.decorator_list
        )

    def _where(self, path: Path, line: int, name: str) -> str:
        """Return the path relative to the root, the line and the name."""
        return f"{path.relative_to(self.root).as_posix()}:{line} {name}"

    ############################
    # Publicly Exposed Methods #
    ############################

    def methods_with_json_dictionaries(self) -> List[str]:
        """Return each public method of a public class whose signature holds a JSON dictionary, sorted."""
        found: List[str] = []
        for path in self._files():
            tree = self._parse(path)
            if tree is None:
                continue
            aliases = self._aliases(tree)
            for cls in (node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)):
                if cls.name.startswith("_"):
                    continue
                for node in cls.body:
                    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        continue
                    if node.name.startswith("_") or node.name in self.forced or self._is_validator(node):
                        continue
                    if self._signature_has_dictionary(node, aliases):
                        found.append(self._where(path, node.lineno, f"{cls.name}.{node.name}"))
        return sorted(found)

    def endpoints_with_json_dictionaries(self) -> List[str]:
        """Return each endpoint whose signature holds a JSON dictionary, sorted."""
        found: List[str] = []
        for path in self._files():
            tree = self._parse(path)
            if tree is None:
                continue
            aliases = self._aliases(tree)
            for node in tree.body:
                if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) or not self._is_endpoint(node):
                    continue
                if self._signature_has_dictionary(node, aliases):
                    found.append(self._where(path, node.lineno, node.name))
        return sorted(found)

    def bases_with_json_dictionaries(self) -> List[str]:
        """Return each class with a base that holds a JSON dictionary, free-form document bases apart, sorted."""
        found: List[str] = []
        for path in self._files():
            tree = self._parse(path)
            if tree is None:
                continue
            aliases = self._aliases(tree)
            for cls in (node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)):
                for base in cls.bases:
                    if isinstance(base, ast.Subscript) and self._name_of(base.value) in self.FREE_FORM_BASES:
                        continue
                    if self._has_dictionary(base, aliases):
                        found.append(self._where(path, cls.lineno, cls.name))
                        break
        return sorted(found)
