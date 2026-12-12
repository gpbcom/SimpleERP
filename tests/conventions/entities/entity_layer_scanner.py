from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Set, Tuple

from tests.conventions.exceptions.exception_scanner import ExceptionScanner
from tests.conventions.helpers import NO_ENTITY_FOLDERS, is_storage_internals, service_folders


class EntityLayerScanner:
    """The entity rules of the ``service/`` and ``storage/`` layers of a micro-service (D576), read from one tree.

    One service and one repository per entity: ``service/<entity>/<entity>.py`` holds ``<Entity>Service`` and
    ``storage/<entity>/<entity>.py`` holds ``<Entity>Repository``, each on its abstract generic base. Each
    rule returns its offenders as ``path:line reason`` texts, sorted, so that a test asserts the list is empty. Only the
    services found through ``service_folders`` are read, with no pending list, so
    a new service needs no change here.

    Attributes:
        SERVICE_LAYER (str): The folder of the business rules.
        STORAGE_LAYER (str): The folder of the repositories.
        SERVICE_BASE (str): The base every entity service extends.
        REPOSITORY_BASE (str): The base every entity repository extends.
        BASES_PACKAGE (str): The shared package that defines the bases.
        SERVICE_EXTRA_FOLDERS (FrozenSet[str]): The folders of ``service/`` that are not entities, with the ones that
            ``NO_ENTITY_FOLDERS`` lists.
        STORAGE_EXTRA_FOLDERS (FrozenSet[str]): The folders of ``storage/`` that are not entities, with the
            ``internals`` folder of D602.
        REPOSITORY_METHODS (FrozenSet[str]): The five public methods of a repository's main record.
        RECORD_METHOD (re.Pattern[str]): The name of the async method of another record of the entity (D581),
            ``<operation>_<record>`` with one of the five operations and a snake-case record, as ``create_notice``.
        IGNORED_FILES (FrozenSet[str]): The files no rule reads.
        EXCEPTIONS_FOLDER (str): The folder of the exceptions, in an entity folder.
        DOMAIN_PACKAGES (FrozenSet[str]): The service packages whose layers are a domain tree (D582): domain folders
            that hold sub-domain folders and entity files named after their entity.
        MAX_DEPTH (int): How many base classes of the service's own package are followed.
        SNAKE_CASE (re.Pattern[str]): What an entity folder name looks like.
        root (Path): The repository tree read.
    """

    SERVICE_LAYER: ClassVar[str] = "service"
    STORAGE_LAYER: ClassVar[str] = "storage"
    SERVICE_BASE: ClassVar[str] = "BaseService"
    REPOSITORY_BASE: ClassVar[str] = "BaseRepository"
    BASES_PACKAGE: ClassVar[str] = "erp_entities"
    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "factories", "jobs"})
    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "internals"})
    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({"create", "read", "update", "delete", "list"})
    RECORD_METHOD: ClassVar[re.Pattern[str]] = re.compile(
        r"^(create|read|update|delete|list)_[a-z][a-z0-9]*(_[a-z0-9]+)*$"
    )
    IGNORED_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py", "conftest.py"})
    EXCEPTIONS_FOLDER: ClassVar[str] = "exceptions"
    DOMAIN_PACKAGES: ClassVar[FrozenSet[str]] = frozenset({"erp_devops"})
    MAX_DEPTH: ClassVar[int] = 3
    SNAKE_CASE: ClassVar[re.Pattern[str]] = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$")

    def __init__(self, root: Path) -> None:
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _layers(self) -> List[Tuple[Path, str, str]]:
        """Return each layer folder to read, with its layer name and the package it belongs to."""
        layers: List[Tuple[Path, str, str]] = []
        for service in service_folders(self.root):
            source = service / "src"
            if not source.is_dir():
                continue
            for package in sorted(folder for folder in source.iterdir() if folder.is_dir()):
                for layer in (self.SERVICE_LAYER, self.STORAGE_LAYER):
                    if (package / layer).is_dir():
                        layers.append((package / layer, layer, package.name))
        return layers

    def _files(self, folder: Path) -> List[Path]:
        """Return the Python files under a folder, without the ignored ones."""
        return sorted(path for path in folder.rglob("*.py") if path.name not in self.IGNORED_FILES)

    def _where(self, path: Path, line: int = 0) -> str:
        """Return the path of a file relative to the root, with a line when there is one."""
        relative = path.relative_to(self.root).as_posix()
        return f"{relative}:{line}" if line else relative

    def _suffix(self, layer: str) -> str:
        """Return what an entity class and its file end with in a layer."""
        return "service" if layer == self.SERVICE_LAYER else "repository"

    def _base(self, layer: str) -> str:
        """Return the base name of a layer."""
        return self.SERVICE_BASE if layer == self.SERVICE_LAYER else self.REPOSITORY_BASE

    def _extras(self, layer_folder: Path, layer: str) -> FrozenSet[str]:
        """Return the folders of a layer that are not entities: its extra folders and the ones of D580."""
        extras = self.SERVICE_EXTRA_FOLDERS if layer == self.SERVICE_LAYER else self.STORAGE_EXTRA_FOLDERS
        listed = {
            child.name
            for child in layer_folder.iterdir()
            if child.is_dir() and child.relative_to(self.root).as_posix() in NO_ENTITY_FOLDERS
        }
        return extras | frozenset(listed)

    def _pascal(self, folder_name: str) -> str:
        """Return the PascalCase of a snake-case name, with the special spellings of ``ExceptionScanner``."""
        return "".join(ExceptionScanner.SPECIAL_WORDS.get(word, word.capitalize()) for word in folder_name.split("_"))

    def _expected(self, path: Path, layer: str) -> str:
        """Return the name of the class an entity file must hold."""
        return f"{self._pascal(path.parent.name)}{self._pascal(self._suffix(layer))}"

    def _is_stray(
        self, relative: Tuple[str, ...], extras: FrozenSet[str], domain: bool = False, layer: str = ""
    ) -> bool:
        """Tell whether a file, given by its path parts under its layer, is outside the shape of the layer.

        Notes:
            - In a domain tree (D582), a file is accepted in any domain folder, at any depth, when every folder and
              the file are snake-case, so ``platform/audit.py`` and ``github/user/ticket/ticket.py`` are not stray.
            - Every other package keeps D580's one folder per entity.
            - A file in an ``internals`` folder below the storage layer (D602) is never stray.
        """
        if layer == self.STORAGE_LAYER and is_storage_internals((layer, *relative)):
            return False
        if len(relative) == 1:
            return True
        if relative[0] in extras:
            return False
        if not self.SNAKE_CASE.match(relative[0]):
            return True
        if domain:
            return not all(self.SNAKE_CASE.match(part.removesuffix(".py")) for part in relative)
        if len(relative) == 2:
            return relative[1] != f"{relative[0]}.py"
        return relative[1] != self.EXCEPTIONS_FOLDER

    def _entity_files(self, layer_folder: Path, layer: str) -> List[Path]:
        """Return the entity files of a layer, ``<entity>/<entity>.py`` (D579)."""
        found: List[Path] = []
        for path in self._files(layer_folder):
            relative = path.relative_to(layer_folder).parts
            if (
                len(relative) != 2
                or relative[0] in self._extras(layer_folder, layer)
                or not self.SNAKE_CASE.match(relative[0])
            ):
                continue
            if relative[1] == f"{relative[0]}.py":
                found.append(path)
        return found

    def _entity_class(self, path: Path, layer: str) -> Tuple[ast.Module, Optional[ast.ClassDef]]:
        """Return the tree of an entity file with its expected class, or None when it has none."""
        tree = ast.parse(path.read_text(encoding="utf-8"))
        expected = self._expected(path, layer)
        for node in tree.body:
            if isinstance(node, ast.ClassDef) and node.name == expected:
                return tree, node
        return tree, None

    def _is_allowed(self, module: str, package: str) -> bool:
        """Tell whether a module is ``erp_entities`` or the service's own package, or one of their sub-modules."""
        return any(module == name or module.startswith(f"{name}.") for name in (self.BASES_PACKAGE, package))

    def _bound_names(self, tree: ast.Module, package: str) -> Set[str]:
        """Return the names a file binds by importing from ``erp_entities`` or from the service's own package."""
        names: Set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                if self._is_allowed(node.module, package):
                    names.update(alias.asname or alias.name for alias in node.names)
            elif isinstance(node, ast.Import):
                names.update(
                    alias.asname or alias.name.split(".")[0]
                    for alias in node.names
                    if self._is_allowed(alias.name, package)
                )
        return names

    def _has_base(self, node: ast.ClassDef, base: str, bound: Set[str]) -> bool:
        """Tell whether a class has the base, written plain, subscripted or dotted, imported from an allowed module."""
        for expression in node.bases:
            if isinstance(expression, ast.Subscript):
                expression = expression.value
            if isinstance(expression, ast.Name) and expression.id == base and base in bound:
                return True
            if isinstance(expression, ast.Attribute) and expression.attr == base:
                root = expression.value
                while isinstance(root, ast.Attribute):
                    root = root.value
                if isinstance(root, ast.Name) and root.id in bound:
                    return True
        return False

    def _own_base_class(self, node: ast.ClassDef, tree: ast.Module, package: str, source: Path) -> List[ast.ClassDef]:
        """Return the classes of the service's own package that a class names as a base, read from their files."""
        modules = {
            alias.asname or alias.name: item.module
            for item in ast.walk(tree)
            if isinstance(item, ast.ImportFrom)
            and item.level == 0
            and item.module
            and (item.module == package or item.module.startswith(f"{package}."))
            for alias in item.names
        }
        found: List[ast.ClassDef] = []
        for expression in node.bases:
            if isinstance(expression, ast.Subscript):
                expression = expression.value
            if not isinstance(expression, ast.Name) or expression.id not in modules:
                continue
            path = source.joinpath(*modules[expression.id].split(".")).with_suffix(".py")
            if not path.is_file():
                continue
            found.extend(
                item
                for item in ast.parse(path.read_text(encoding="utf-8")).body
                if isinstance(item, ast.ClassDef) and item.name == expression.id
            )
        return found

    def _extends_base(self, node: ast.ClassDef, tree: ast.Module, context: Tuple[str, str, Path], depth: int) -> bool:
        """Tell whether a class has the base, directly or through a base class of the service's own package."""
        base, package, source = context
        if self._has_base(node, base, self._bound_names(tree, package)):
            return True
        if depth <= 0:
            return False
        for parent in self._own_base_class(node, tree, package, source):
            module = next(
                (
                    item.module
                    for item in ast.walk(tree)
                    if isinstance(item, ast.ImportFrom) and item.module and parent.name in [a.name for a in item.names]
                ),
                None,
            )
            path = source.joinpath(*(module or "").split(".")).with_suffix(".py")
            if path.is_file() and self._extends_base(
                parent, ast.parse(path.read_text(encoding="utf-8")), context, depth - 1
            ):
                return True
        return False

    ############################
    # Publicly Exposed Methods #
    ############################

    def stray_layer_files(self) -> List[str]:
        """Return the files of a layer that are neither an entity file, nor in an extra folder, nor an exception."""
        offenders: List[str] = []
        for layer_folder, layer, package in self._layers():
            extras = self._extras(layer_folder, layer)
            domain = package in self.DOMAIN_PACKAGES
            for path in self._files(layer_folder):
                if self._is_stray(path.relative_to(layer_folder).parts, extras, domain, layer):
                    offenders.append(self._where(path))
        return sorted(offenders)

    def stray_entity_classes(self) -> List[str]:
        """Return the entity files with a class other than the entity one, or without it."""
        offenders: List[str] = []
        for layer_folder, layer, _ in self._layers():
            for path in self._entity_files(layer_folder, layer):
                tree, entity = self._entity_class(path, layer)
                expected = self._expected(path, layer)
                if entity is None:
                    offenders.append(f"{self._where(path)}: no class named {expected}")
                offenders.extend(
                    f"{self._where(path, node.lineno)}: class {node.name} is not {expected}"
                    for node in tree.body
                    if isinstance(node, ast.ClassDef) and node is not entity
                )
        return sorted(offenders)

    def classes_off_their_base(self) -> List[str]:
        """Return the entity classes that do not extend ``BaseService`` or ``BaseRepository`` from a shared base."""
        offenders: List[str] = []
        for layer_folder, layer, package in self._layers():
            base = self._base(layer)
            for path in self._entity_files(layer_folder, layer):
                tree, entity = self._entity_class(path, layer)
                context = (base, package, layer_folder.parent.parent)
                if entity is not None and not self._extends_base(entity, tree, context, self.MAX_DEPTH):
                    offenders.append(
                        f"{self._where(path, entity.lineno)}: {entity.name} does not extend {base} "
                        f"imported from {self.BASES_PACKAGE} or {package}"
                    )
        return sorted(offenders)

    def repositories_with_other_public_methods(self) -> List[str]:
        """Return the public methods of a repository that are neither one of the five nor one of another record.

        Notes:
            - A record method is async and named ``<operation>_<record>`` (``RECORD_METHOD``), as D581 says.
        """
        offenders: List[str] = []
        for layer_folder, layer, _ in self._layers():
            if layer != self.STORAGE_LAYER:
                continue
            for path in self._entity_files(layer_folder, layer):
                _, entity = self._entity_class(path, layer)
                if entity is None:
                    continue
                offenders.extend(
                    f"{self._where(path, node.lineno)}: public method {node.name} is neither one of the five "
                    "nor an async <operation>_<record> method"
                    for node in entity.body
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                    and not node.name.startswith("_")
                    and node.name not in self.REPOSITORY_METHODS
                    and not (isinstance(node, ast.AsyncFunctionDef) and self.RECORD_METHOD.match(node.name))
                )
        return sorted(offenders)
