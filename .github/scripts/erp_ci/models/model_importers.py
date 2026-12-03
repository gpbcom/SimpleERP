from __future__ import annotations

# Standard library imports
import ast
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple

# First-party imports
from erp_ci.changes.change_discovery import ChangeDiscovery


class ModelImporters:
    """The workspace packages that import each module of ``erp_models``, read from their imports (D576, Q3b).

    Attributes:
        FILE (str): The committed map, ``backend/models/importers.yaml``.
        MODELS (str): The folder of the models library, which is no importer of itself.
        SOURCE (str): The folder of the ``erp_models`` package.
        PACKAGE (str): The import name of the models library.
        WRITE_COMMAND (str): The command that writes the map.
        HEADER (Tuple[str, ...]): The comment lines at the top of the map.
        CODE_FOLDERS (Tuple[str, ...]): The folders of a package whose imports count.
        SKIPPED_PARTS (FrozenSet[str]): The folders that hold no code of the package.
        discovery (ChangeDiscovery): The folders of the repository, in both layouts.
        root (Path): The root of the repository read.
        internal (Dict[str, Set[str]]): The modules of ``erp_models`` each module runs when imported, read once.
        logger (Logger): Logger instance.

    Notes:
        - **A module is imported as Python runs it**: importing ``erp_models.a.b`` runs ``a/b.py`` (or
          ``a/b/__init__.py``), every package ``__init__.py`` above it, and every module of ``erp_models`` those
          modules import in turn. A re-export through an ``__init__.py`` therefore counts, and so does a module that
          an imported module uses, so that a change to it selects every package it can break.
        - Imports from inside ``erp_models`` make no importer: the models library is left out of the values.
        - The keys are modules, never folders, because a kind folder mixes owners (D576, section 2.3).
        - CI, the test and the writer all use this one scanner, run on the tree they are given.
    """

    FILE: ClassVar[str] = "backend/models/importers.yaml"
    MODELS: ClassVar[str] = "backend/models"
    SOURCE: ClassVar[str] = "backend/models/src/erp_models"
    PACKAGE: ClassVar[str] = "erp_models"
    WRITE_COMMAND: ClassVar[str] = "python3 .github/scripts/models/importers.py write"
    HEADER: ClassVar[Tuple[str, ...]] = (
        "# The workspace packages that import each module of erp_models. Generated: never edit by hand.",
        f"# Write: {WRITE_COMMAND}",
        "# Check: tests/ci/models/test_model_importers.py",
    )
    CODE_FOLDERS: ClassVar[Tuple[str, ...]] = ("src", "tests")
    SKIPPED_PARTS: ClassVar[FrozenSet[str]] = frozenset({"__pycache__", ".venv", "node_modules"})

    def __init__(self, discovery: ChangeDiscovery, logger: Optional[Logger] = None) -> None:
        """Create the scanner of one repository.

        Args:
            discovery (ChangeDiscovery): The folders of the repository.
            logger (Optional[Logger]): Logger instance.
        """
        self.discovery = discovery
        self.root = discovery.root
        self.internal: Dict[str, Set[str]] = {}
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _module_file(self, dotted: str) -> Optional[str]:
        """Return the module of ``erp_models`` a dotted name stands for, relative to the package, if it exists.

        Args:
            dotted (str): The dotted name of a module, such as ``erp_models.ids``.

        Returns:
            Optional[str]: The path of the module file relative to the package, or None when it does not exist.
        """
        parts = dotted.split(".")
        if parts[0] != self.PACKAGE:
            return None
        inner = "/".join(parts[1:])
        candidates = [f"{inner}.py", f"{inner}/__init__.py"] if inner else ["__init__.py"]
        return next((name for name in candidates if (self.root / self.SOURCE / name).is_file()), None)

    def _run_by(self, dotted: str) -> Set[str]:
        """Return the modules that importing a dotted name runs: the module and every package above it.

        Args:
            dotted (str): The dotted name of a module.

        Returns:
            Set[str]: The files of the module and of every package above it that exist in ``erp_models``.
        """
        parts = dotted.split(".")
        found = {self._module_file(".".join(parts[:depth])) for depth in range(1, len(parts) + 1)}
        return {name for name in found if name}

    def _parse(self, path: Path) -> Optional[ast.Module]:
        """Parse one Python file, None when it cannot be read or parsed.

        Args:
            path (Path): The Python file to parse.

        Returns:
            Optional[ast.Module]: The syntax tree, or None when the file cannot be read or parsed.
        """
        try:
            return ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, UnicodeDecodeError) as error:
            self.logger.warning(
                "%s cannot be parsed (%s). "  # noqa: E501
                "Its imports are left out.",
                path,
                type(error).__name__,
            )
            return None

    def _imported_names(self, tree: ast.Module, package: Optional[str]) -> Set[str]:
        """Return the dotted names of ``erp_models`` a module imports, its relative imports resolved from ``package``.

        Args:
            tree (ast.Module): The syntax tree of the module.
            package (Optional[str]): The dotted package of the module, None when relative imports are skipped.

        Returns:
            Set[str]: The dotted names of ``erp_models`` that the module imports.

        Notes:
            ``from x import y`` yields ``x`` and ``x.y``: ``y`` is a submodule when such a module exists, and
            ``_module_file`` finds none otherwise.
        """
        names: Set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names |= {alias.name for alias in node.names}
            elif isinstance(node, ast.ImportFrom):
                base = node.module or ""
                if node.level:
                    if package is None:
                        continue
                    parts = package.split(".")
                    kept = parts[: len(parts) - (node.level - 1)] if node.level > 1 else parts
                    base = ".".join([*kept, base] if base else kept)
                names.add(base)
                names |= {f"{base}.{alias.name}" for alias in node.names if alias.name != "*"}
        return {name for name in names if name == self.PACKAGE or name.startswith(f"{self.PACKAGE}.")}

    def _internal_imports(self, module: str) -> Set[str]:
        """Return the modules of ``erp_models`` that one of its modules runs when it is imported, read once.

        Args:
            module (str): The path of a module of ``erp_models``, relative to the package.

        Returns:
            Set[str]: The modules of ``erp_models`` that the module runs when it is imported.
        """
        if module not in self.internal:
            tree = self._parse(self.root / self.SOURCE / module)
            parts = [self.PACKAGE, *module.removesuffix(".py").split("/")]
            package = ".".join(parts[:-1])
            found: Set[str] = set()
            for name in self._imported_names(tree, package) if tree else set():
                found |= self._run_by(name)
            self.internal[module] = found - {module}
        return self.internal[module]

    def _closure(self, start: Set[str]) -> Set[str]:
        """Return the modules ``start`` runs, with every module of ``erp_models`` they import in turn.

        Args:
            start (Set[str]): The modules to start from.

        Returns:
            Set[str]: The start modules and every module they run in turn.
        """
        seen = set(start)
        waiting = sorted(start)
        while waiting:
            for name in self._internal_imports(waiting.pop()):
                if name not in seen:
                    seen.add(name)
                    waiting.append(name)
        return seen

    def _code_files(self, folder: str) -> List[Path]:
        """Return the Python files of a package's ``src/`` and ``tests/``, caches and environments left out.

        Args:
            folder (str): The package folder, relative to the repository root.

        Returns:
            List[Path]: The Python files of its ``src/`` and ``tests/``.
        """
        found: List[Path] = []
        for sub in self.CODE_FOLDERS:
            base = self.root / folder / sub
            if base.is_dir():
                found += [
                    path
                    for path in sorted(base.rglob("*.py"))
                    if not self.SKIPPED_PARTS & set(path.relative_to(base).parts[:-1])
                ]
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def modules(self) -> List[str]:
        """Return every module of ``erp_models``, relative to the package, ``__init__.py`` files included.

        Returns:
            List[str]: The module paths, sorted.
        """
        source = self.root / self.SOURCE
        if not source.is_dir():
            return []
        return sorted(
            path.relative_to(source).as_posix()
            for path in source.rglob("*.py")
            if not self.SKIPPED_PARTS & set(path.relative_to(source).parts[:-1])
        )

    def importers(self) -> Dict[str, List[str]]:
        """Return each module of ``erp_models`` with the workspace packages that import it.

        Returns:
            Dict[str, List[str]]: The sorted distribution names of each module, ``[]`` for a module nothing imports.
        """
        found: Dict[str, Set[str]] = {module: set() for module in self.modules()}
        for package in self.discovery.workspace_packages():
            if package.folder == self.MODELS:
                continue
            start: Set[str] = set()
            for path in self._code_files(package.folder):
                tree = self._parse(path)
                for name in self._imported_names(tree, None) if tree else set():
                    start |= self._run_by(name)
            for module in self._closure(start):
                found.setdefault(module, set()).add(package.name)
        self.logger.debug("Read the importers of %d modules of %s.", len(found), self.PACKAGE)
        return {module: sorted(names) for module, names in sorted(found.items())}

    def render(self) -> str:
        """Write the map as the committed file holds it, one module per line.

        Returns:
            str: The text of ``importers.yaml``.
        """
        importers = self.importers()
        lines = [*self.HEADER, "modules:" if importers else "modules: {}"]
        lines += [f"  {module}: [{', '.join(names)}]" for module, names in importers.items()]
        return "\n".join(lines) + "\n"

    def committed(self) -> Optional[str]:
        """Return the text of the committed map, None when there is none.

        Returns:
            Optional[str]: The text of ``importers.yaml``.
        """
        path = self.root / self.FILE
        return path.read_text(encoding="utf-8") if path.is_file() else None

    def is_fresh(self) -> bool:
        """Tell whether the committed map matches the imports of the tree.

        Returns:
            bool: True when it does, or when there is neither a map nor an ``erp_models`` package.
        """
        committed = self.committed()
        if committed is None:
            return not (self.root / self.SOURCE).is_dir()
        return committed == self.render()

    def write(self) -> Path:
        """Write the map from the imports of the tree.

        Returns:
            Path: The file written.
        """
        path = self.root / self.FILE
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.render(), encoding="utf-8")
        self.logger.info("Wrote %s.", self.FILE)
        return path
