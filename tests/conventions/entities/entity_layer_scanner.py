from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import ClassVar, FrozenSet, List, Optional, Set, Tuple

from tests.conventions.helpers import ENTITY_LAYERS_PENDING, distribution_name, service_folders


class EntityLayerScanner:
    """The entity rules of the ``service/`` and ``storage/`` layers of a micro-service (D576), read from one tree.

    One service and one repository per entity: ``service/<entity>/<entity>_service.py`` holds ``<Entity>Service`` and
    ``storage/<entity>/<entity>_repository.py`` holds ``<Entity>Repository``, each on its abstract generic base. Each
    rule returns its offenders as ``path:line reason`` texts, sorted, so that a test asserts the list is empty. Only the
    services found through ``service_folders`` and whose distribution is not in ``ENTITY_LAYERS_PENDING`` are read, so
    a new service needs no change here.

    Attributes:
        SERVICE_LAYER (str): The folder of the business rules.
        STORAGE_LAYER (str): The folder of the repositories.
        SERVICE_BASE (str): The base every entity service extends.
        REPOSITORY_BASE (str): The base every entity repository extends.
        BASES_PACKAGE (str): The shared package that defines the bases.
        SERVICE_EXTRA_FOLDERS (FrozenSet[str]): The folders of ``service/`` that are not entities.
        STORAGE_EXTRA_FOLDERS (FrozenSet[str]): The folders of ``storage/`` that are not entities.
        REPOSITORY_METHODS (FrozenSet[str]): The only public methods of a repository.
        IGNORED_FILES (FrozenSet[str]): The files no rule reads.
        EXCEPTIONS_FOLDER (str): The folder of the exceptions, in an entity folder.
        SNAKE_CASE (re.Pattern[str]): What an entity folder name looks like.
        root (Path): The repository tree read.
    """

    SERVICE_LAYER: ClassVar[str] = "service"
    STORAGE_LAYER: ClassVar[str] = "storage"
    SERVICE_BASE: ClassVar[str] = "BaseService"
    REPOSITORY_BASE: ClassVar[str] = "BaseRepository"
    BASES_PACKAGE: ClassVar[str] = "erp_entities"
    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "factories", "jobs"})
    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions"})
    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({"create", "read", "update", "delete", "list"})
    IGNORED_FILES: ClassVar[FrozenSet[str]] = frozenset({"__init__.py", "conftest.py"})
    EXCEPTIONS_FOLDER: ClassVar[str] = "exceptions"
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
            if distribution_name(service) in ENTITY_LAYERS_PENDING or not source.is_dir():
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

    def _extras(self, layer: str) -> FrozenSet[str]:
        """Return the folders of a layer that are not entities."""
        return self.SERVICE_EXTRA_FOLDERS if layer == self.SERVICE_LAYER else self.STORAGE_EXTRA_FOLDERS

    def _pascal(self, folder_name: str) -> str:
        """Return the PascalCase of a snake-case name."""
        return "".join(word.capitalize() for word in folder_name.split("_"))

    def _expected(self, path: Path, layer: str) -> str:
        """Return the name of the class an entity file must hold."""
        return f"{self._pascal(path.parent.name)}{self._pascal(self._suffix(layer))}"

    def _is_stray(self, relative: Tuple[str, ...], layer: str) -> bool:
        """Tell whether a file, given by its path parts under its layer, is outside the shape of the layer."""
        if len(relative) == 1:
            return True
        if relative[0] in self._extras(layer):
            return False
        if not self.SNAKE_CASE.match(relative[0]):
            return True
        if len(relative) == 2:
            return relative[1] != f"{relative[0]}_{self._suffix(layer)}.py"
        return relative[1] != self.EXCEPTIONS_FOLDER

    def _entity_files(self, layer_folder: Path, layer: str) -> List[Path]:
        """Return the entity files of a layer, ``<entity>/<entity>_service.py`` or ``..._repository.py``."""
        found: List[Path] = []
        for path in self._files(layer_folder):
            relative = path.relative_to(layer_folder).parts
            if len(relative) != 2 or relative[0] in self._extras(layer) or not self.SNAKE_CASE.match(relative[0]):
                continue
            if relative[1] == f"{relative[0]}_{self._suffix(layer)}.py":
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

    ############################
    # Publicly Exposed Methods #
    ############################

    def stray_layer_files(self) -> List[str]:
        """Return the files of a layer that are neither an entity file, nor in an extra folder, nor an exception."""
        offenders: List[str] = []
        for layer_folder, layer, _ in self._layers():
            for path in self._files(layer_folder):
                if self._is_stray(path.relative_to(layer_folder).parts, layer):
                    offenders.append(f"{self._where(path)}: a file of the {layer} layer outside its entity folders")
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
                if entity is not None and not self._has_base(entity, base, self._bound_names(tree, package)):
                    offenders.append(
                        f"{self._where(path, entity.lineno)}: {entity.name} does not extend {base} "
                        f"imported from {self.BASES_PACKAGE} or {package}"
                    )
        return sorted(offenders)

    def repositories_with_other_public_methods(self) -> List[str]:
        """Return the public methods of a repository that are not one of the five of ``REPOSITORY_METHODS``."""
        offenders: List[str] = []
        for layer_folder, layer, _ in self._layers():
            if layer != self.STORAGE_LAYER:
                continue
            for path in self._entity_files(layer_folder, layer):
                _, entity = self._entity_class(path, layer)
                if entity is None:
                    continue
                offenders.extend(
                    f"{self._where(path, node.lineno)}: public method {node.name} is not one of the five"
                    for node in entity.body
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                    and not node.name.startswith("_")
                    and node.name not in self.REPOSITORY_METHODS
                )
        return sorted(offenders)
