from __future__ import annotations

import ast
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple, Union

from tests.conventions.helpers import source_folders


class RepositoryOptionScanner:
    """The operations and the options of the repositories of a tree (D602), read from one tree.

    Attributes:
        OPERATIONS (ClassVar[Tuple[str, ...]]): The only public methods of a repository.
        POSITIONAL (ClassVar[Dict[str, Tuple[str, ...]]]): The positional parameters each operation may have.
        INTERNALS (ClassVar[str]): The folder that holds the option types of a folder of ``storage/``.
        ENUMS (ClassVar[str]): The module of ``internals/`` any other folder may import.
        OPTIONS (ClassVar[str]): The module of the bases' ``internals/`` that holds ``RepositoryOptions``.
        OPTION_BASES (ClassVar[Tuple[str, ...]]): The folders whose ``internals/options.py`` the option types extend.
        STORAGE_LAYER (ClassVar[str]): The folder of the repositories.
        REPOSITORY_BASE (ClassVar[str]): The name of the base repository.
        root (Path): The repository tree read.

    Notes:
        - A repository has the public methods ``create``, ``read``, ``update``, ``delete`` and ``list`` and no other.
        - What another method did is an option of one of the five, typed by a ``TypedDict`` that lives below an
          ``internals/`` folder, private to its folder but for its ``enums.py``.
        - An option type extends ``RepositoryOptions`` of its base, so an ``internals/`` module may import the
          ``internals/options.py`` of ``storage/bases/`` (``devops``) or of ``storage/`` (``erp_entities``).
        - Each rule returns its offenders as ``path:line reason`` texts, sorted.
        - Repository classes are found by their name and their layer folder, never by the name of their file.
    """

    OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "read", "update", "delete", "list")
    POSITIONAL: ClassVar[Dict[str, Tuple[str, ...]]] = {
        "create": ("payload",),
        "read": ("key",),
        "update": ("key", "change"),
        "delete": ("key",),
        "list": ("query",),
    }
    INTERNALS: ClassVar[str] = "internals"
    ENUMS: ClassVar[str] = "enums"
    OPTIONS: ClassVar[str] = "options"
    OPTION_BASES: ClassVar[Tuple[str, ...]] = ("bases", "storage")
    STORAGE_LAYER: ClassVar[str] = "storage"
    REPOSITORY_BASE: ClassVar[str] = "BaseRepository"

    def __init__(self, root: Path) -> None:
        """Keep the tree to read.

        Args:
            root (Path): The root of the tree.
        """
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _where(self, path: Path, line: int, reason: str) -> str:
        """Return an offender text: the path relative to the root, the line and the reason.

        Args:
            path (Path): The file.
            line (int): The line.
            reason (str): The reason.

        Returns:
            str: The ``path:line reason`` text.
        """
        return f"{path.relative_to(self.root).as_posix()}:{line} {reason}"

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Return the tree of a Python file, or None when it cannot be read or parsed.

        Args:
            path (Path): The file.

        Returns:
            Optional[ast.Module]: The tree, or None.
        """
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError):
            return None

    def _source_files(self) -> List[Tuple[Path, Path]]:
        """Return each Python file of every src folder of the tree, with its src folder.

        Returns:
            List[Tuple[Path, Path]]: The file and the src folder it is in.
        """
        return [(path, source) for source in source_folders(self.root) for path in sorted(source.rglob("*.py"))]

    def _module_parts(self, path: Path, source: Path) -> List[str]:
        """Return the dotted path of a file as parts, ``__init__`` dropped.

        Args:
            path (Path): The file.
            source (Path): The src folder it is in.

        Returns:
            List[str]: The parts of its module path.
        """
        parts = list(path.relative_to(source).with_suffix("").parts)
        return parts[:-1] if parts and parts[-1] == "__init__" else parts

    def _is_repository(self, name: str, path: Path) -> bool:
        """Tell whether a module-level class is a repository class.

        Args:
            name (str): The class name.
            path (Path): The file that defines it.

        Returns:
            bool: True for the base repository, or a ``*Repository`` below a ``storage/`` folder.
        """
        below_storage = self.STORAGE_LAYER in path.relative_to(self.root).parts[:-1]
        return name == self.REPOSITORY_BASE or (below_storage and name.endswith("Repository"))

    def _repositories(self) -> List[Tuple[Path, Path, ast.Module, ast.ClassDef]]:
        """Return every repository class, with its file, its src folder and its module tree.

        Returns:
            List[Tuple[Path, Path, ast.Module, ast.ClassDef]]: The repository classes found.
        """
        found: List[Tuple[Path, Path, ast.Module, ast.ClassDef]] = []
        for path, source in self._source_files():
            tree = self._parse(path)
            if tree is None:
                continue
            for node in tree.body:
                if isinstance(node, ast.ClassDef) and self._is_repository(node.name, path):
                    found.append((path, source, tree, node))
        return found

    def _methods(self, node: ast.ClassDef) -> List[Union[ast.FunctionDef, ast.AsyncFunctionDef]]:
        """Return the methods of a class, sync and async.

        Args:
            node (ast.ClassDef): The class.

        Returns:
            List[Union[ast.FunctionDef, ast.AsyncFunctionDef]]: Its methods.
        """
        return [item for item in node.body if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))]

    def _is_overload(self, method: Union[ast.FunctionDef, ast.AsyncFunctionDef]) -> bool:
        """Tell whether a method is decorated with ``overload``.

        Args:
            method (Union[ast.FunctionDef, ast.AsyncFunctionDef]): The method.

        Returns:
            bool: True for an overload stub.
        """
        for decorator in method.decorator_list:
            if (isinstance(decorator, ast.Name) and decorator.id == "overload") or (
                isinstance(decorator, ast.Attribute) and decorator.attr == "overload"
            ):
                return True
        return False

    def _unpacked_name(self, annotation: Optional[ast.expr]) -> str:
        """Return the class name of an ``Unpack[<Name>]`` annotation.

        Args:
            annotation (Optional[ast.expr]): The annotation of a ``**kwargs``.

        Returns:
            str: The name, or an empty text when the annotation is not ``Unpack[<Name>]``.
        """
        if isinstance(annotation, ast.Constant) and isinstance(annotation.value, str):
            try:
                annotation = ast.parse(annotation.value, mode="eval").body
            except SyntaxError:
                return ""
        if not isinstance(annotation, ast.Subscript) or not isinstance(annotation.slice, ast.Name):
            return ""
        head = annotation.value
        if (isinstance(head, ast.Name) and head.id == "Unpack") or (
            isinstance(head, ast.Attribute) and head.attr == "Unpack"
        ):
            return annotation.slice.id
        return ""

    def _typed_dict_keys(self, name: str, tree: ast.Module, seen: Set[str]) -> Optional[Set[str]]:
        """Return the keys of a ``TypedDict`` found in a module or by one of its imports.

        Args:
            name (str): The class name.
            tree (ast.Module): The module that uses the name.
            seen (Set[str]): The classes already read, to stop a loop.

        Returns:
            Optional[Set[str]]: The keys with those of its ``TypedDict`` bases, or None when the class is not found.
        """
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and node.name == name:
                if name in seen:
                    return set()
                seen.add(name)
                return self._class_keys(node, tree, seen)
        for node in tree.body:
            if not isinstance(node, ast.ImportFrom) or node.level or not node.module:
                continue
            for alias in node.names:
                if alias.asname or alias.name != name:
                    continue
                target = self._module_tree(node.module)
                if target is None:
                    return None
                return self._typed_dict_keys(name, target, seen)
        return None

    def _class_keys(self, node: ast.ClassDef, tree: ast.Module, seen: Set[str]) -> Set[str]:
        """Return the keys a ``TypedDict`` class declares, with those of its bases.

        Args:
            node (ast.ClassDef): The class.
            tree (ast.Module): The module that defines it.
            seen (Set[str]): The classes already read.

        Returns:
            Set[str]: The keys.
        """
        keys = {
            item.target.id
            for item in node.body
            if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name)
        }
        for base in node.bases:
            if isinstance(base, ast.Name) and base.id != "TypedDict":
                keys |= self._typed_dict_keys(base.id, tree, seen) or set()
        return keys

    def _module_tree(self, dotted: str) -> Optional[ast.Module]:
        """Return the tree of a module of the source folders, found by its dotted path.

        Args:
            dotted (str): The dotted path.

        Returns:
            Optional[ast.Module]: The tree, or None when no source folder holds it.
        """
        parts = dotted.split(".")
        for _path, source in self._source_files():
            for candidate in (source.joinpath(*parts).with_suffix(".py"), source.joinpath(*parts, "__init__.py")):
                if candidate.is_file():
                    return self._parse(candidate)
        return None

    def _implementation_keys(self, node: ast.ClassDef, name: str, tree: ast.Module) -> Optional[Set[str]]:
        """Return the keys the implementation of an operation unpacks in its ``**kwargs``.

        Args:
            node (ast.ClassDef): The repository class.
            name (str): The operation.
            tree (ast.Module): The module of the class.

        Returns:
            Optional[Set[str]]: The keys, or None when no implementation unpacks a class that can be found.
        """
        for method in self._methods(node):
            if method.name != name or self._is_overload(method) or method.args.kwarg is None:
                continue
            unpacked = self._unpacked_name(method.args.kwarg.annotation)
            if unpacked:
                return self._typed_dict_keys(unpacked, tree, set())
        return None

    def _is_typed_dict(self, node: ast.ClassDef) -> bool:
        """Tell whether a class is based on ``TypedDict`` or on another ``*Options`` class.

        Args:
            node (ast.ClassDef): The class.

        Returns:
            bool: True for an option type.
        """
        for base in node.bases:
            text = ast.unparse(base)
            if text.split(".")[-1] == "TypedDict" or text.endswith("Options"):
                return True
        return False

    def _import_modules(self, node: ast.stmt, parts: List[str], is_package: bool) -> List[Tuple[str, List[str]]]:
        """Return the modules an import statement names, as dotted texts with the names it takes from them.

        Args:
            node (ast.stmt): The statement.
            parts (List[str]): The module parts of the file that holds it.
            is_package (bool): Whether the file is an ``__init__.py``.

        Returns:
            List[Tuple[str, List[str]]]: Each absolute dotted path with the names imported from it.
        """
        if isinstance(node, ast.Import):
            return [(alias.name, []) for alias in node.names]
        if not isinstance(node, ast.ImportFrom):
            return []
        names = [alias.name for alias in node.names]
        if not node.level:
            return [(node.module or "", names)]
        package = parts if is_package else parts[:-1]
        base = package[: len(package) - (node.level - 1)] if node.level > 1 else package
        return [(".".join([*base, *([node.module] if node.module else [])]), names)]

    ############################
    # Publicly Exposed Methods #
    ############################

    def extra_public_methods(self) -> List[str]:
        """Return the public methods of a repository that are not one of the five operations.

        Returns:
            List[str]: The ``path:line reason`` offenders, sorted.
        """
        offenders: List[str] = []
        for path, _source, _tree, node in self._repositories():
            for method in self._methods(node):
                if not method.name.startswith("_") and method.name not in self.OPERATIONS:
                    reason = f"{node.name}.{method.name} is a public method that is no operation. Make it an option."
                    offenders.append(self._where(path, method.lineno, reason))
        return sorted(offenders)

    def untyped_options(self) -> List[str]:
        """Return the operations whose options a ``TypedDict`` does not type.

        Returns:
            List[str]: The ``path:line reason`` offenders, sorted.
        """
        offenders: List[str] = []
        for path, _source, tree, node in self._repositories():
            for method in self._methods(node):
                if method.name not in self.OPERATIONS:
                    continue
                label = f"{node.name}.{method.name}"
                args = method.args
                if args.vararg is not None:
                    offenders.append(self._where(path, method.lineno, f"{label} takes *args. Name each option."))
                if args.kwarg is not None and not self._unpacked_name(args.kwarg.annotation):
                    reason = f"{label} takes **kwargs that is not Unpack of a TypedDict."
                    offenders.append(self._where(path, method.lineno, reason))
                allowed = self.POSITIONAL[method.name]
                for arg in [*args.posonlyargs, *args.args]:
                    if arg.arg not in ("self", "cls") and arg.arg not in allowed:
                        reason = f"{label} takes the positional {arg.arg}. Make it an option."
                        offenders.append(self._where(path, method.lineno, reason))
                if not args.kwonlyargs:
                    continue
                if not self._is_overload(method):
                    reason = f"{label} takes a keyword-only parameter. Put it in the TypedDict."
                    offenders.append(self._where(path, method.lineno, reason))
                    continue
                keys = self._implementation_keys(node, method.name, tree)
                for arg in args.kwonlyargs:
                    if keys is None or arg.arg not in keys:
                        reason = f"{label} overload takes {arg.arg}, which no TypedDict of the implementation has."
                        offenders.append(self._where(path, method.lineno, reason))
        return sorted(offenders)

    def stray_option_types(self) -> List[str]:
        """Return the option ``TypedDict`` classes that are not below an ``internals/`` folder.

        Returns:
            List[str]: The ``path:line reason`` offenders, sorted.
        """
        offenders: List[str] = []
        for path, _source in self._source_files():
            tree = self._parse(path)
            if tree is None:
                continue
            folders = path.relative_to(self.root).parts[:-1]
            for node in ast.walk(tree):
                if not isinstance(node, ast.ClassDef) or not self._is_typed_dict(node):
                    continue
                if (self.STORAGE_LAYER in folders or node.name.endswith("Options")) and self.INTERNALS not in folders:
                    reason = f"{node.name} types options and is not below an {self.INTERNALS}/ folder."
                    offenders.append(self._where(path, node.lineno, reason))
        return sorted(offenders)

    def internals_imports(self) -> List[str]:
        """Return the imports of an ``internals/`` module made from outside the folder that holds it.

        Returns:
            List[str]: The ``path:line reason`` offenders, sorted.
        """
        offenders: List[str] = []
        for path, source in self._source_files():
            tree = self._parse(path)
            if tree is None:
                continue
            mine = self._module_parts(path, source)
            for node in ast.walk(tree):
                if not isinstance(node, (ast.Import, ast.ImportFrom)):
                    continue
                for dotted, names in self._import_modules(node, mine, path.name == "__init__.py"):
                    parts = dotted.split(".")
                    if self.INTERNALS not in parts:
                        continue
                    at = parts.index(self.INTERNALS)
                    rest = parts[at + 1 :]
                    if rest == [self.ENUMS] or (not rest and names and set(names) == {self.ENUMS}):
                        continue
                    if mine[:at] == parts[:at]:
                        continue
                    if rest == [self.OPTIONS] and parts[at - 1] in self.OPTION_BASES and self.INTERNALS in mine:
                        continue
                    reason = f"The import of {dotted} is made from outside the folder of its {self.INTERNALS}/."
                    offenders.append(self._where(path, node.lineno, reason))
        return sorted(offenders)
