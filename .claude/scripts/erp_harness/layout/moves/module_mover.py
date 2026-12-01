from __future__ import annotations

# Standard library imports
import ast
import os
import shutil
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple

# First-party imports
from erp_harness.layout.models.exceptions import SEModuleMoveConflictError
from erp_harness.layout.models.module_move import ModuleMove
from erp_harness.layout.moves.dotted_names import DottedNames
from erp_harness.layout.moves.import_rewriter import ImportRewriter


class ModuleMover:
    """Move Python modules and packages, and rewrite every import of them.

    Attributes:
        SCANNED (Tuple[str, ...]): The folders whose ``.py`` files are rewritten.
        SKIPPED (FrozenSet[str]): The folder names that are never entered.
        root (Path): The root of the repository to work on.
        names (DottedNames): The dotted names of paths.
        logger (Logger): Logger instance.

    Notes:
        - **A second run of the same moves changes nothing**: a move whose source is gone and whose target exists is
          done, and a run with no pending move returns at once.
        - A ``tests.`` import is rewritten only in the files that sat, before the move, under the same package root
          as the move's source, because every package has its own ``tests`` package.
        - A name that a moved package re-exports from its ``__init__.py`` follows its module: the re-exports are
          read before the move.
    """

    SCANNED: ClassVar[Tuple[str, ...]] = ("backend", "plugins", "sdk", "tests")
    SKIPPED: ClassVar[FrozenSet[str]] = frozenset({".git", ".venv", "node_modules", "__pycache__", "worktrees"})

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the mover.

        Args:
            root (Path): The root of the repository to work on.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)
        self.names = DottedNames(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _conflict(self, message: str) -> SEModuleMoveConflictError:
        """Log a conflict and build its exception.

        Args:
            message (str): What is in conflict.

        Returns:
            SEModuleMoveConflictError: The exception to raise.
        """
        self.logger.error("%s", message)
        return SEModuleMoveConflictError(message)

    def _files_under(self, folder: Path) -> List[Path]:
        """List the files of a folder, or the folder itself when it is a file, skipping the skipped folders.

        Args:
            folder (Path): A file or a folder.

        Returns:
            List[Path]: The files, sorted.
        """
        if folder.is_file():
            return [folder]
        found: List[Path] = []
        for current, folders, files in os.walk(folder):
            folders[:] = [name for name in folders if name not in self.SKIPPED]
            found.extend(Path(current) / name for name in files)
        return sorted(found)

    def _python_files(self) -> List[str]:
        """List the repository-relative paths of the ``.py`` files to rewrite.

        Returns:
            List[str]: The paths, sorted.
        """
        found: List[str] = []
        for name in self.SCANNED:
            for path in self._files_under(self.root / name) if (self.root / name).is_dir() else []:
                if path.suffix == ".py":
                    found.append(path.relative_to(self.root).as_posix())
        return sorted(found)

    def _modules(self, moves: List[ModuleMove]) -> Dict[str, str]:
        """Map the old dotted module of each move to its new one.

        Args:
            moves (List[ModuleMove]): The moves.

        Returns:
            Dict[str, str]: The old dotted module, mapped to the new one.
        """
        modules: Dict[str, str] = {}
        for move in moves:
            old, new = self.names.module_of(move.source), self.names.module_of(move.target)
            if old is None or new is None:
                self.logger.warning(
                    "The move of %s is under no src or tests folder, so no import follows it.", move.source
                )
                continue
            modules[old] = new
        return modules

    def _initializers(self, move: ModuleMove) -> List[Path]:
        """List the ``__init__.py`` files whose re-exports a move can change.

        Args:
            move (ModuleMove): The move.

        Returns:
            List[Path]: The files that exist: the folder's own and its sub-packages', or the parent package's.
        """
        source = self.root / move.source
        if source.is_dir():
            return [path for path in self._files_under(source) if path.name == "__init__.py"]
        init = source.parent / "__init__.py"
        return [init] if init.is_file() and source.name != "__init__.py" else []

    def _exports(self, init: Path, mapper: ImportRewriter) -> Dict[Tuple[str, str], str]:
        """Find the names a package re-exports from a module that moves.

        Args:
            init (Path): An ``__init__.py`` file.
            mapper (ImportRewriter): The rewriter that maps the moved modules.

        Returns:
            Dict[Tuple[str, str], str]: ``(package, name)`` mapped to the new module of the name.
        """
        package = self.names.module_of(init.relative_to(self.root).as_posix())
        if package is None:
            return {}
        try:
            tree = ast.parse(init.read_text(encoding="utf-8"))
        except SyntaxError:
            self.logger.warning("%s does not parse, so its re-exports are not followed.", init)
            return {}
        found: Dict[Tuple[str, str], str] = {}
        for node in ast.walk(tree):
            if not isinstance(node, ast.ImportFrom) or node.level > len(package.split(".")) + 1:
                continue
            base = package.split(".")[: len(package.split(".")) - node.level + 1] if node.level else []
            origin = ".".join(base + ([node.module] if node.module else []))
            new_origin = mapper.map_module(origin)
            if new_origin is None:
                continue
            new_package = mapper.map_module(package)
            implied = new_package + origin[len(package) :] if new_package and origin.startswith(package) else None
            if new_origin == implied:
                continue
            for alias in node.names:
                if alias.name != "*" and alias.asname in (None, alias.name):
                    found[(package, alias.name)] = new_origin
        return found

    def _is_tests(self, move: ModuleMove) -> bool:
        """Tell whether a move is of a ``tests`` module.

        Args:
            move (ModuleMove): The move.

        Returns:
            bool: ``True`` when the module of its source starts at ``tests``.
        """
        module = self.names.module_of(move.source) or ""
        return module == "tests" or module.startswith("tests.")

    def _new_folders(self, target: Path) -> List[Path]:
        """List the parent folders of a target that do not exist yet, outermost first.

        Args:
            target (Path): The target of a move.

        Returns:
            List[Path]: The missing folders.
        """
        missing: List[Path] = []
        folder = target.parent
        while not folder.exists() and folder != self.root:
            missing.append(folder)
            folder = folder.parent
        return list(reversed(missing))

    def _relocate(self, move: ModuleMove) -> List[str]:
        """Move one source to its target, creating the folders and the ``__init__.py`` files of the new packages.

        Args:
            move (ModuleMove): The move.

        Returns:
            List[str]: The repository-relative paths of the files moved or created.
        """
        source, target = self.root / move.source, self.root / move.target
        changed: List[str] = []
        for folder in self._new_folders(target):
            folder.mkdir()
            relative = folder.relative_to(self.root).as_posix()
            if "src" in folder.relative_to(self.root).parts and self.names.module_of(relative) is not None:
                (folder / "__init__.py").write_text("", encoding="utf-8")
                changed.append((folder / "__init__.py").relative_to(self.root).as_posix())
        shutil.move(str(source), str(target))
        changed.extend(path.relative_to(self.root).as_posix() for path in self._files_under(target))
        self.logger.info("Moved %s to %s.", move.source, move.target)
        return changed

    def _prune(self, folder: Path) -> None:
        """Remove a folder left empty by a move, and the empty folders above it.

        Args:
            folder (Path): The folder that held the source.
        """
        while folder != self.root and folder.is_dir():
            if self.names.module_of(folder.relative_to(self.root).as_posix()) in (None, "tests"):
                return
            if any(entry.name != "__pycache__" for entry in folder.iterdir()):
                return
            shutil.rmtree(folder)
            self.logger.debug("Removed the empty folder %s.", folder)
            folder = folder.parent

    ############################
    # Publicly Exposed Methods #
    ############################

    def pending(self, moves: List[ModuleMove]) -> List[ModuleMove]:
        """List the moves still to do.

        Args:
            moves (List[ModuleMove]): The moves of a plan.

        Returns:
            List[ModuleMove]: The moves whose source exists and whose target does not.

        Raises:
            SEModuleMoveConflictError: When two moves share a target, or a move has its source and target both
                missing or both present.
        """
        todo: List[ModuleMove] = []
        targets: Set[str] = set()
        for move in moves:
            if move.target in targets:
                raise self._conflict(f"Two moves share the target {move.target}.")
            targets.add(move.target)
            source_exists = (self.root / move.source).exists()
            target_exists = (self.root / move.target).exists()
            if source_exists and target_exists:
                raise self._conflict(f"Both {move.source} and its target {move.target} exist.")
            if not source_exists and not target_exists:
                raise self._conflict(f"Neither {move.source} nor its target {move.target} exists.")
            if source_exists:
                todo.append(move)
            else:
                self.logger.debug("The move of %s is already done.", move.source)
        return todo

    def rewriter(self, moves: List[ModuleMove]) -> ImportRewriter:
        """Build the rewriter of moves, from the moves and from the re-exports of the moved packages.

        Args:
            moves (List[ModuleMove]): The moves, whose sources still exist.

        Returns:
            ImportRewriter: The rewriter of their imports.
        """
        modules = self._modules(moves)
        mapper = ImportRewriter(modules, {}, self.logger)
        exports: Dict[Tuple[str, str], str] = {}
        for move in moves:
            for init in self._initializers(move):
                exports.update(self._exports(init, mapper))
        self.logger.debug("Mapped %d modules and %d re-exported names.", len(modules), len(exports))
        return ImportRewriter(modules, exports, self.logger)

    def apply(self, moves: List[ModuleMove]) -> List[str]:
        """Move each pending source to its target, then rewrite every import of the moved modules.

        Args:
            moves (List[ModuleMove]): The moves of a plan.

        Returns:
            List[str]: The sorted repository-relative paths of the files moved or changed, empty when every move
                was already done.

        Raises:
            SEModuleMoveConflictError: When a move is in conflict, before anything is changed.
        """
        todo = self.pending(moves)
        if not todo:
            self.logger.info("Every move is already done.")
            return []
        source_rewriter = self.rewriter([move for move in todo if not self._is_tests(move)])
        roots = sorted({self.names.package_root_of(move.source) or "" for move in todo if self._is_tests(move)})
        tests_rewriters = {
            root: self.rewriter(
                [m for m in todo if self._is_tests(m) and (self.names.package_root_of(m.source) or "") == root]
            )
            for root in roots
        }
        origins: Dict[str, str] = {}
        for move in todo:
            for path in self._files_under(self.root / move.source):
                relative = path.relative_to(self.root).as_posix()
                origins[move.target + relative[len(move.source) :]] = relative
        changed: Set[str] = set()
        for move in todo:
            changed.update(self._relocate(move))
            self._prune((self.root / move.source).parent)
        for relative in self._python_files():
            origin = origins.get(relative, relative)
            path = self.root / relative
            text = path.read_bytes().decode("utf-8")
            result = source_rewriter.rewrite(text)
            origin_root = self.names.package_root_of(origin)
            group = tests_rewriters.get(origin_root) if origin_root is not None else None
            if group is not None:
                result = group.rewrite(result)
            if result != text:
                path.write_bytes(result.encode("utf-8"))
                changed.add(relative)
                self.logger.info("Rewrote the imports of %s.", relative)
        return sorted(changed)
