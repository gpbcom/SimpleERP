from __future__ import annotations

import ast
import json
from collections import Counter
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Set, Tuple

from tests.conventions.harness.harness_files import HarnessFiles
from tests.conventions.helpers import (
    ALLOWED_IMPORTS,
    DEPENDENCIES_FILE,
    FOLDER_LIMIT,
    FOLDER_LIMIT_IGNORES,
    FRONTEND_FOLDER,
    METHOD_BANNERS,
    NPM_SCOPE,
    PLUGIN_AND_SDK_SOURCE_GLOBS,
    PYDANTIC_BASES,
    REVISION_FUNCTIONS,
    REVISION_VARIABLES,
    ROUTER_CLASS,
    ROUTER_NAME,
    RUNNABLE_BASES,
    SERVICE_LAYERS,
    SHARED_LIBRARY_SOURCE_GLOB,
    SHARED_MODELS_PACKAGE,
    SHARED_MODELS_SOURCE,
    STORAGE_LIBRARY,
    THIRD_PARTY_ATTRIBUTES,
    is_migration_versions_folder,
    package_test_folders,
    service_source_folders,
    source_folders,
)
from tests.conventions.shapes.shape_scanner import ShapeScanner


class ConventionScanner:
    """The rules of ``AGENT.md`` that a test enforces, read from the Python files of one repository tree.

    Attributes:
        root (Path): The root of the repository tree to read.

    Notes:
        Each rule returns its offenders as ``path:line`` texts, so that a test asserts the list is empty. The tree is a
        parameter, so that the rules are also run on a small tree written by their own tests.
    """

    def __init__(self, root: Path) -> None:
        """Keep the root of the tree to read.

        Args:
            root (Path): The root of the repository tree.
        """
        self.root = root

    ############################
    # Internal Helpers Methods #
    ############################

    def _source_folders(self) -> List[Path]:
        """List the Python source folders of the tree.

        Returns:
            The ``src/`` folders.
        """
        return source_folders(self.root)

    def _test_folders(self) -> List[Path]:
        """List the test folders of the packages of the tree.

        Returns:
            The ``tests/`` folders of the packages.
        """
        return package_test_folders(self.root)

    def _parse(self, path: Path) -> ast.Module:
        """Parse one Python file.

        Args:
            path (Path): The file to parse.

        Returns:
            The syntax tree of the file.
        """
        return ast.parse(path.read_text(encoding="utf-8"))

    def _layer_of(self, source: Path, path: Path) -> Tuple[str, Optional[str]]:
        """Return the package of a source file and its layer, or ``None`` when it sits in no layer folder.

        Args:
            source (Path): The ``src/`` folder that holds the file.
            path (Path): The source file.

        Returns:
            The package name, and the layer name or ``None``.
        """
        parts = path.relative_to(source).parts
        if source == self.root / SHARED_MODELS_SOURCE:
            return parts[0], "models"
        if len(parts) >= 3 and parts[1] in ALLOWED_IMPORTS:
            return parts[0], parts[1]
        return parts[0], None

    def _imported(self, node: ast.AST) -> List[str]:
        """List the modules a statement imports, the relative imports left out.

        Args:
            node (ast.AST): The syntax node to inspect.

        Returns:
            The module names imported by the node, empty for any other node.
        """
        if isinstance(node, ast.Import):
            return [alias.name for alias in node.names]
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            return [node.module]
        return []

    def _source_trees(self) -> Iterator[Tuple[Path, Path, ast.Module]]:
        """Parse every Python file of every source folder.

        Yields:
            The source folder, the file and its syntax tree.
        """
        for source in self._source_folders():
            for path in sorted(source.rglob("*.py")):
                yield source, path, self._parse(path)

    def _non_model_trees(self) -> Iterator[Tuple[Path, ast.Module]]:
        """Select the source files outside a ``models`` layer and the shared models.

        Yields:
            The file and its syntax tree.
        """
        for source, path, tree in self._source_trees():
            if self._layer_of(source, path)[1] != "models":
                yield path, tree

    def _library_names(self) -> Set[str]:
        """Collect the names of the classes of ``erp_models`` that are Pydantic models, read without importing it.

        Returns:
            The class names, with the classes that subclass them.
        """
        trees = [
            self._parse(path)
            for path in sorted((self.root / SHARED_MODELS_SOURCE).rglob("*.py"))
            if (self.root / SHARED_MODELS_SOURCE).is_dir()
        ]
        classes = [node for tree in trees for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
        names: Set[str] = set()
        grew = True
        while grew:
            grew = False
            for node in classes:
                if node.name not in names and self.base_names(node) & (PYDANTIC_BASES | names):
                    names.add(node.name)
                    grew = True
        return names

    def _outside_library_sources(self) -> List[Path]:
        """List the ``src/`` folders that hold no model: all but ``backend/models/src``.

        Returns:
            The source folders.
        """
        return [source for source in self._source_folders() if source != self.root / SHARED_MODELS_SOURCE]

    def _packages(self, source: Path) -> List[Path]:
        """List the package folders of a ``src/`` folder, leaving out caches and build metadata.

        Args:
            source (Path): The ``src/`` folder.

        Returns:
            The package folders, sorted.
        """
        return sorted(
            folder
            for folder in source.iterdir()
            if folder.is_dir() and folder.name.isidentifier() and not folder.name.startswith("__")
        )

    def _service_packages(self) -> Set[str]:
        """Collect the names of the packages of the services.

        Returns:
            The package names under the source folders of the services.
        """
        return {package.name for source in service_source_folders(self.root) for package in self._packages(source)}

    def _first_party_packages(self) -> Set[str]:
        """Collect the names of every package under every source folder, found on disk and never listed.

        Returns:
            The package names.
        """
        return {package.name for source in self._source_folders() for package in self._packages(source)}

    def _foreign_imports(self, sources: Set[Path], allowed: Set[str], own: Optional[str] = None) -> List[str]:
        """Report each import of a first-party package outside ``allowed`` and the file's own package.

        Args:
            sources (Set[Path]): The source folders to check.
            allowed (Set[str]): The package names that may be imported.
            own (Optional[str]): The package name to use for every file, or ``None`` to read it from the file.

        Returns:
            One text per offending import.

        Notes:
            ``own`` replaces the file's package name in the offender text, and is allowed in its place.
        """
        first_party = self._first_party_packages()
        offenders: List[str] = []
        for source, path, tree in self._source_trees():
            if source not in sources:
                continue
            package = own or self._layer_of(source, path)[0]
            for node in ast.walk(tree):
                roots = {name.split(".")[0] for name in self._imported(node)}
                offenders += [
                    f"{self.where(path, node)} {package} imports {root}"
                    for root in sorted(roots)
                    if root in first_party and root not in allowed and root != package
                ]
        return offenders

    def _is_import(self, node: ast.stmt) -> bool:
        """Tell whether a module-level statement is an import, or an ``if TYPE_CHECKING:`` block of imports only.

        Args:
            node (ast.stmt): The module-level statement to inspect.

        Returns:
            ``True`` when the statement is an import or such a block.
        """
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            return True
        return (
            isinstance(node, ast.If)
            and ast.unparse(node.test) in ("TYPE_CHECKING", "typing.TYPE_CHECKING")
            and not node.orelse
            and all(isinstance(item, (ast.Import, ast.ImportFrom)) for item in node.body)
        )

    def _is_router(self, node: ast.stmt) -> bool:
        """Tell whether a module-level statement is ``router = APIRouter(...)``.

        Args:
            node (ast.stmt): The module-level statement to inspect.

        Returns:
            ``True`` when the statement is that assignment.
        """
        return (
            isinstance(node, ast.Assign)
            and [ast.unparse(target) for target in node.targets] == [ROUTER_NAME]
            and isinstance(node.value, ast.Call)
            and ast.unparse(node.value.func).split(".")[-1] == ROUTER_CLASS
        )

    def _is_endpoint(self, node: ast.stmt) -> bool:
        """Tell whether a module-level statement is a function that the module's ``router`` decorates.

        Args:
            node (ast.stmt): The module-level statement to inspect.

        Returns:
            ``True`` when the statement is a function decorated by ``router``.
        """
        return isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and any(
            isinstance(decorator, ast.Call)
            and isinstance(decorator.func, ast.Attribute)
            and ast.unparse(decorator.func.value) == ROUTER_NAME
            for decorator in node.decorator_list
        )

    def _api_exception(self, source: Path, path: Path, tree: ast.Module) -> Optional[str]:
        """Return which exception to the module-level rule a source file is: a router module, the providers or none.

        Args:
            source (Path): The ``src/`` folder that holds the file.
            path (Path): The source file.
            tree (ast.Module): The syntax tree of the file.

        Returns:
            ``router``, ``dependencies`` or ``None``.

        Notes:
            Only a service's ``api`` layer has them: a router module holds exactly one ``router = APIRouter(...)``, and
            ``api/dependencies.py`` holds the provider functions.
        """
        if source not in set(service_source_folders(self.root)) or self._layer_of(source, path)[1] != "api":
            return None
        if path.relative_to(source).parts[1:] == ("api", DEPENDENCIES_FILE):
            return "dependencies"
        if sum(self._is_router(node) for node in tree.body) == 1:
            return "router"
        return None

    def _is_revision_name(self, source: Path, path: Path, node: ast.stmt) -> bool:
        """Tell whether a statement is a name an Alembic revision asks for, in ``storage/migrations/versions``.

        Args:
            source (Path): The ``src/`` folder that holds the file.
            path (Path): The source file.
            node (ast.stmt): The module-level statement to inspect.

        Returns:
            ``True`` when the statement defines a revision function or variable in a migration file.
        """
        if source not in set(service_source_folders(self.root)) | {self.root / STORAGE_LIBRARY / "src"}:
            return False
        parts = path.relative_to(source).parts[1:]
        if not is_migration_versions_folder(parts[:-1]):
            return False
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return node.name in REVISION_FUNCTIONS
        if isinstance(node, ast.Assign):
            return [ast.unparse(target) for target in node.targets if ast.unparse(target) in REVISION_VARIABLES] == [
                ast.unparse(target) for target in node.targets
            ]
        return isinstance(node, ast.AnnAssign) and ast.unparse(node.target) in REVISION_VARIABLES

    def _banners(self, lines: List[str], owner: ast.ClassDef) -> List[Tuple[int, str]]:
        """Return the line and the name of each method banner inside a class, in order.

        Args:
            lines (List[str]): The lines of the file.
            owner (ast.ClassDef): The class to search.

        Returns:
            The line number and the banner name of each banner.
        """
        end = owner.end_lineno or owner.lineno
        return [
            (number, name)
            for number in range(owner.lineno, end + 1)
            for name in METHOD_BANNERS
            if lines[number - 1].strip() == f"# {name} #"
        ]

    ############################
    # Publicly Exposed Methods #
    ############################

    def all_trees(self) -> Iterator[Tuple[Path, ast.Module]]:
        """Parse the package sources, the test folders and the converted harness files.

        Yields:
            The file and its syntax tree.

        Notes:
            The harness files of the backlog (``HarnessFiles``) are left out until they are converted (TKT-33).
        """
        for _, path, tree in self._source_trees():
            yield path, tree
        for folder in self._test_folders():
            for path in sorted(folder.rglob("*.py")):
                yield path, self._parse(path)
        for path in HarnessFiles(self.root).converted():
            yield path, self._parse(path)

    def where(self, path: Path, node: ast.AST) -> str:
        """Write where a node is, as ``path:line``.

        Args:
            path (Path): The file of the node.
            node (ast.AST): The syntax node.

        Returns:
            The path relative to the root, a colon and the line number, zero when the node has none.
        """
        return f"{path.relative_to(self.root)}:{getattr(node, 'lineno', 0)}"

    def nested_functions(self) -> List[str]:
        """Find the functions defined inside another function.

        Returns:
            The ``path:line`` of each nested function.
        """
        offenders: List[str] = []
        for path, tree in self.all_trees():
            for outer in ast.walk(tree):
                if isinstance(outer, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    for inner in ast.walk(outer):
                        if inner is not outer and isinstance(inner, (ast.FunctionDef, ast.AsyncFunctionDef)):
                            offenders.append(self.where(path, inner))
        return offenders

    def staticmethods(self) -> List[str]:
        """Find the uses of ``staticmethod``.

        Returns:
            The ``path:line`` of each use.
        """
        return [
            self.where(path, node)
            for path, tree in self.all_trees()
            for node in ast.walk(tree)
            if isinstance(node, ast.Name) and node.id == "staticmethod"
        ]

    def module_level_code(self) -> List[str]:
        """Find the module-level statements beyond the docstring, the imports, the classes and ``__all__``.

        Returns:
            The ``path:line`` and the kind of each statement.

        Notes:
            The one exception is a service's ``api`` layer (AGENT.md, "File shape"): a router module holds its
            ``router = APIRouter(...)`` and the endpoint functions ``router`` decorates, and ``api/dependencies.py``
            holds the provider functions. Anything else at module level there, a logger or a helper function, is
            refused too.
        """
        offenders: List[str] = []
        for source, path, tree in self._source_trees():
            exception = self._api_exception(source, path, tree)
            for index, node in enumerate(tree.body):
                docstring = index == 0 and isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
                if docstring or self._is_import(node) or isinstance(node, ast.ClassDef):
                    continue
                if (
                    isinstance(node, (ast.Assign, ast.AnnAssign))
                    and ast.unparse(node.targets[0] if isinstance(node, ast.Assign) else node.target) == "__all__"
                ):
                    continue
                if self._is_revision_name(source, path, node):
                    continue
                if exception == "router" and (self._is_router(node) or self._is_endpoint(node)):
                    continue
                if exception == "dependencies" and isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                offenders.append(f"{self.where(path, node)} {type(node).__name__}")
        return offenders

    def base_names(self, node: ast.ClassDef) -> Set[str]:
        """Return the names of the bases of a class that are plain or dotted names.

        Args:
            node (ast.ClassDef): The class to read.

        Returns:
            The base names, the last part of a dotted name.
        """
        names: Set[str] = set()
        for base in node.bases:
            if isinstance(base, ast.Name):
                names.add(base.id)
            elif isinstance(base, ast.Attribute):
                names.add(base.attr)
        return names

    def grouped_file(self, path: Path, classes: List[ast.ClassDef]) -> bool:
        """Tell whether a file is one of the two grouped files of D576: ``enums.py``, or grouped exceptions.

        Args:
            path (Path): The file to check.
            classes (List[ast.ClassDef]): The classes of the file.

        Returns:
            ``True`` when the file may hold several classes.
        """
        if path.name == ShapeScanner.ENUMS_FILE:
            known = ShapeScanner.ENUM_BASES | {node.name for node in classes}
            return all(self.base_names(node) & known for node in classes)
        in_folder = ShapeScanner.EXCEPTIONS_FOLDER in path.relative_to(self.root).parts[:-1]
        named = path.name.endswith((ShapeScanner.MODEL_SUFFIX, ShapeScanner.FAMILY_SUFFIX))
        return in_folder and named and all(node.name.startswith("SE") for node in classes)

    def files_with_several_classes(self) -> List[str]:
        """Find the files that hold more than one class and are no grouped file.

        Returns:
            The path of each such file.
        """
        offenders: List[str] = []
        for path, tree in self.all_trees():
            classes = [node for node in tree.body if isinstance(node, ast.ClassDef)]
            if len(classes) > 1 and not self.grouped_file(path, classes):
                offenders.append(str(path.relative_to(self.root)))
        return offenders

    def crowded_folders(self) -> List[str]:
        """Find the folders that hold more Python files than the folder limit.

        Returns:
            One text per folder, with its count.
        """
        counts = Counter(
            path.parent.relative_to(self.root) for path, _ in self.all_trees() if path.name not in FOLDER_LIMIT_IGNORES
        )
        return sorted(f"{folder} holds {count}" for folder, count in counts.items() if count > FOLDER_LIMIT)

    def any_imports(self) -> List[str]:
        """Find the imports of ``Any`` from ``typing``.

        Returns:
            The ``path:line`` of each import.
        """
        return [
            self.where(path, node)
            for path, tree in self.all_trees()
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom)
            and node.module == "typing"
            and any(alias.name == "Any" for alias in node.names)
        ]

    def underscore_instance_attributes(self) -> List[str]:
        """Find the assignments to an instance or class attribute whose name starts with an underscore.

        Returns:
            The ``path:line`` and the attribute name of each assignment.
        """
        offenders: List[str] = []
        for path, tree in self.all_trees():
            for node in ast.walk(tree):
                if not isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                    continue
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                for target in targets:
                    if (
                        isinstance(target, ast.Attribute)
                        and isinstance(target.value, ast.Name)
                        and target.value.id in ("self", "cls")
                        and target.attr.startswith("_")
                        and target.attr not in THIRD_PARTY_ATTRIBUTES
                    ):
                        offenders.append(f"{self.where(path, node)} {target.attr}")
        return offenders

    def underscore_class_attributes(self) -> List[str]:
        """Find the class attributes whose name starts with an underscore.

        Returns:
            The ``path:line`` and the name of each attribute.
        """
        offenders: List[str] = []
        for path, tree in self.all_trees():
            for owner in ast.walk(tree):
                if not isinstance(owner, ast.ClassDef):
                    continue
                for node in owner.body:
                    names: List[str] = []
                    if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                        names = [node.target.id]
                    elif isinstance(node, ast.Assign):
                        names = [target.id for target in node.targets if isinstance(target, ast.Name)]
                    offenders += [
                        f"{self.where(path, node)} {name}"
                        for name in names
                        if name.startswith("_") and name not in THIRD_PARTY_ATTRIBUTES
                    ]
        return offenders

    def layer_imports(self) -> List[str]:
        """Find the imports of a layer of the same package that the layer may not use (``api`` -> ``service`` -> ...).

        Returns:
            The ``path:line`` of each offending import.
        """
        offenders: List[str] = []
        for source, path, tree in self._source_trees():
            package, layer = self._layer_of(source, path)
            if layer is None or source == self.root / SHARED_MODELS_SOURCE:
                continue
            allowed = ALLOWED_IMPORTS[layer]
            for node in ast.walk(tree):
                for name in self._imported(node):
                    parts = name.split(".")
                    target = parts[1] if parts[0] == package and len(parts) > 1 else parts[0]
                    if target in ALLOWED_IMPORTS and target not in allowed:
                        offenders.append(f"{self.where(path, node)} {layer} imports {target}")
        return offenders

    def foreign_service_imports(self) -> List[str]:
        """Find the imports of a service's package from anywhere but that service: a service never imports another.

        Returns:
            The ``path:line`` of each offending import.
        """
        services = self._service_packages()
        offenders: List[str] = []
        for source, path, tree in self._source_trees():
            package = self._layer_of(source, path)[0]
            for node in ast.walk(tree):
                for name in self._imported(node):
                    root = name.split(".")[0]
                    if root in services and root != package:
                        offenders.append(f"{self.where(path, node)} {package} imports {root}")
        return offenders

    def top_level_layer_packages(self) -> List[str]:
        """Find the layer folders put straight under a ``src/``: services share one environment, so they would collide.

        Returns:
            The path of each such folder.
        """
        return [
            str((source / layer).relative_to(self.root))
            for source in self._source_folders()
            for layer in ALLOWED_IMPORTS
            if (source / layer).exists()
        ]

    def services_missing_layers(self) -> List[str]:
        """Report the layers a service package lacks: ``api``, ``service`` and ``storage`` (D581).

        Returns:
            One text per missing layer folder.
        """
        return [
            f"{package.relative_to(self.root)} has no {layer}/"
            for source in service_source_folders(self.root)
            for package in self._packages(source)
            if package.name not in ALLOWED_IMPORTS
            for layer in SERVICE_LAYERS
            if not (package / layer).is_dir()
        ]

    def models_outside_the_library(self) -> List[str]:
        """Report each Pydantic model outside ``backend/models/src`` (D581).

        Returns:
            The ``path:line`` and the name of each model.
        """
        pydantic = PYDANTIC_BASES | self._library_names()
        sources = self._outside_library_sources()
        return [
            f"{self.where(path, node)} {node.name}"
            for source, path, tree in self._source_trees()
            if source in sources
            for node in ast.walk(tree)
            if isinstance(node, ast.ClassDef) and self.base_names(node) & pydantic
        ]

    def models_packages_outside_the_library(self) -> List[str]:
        """Report each ``models/`` folder of a package outside ``backend/models/src``.

        Returns:
            The path of each such folder, sorted.
        """
        return sorted(
            str((package / "models").relative_to(self.root))
            for source in self._outside_library_sources()
            for package in self._packages(source)
            if (package / "models").is_dir()
        )

    def lifecycle_offenders(self) -> List[str]:
        """Find the classes that use ``start`` or ``stop``, or that have ``run`` without a lifecycle base class.

        Returns:
            One text per offending class.
        """
        offenders: List[str] = []
        for path, tree in self._non_model_trees():
            for node in tree.body:
                if not isinstance(node, ast.ClassDef):
                    continue
                methods = {item.name for item in node.body if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))}
                bases = {ast.unparse(base) for base in node.bases}
                if "start" in methods or "stop" in methods:
                    offenders.append(f"{self.where(path, node)} {node.name} uses start or stop")
                if "run" in methods and not bases & RUNNABLE_BASES and node.name not in RUNNABLE_BASES:
                    offenders.append(f"{self.where(path, node)} {node.name} has run but no lifecycle base class")
        return offenders

    def node_offenders(self) -> List[str]:
        """Find the task graph nodes that have no async ``__call__`` or that have a ``run`` method.

        Returns:
            The ``path:line`` of each offending class.
        """
        offenders: List[str] = []
        for path, tree in self._non_model_trees():
            for node in tree.body:
                if isinstance(node, ast.ClassDef) and node.name.endswith("Node"):
                    methods = {item.name for item in node.body if isinstance(item, ast.AsyncFunctionDef)}
                    if "__call__" not in methods or "run" in methods:
                        offenders.append(self.where(path, node))
        return offenders

    def async_before_sync(self) -> List[str]:
        """Find the sync methods declared after an async method of the same banner section of their class.

        Returns:
            One text per offending method.

        Notes:
            A class with no banner, such as a test class, is one section.
        """
        offenders: List[str] = []
        for path, tree in self.all_trees():
            lines = path.read_text(encoding="utf-8").splitlines()
            for owner in ast.walk(tree):
                if not isinstance(owner, ast.ClassDef):
                    continue
                banners = self._banners(lines, owner)
                last_async: Dict[str, str] = {}
                for item in owner.body:
                    if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        continue
                    section = next((name for line, name in reversed(banners) if line < item.lineno), "")
                    if isinstance(item, ast.AsyncFunctionDef):
                        last_async[section] = item.name
                    elif section in last_async:
                        where = f" in {section}" if section else ""
                        method = f"{owner.name}.{item.name}"
                        offenders.append(f"{self.where(path, item)} {method} after async {last_async[section]}{where}")
        return offenders

    def npm_scope_offenders(self) -> List[str]:
        """Find the front-end ``package.json`` files whose package name is not in the ``@simpleerp`` scope.

        Returns:
            The path and the name of each offending package.

        Notes:
            Installed dependencies under ``node_modules`` are not SimpleERP's packages, so they are left out.
        """
        offenders: List[str] = []
        for path in sorted(self.root.glob(f"{FRONTEND_FOLDER}/**/package.json")):
            if "node_modules" in path.relative_to(self.root).parts:
                continue
            name = json.loads(path.read_text(encoding="utf-8")).get("name", "")
            if not str(name).startswith(f"{NPM_SCOPE}/"):
                offenders.append(f"{path.relative_to(self.root)} {name or '(no name)'}".rstrip())
        return offenders

    def models_outside_models(self) -> List[str]:
        """Find the classes outside the models layers that subclass ``BaseModel`` directly.

        Returns:
            The ``path:line`` of each class.
        """
        return [
            self.where(path, node)
            for path, tree in self._non_model_trees()
            for node in ast.walk(tree)
            if isinstance(node, ast.ClassDef)
            and any(isinstance(base, ast.Name) and base.id == "BaseModel" for base in node.bases)
        ]

    def shared_models_imports(self) -> List[str]:
        """Find the imports of any first-party package other than ``erp_models`` itself, in the shared models.

        Returns:
            One text per offending import.
        """
        sources = {self.root / SHARED_MODELS_SOURCE}
        return self._foreign_imports(sources, {SHARED_MODELS_PACKAGE}, SHARED_MODELS_PACKAGE)

    def shared_library_imports(self) -> List[str]:
        """Find the imports, in a shared library, of a service, a plugin or the SDK.

        Returns:
            One text per offending import.
        """
        sources = set(self.root.glob(SHARED_LIBRARY_SOURCE_GLOB))
        libraries = {package.name for source in sources for package in self._packages(source)}
        return self._foreign_imports(sources, {SHARED_MODELS_PACKAGE} | libraries)

    def plugin_and_sdk_imports(self) -> List[str]:
        """Find the imports, in a plugin or the SDK, of any first-party package but ``erp_models`` and its own.

        Returns:
            One text per offending import.
        """
        sources = {folder for pattern in PLUGIN_AND_SDK_SOURCE_GLOBS for folder in self.root.glob(pattern)}
        return self._foreign_imports(sources, {SHARED_MODELS_PACKAGE})
