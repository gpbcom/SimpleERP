from __future__ import annotations

# Standard library imports
import ast
import re
import shutil
from logging import Logger, getLogger
from operator import attrgetter
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Pattern, Set, Tuple

# First-party imports
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove


class ExceptionGrouper:
    """Group the one-class files of every ``exceptions/`` package of a source folder by model and by family.

    Attributes:
        EXCEPTIONS (str): The name of the folders that are grouped.
        GROUPED_SUFFIXES (Tuple[str, ...]): The endings of the files that are already grouped, and left as they are.
        FUTURE (str): The first line of every written module.
        MAX_FILES (int): The most Python files a folder may hold.
        UNCOUNTED (FrozenSet[str]): The files that do not count towards ``MAX_FILES``.
        LINE_MAX (int): The longest line written.
        MODEL_ROOT (Pattern[str]): The name of the root of a model's exceptions, ``SEInvalid<Model>Exception``.
        FAMILY_ROOT (Pattern[str]): The name of the root of a layer's errors, ``SE<Domain>Error``.
        SNAKE (Pattern[str]): Where the snake case of a class name puts an underscore.
        source (Path): The ``src/`` folder of the package.
        logger (Logger): Logger instance.

    Notes:
        - **The whole change is planned before the first write**, so that a refusal leaves the tree unchanged.
        - The files written are ``*_exceptions.py`` and ``*_errors.py``, which later calls leave as they are: a second
          call plans nothing and writes nothing.
        - The callers' imports are not rewritten here: ``ImportRewriter`` does it from the moves returned.
    """

    EXCEPTIONS: ClassVar[str] = "exceptions"
    GROUPED_SUFFIXES: ClassVar[Tuple[str, ...]] = ("_exceptions.py", "_errors.py")
    FUTURE: ClassVar[str] = "from __future__ import annotations"
    MAX_FILES: ClassVar[int] = 5
    UNCOUNTED: ClassVar[FrozenSet[str]] = frozenset({"__init__.py", "conftest.py"})
    LINE_MAX: ClassVar[int] = 120
    MODEL_ROOT: ClassVar[Pattern[str]] = re.compile(r"^SEInvalid([A-Za-z0-9]+)Exception$")
    FAMILY_ROOT: ClassVar[Pattern[str]] = re.compile(r"^SE([A-Za-z0-9]+)Error$")
    SNAKE: ClassVar[Pattern[str]] = re.compile(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")

    def __init__(self, source: Path, logger: Optional[Logger] = None) -> None:
        """Create the grouping of one source folder.

        Args:
            source (Path): The ``src/`` folder of the package.
            logger (Optional[Logger]): Logger instance.
        """
        self.source = source
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _refusal(self, message: str) -> SEShapeCodemodError:
        """Log a refusal at ``ERROR`` and build its exception.

        Args:
            message (str): What is refused.

        Returns:
            SEShapeCodemodError: The exception to raise.
        """
        self.logger.error("%s", message)
        return SEShapeCodemodError(message)

    def _dotted(self, path: Path) -> str:
        """Give the dotted module name of a file or folder, relative to the source."""
        return ".".join(path.with_suffix("").relative_to(self.source).parts)

    def _snake(self, name: str) -> str:
        """Give the snake case of a class name."""
        return self.SNAKE.sub("_", name).lower()

    def _depth(self, path: Path) -> int:
        """Sort key that puts the deepest folders first."""
        return -len(path.parts)

    def _order(self, key: Tuple[int, str]) -> Tuple[bool, str, int]:
        """Sort key of a ``from`` import: absolute modules first, then by name."""
        return (key[0] > 0, key[1], key[0])

    def _input_files(self) -> List[Path]:
        """Find the files whose classes are grouped.

        Returns:
            List[Path]: Every ``.py`` file but ``__init__.py`` under an ``exceptions`` folder, except the files
            already grouped, sorted.
        """
        files = []
        for path in sorted(self.source.rglob("*.py")):
            folders = path.relative_to(self.source).parts[:-1]
            if (
                self.EXCEPTIONS in folders
                and path.name != "__init__.py"
                and not path.name.endswith(self.GROUPED_SUFFIXES)
            ):
                files.append(path)
        self.logger.debug("Found %d exception files under %s.", len(files), self.source)
        return files

    def _top(self, path: Path) -> Path:
        """Give the outermost ``exceptions`` folder on the path of a file."""
        parts = path.relative_to(self.source).parts
        return self.source.joinpath(*parts[: parts.index(self.EXCEPTIONS) + 1])

    def _parse(self, path: Path) -> Tuple[str, ast.Module]:
        """Read and parse one module.

        Args:
            path (Path): The module.

        Returns:
            Tuple[str, ast.Module]: Its text and its tree.

        Raises:
            SEShapeCodemodError: When the module does not parse.
        """
        text = path.read_text(encoding="utf-8")
        try:
            return text, ast.parse(text)
        except SyntaxError as error:
            raise self._refusal(f"Cannot parse {path}.") from error

    def _class_text(self, text: str, node: ast.ClassDef) -> str:
        """Copy a class verbatim, from its first decorator.

        Args:
            text (str): The text of its module.
            node (ast.ClassDef): The class.

        Returns:
            str: The class, with its decorators.
        """
        segment = ast.get_source_segment(text, node) or ""
        if not node.decorator_list:
            return segment
        first = min(decorator.lineno for decorator in node.decorator_list)
        decorators = text.splitlines()[first - 1 : node.lineno - 1]
        return "\n".join([*decorators, segment])

    def _base_names(self, node: ast.ClassDef) -> List[str]:
        """Give the names of the bases of a class, by their last segment."""
        names = []
        for base in node.bases:
            if isinstance(base, ast.Name):
                names.append(base.id)
            elif isinstance(base, ast.Attribute):
                names.append(base.attr)
        return names

    def _root(self, name: str, bases: Dict[str, List[str]], where: Dict[str, Path]) -> str:
        """Find the topmost ancestor of a class among the classes of its top exceptions folder.

        Args:
            name (str): The class.
            bases (Dict[str, List[str]]): The base names of every input class.
            where (Dict[str, Path]): The file of every input class.

        Returns:
            str: The root, the class itself when it has no such ancestor.
        """
        seen = {name}
        current = name
        while True:
            top = self._top(where[current])
            parents = [
                base for base in bases[current] if base in bases and base not in seen and self._top(where[base]) == top
            ]
            if not parents:
                return current
            current = parents[0]
            seen.add(current)

    def _model_folder(self, top: Path, model: str) -> Path:
        """Find the folder of the module that defines a model.

        Args:
            top (Path): The top exceptions folder.
            model (str): The model class name.

        Returns:
            Path: The folder of the first module defining it, the parent of ``top`` when none does.
        """
        parent = top.parent
        pattern = re.compile(rf"^class {model}\b", re.MULTILINE)
        for path in sorted(parent.rglob("*.py")):
            if self.EXCEPTIONS in path.relative_to(parent).parts[:-1]:
                continue
            if pattern.search(path.read_text(encoding="utf-8")):
                self.logger.debug("The model %s is defined in %s.", model, path)
                return path.parent
        self.logger.debug("The model %s is defined nowhere under %s.", model, parent)
        return parent

    def _target(self, root: str, path: Path) -> Path:
        """Give the file that receives a root and its subclasses.

        Args:
            root (str): The root class.
            path (Path): The file that defines it.

        Returns:
            Path: The grouped file to write.

        Raises:
            SEShapeCodemodError: When the root is neither ``SEInvalid<Model>Exception`` nor ``SE<Domain>Error``.
        """
        top = self._top(path)
        model = self.MODEL_ROOT.match(root)
        if model:
            folder = self._model_folder(top, model.group(1)) / self.EXCEPTIONS
            return folder / f"{self._snake(model.group(1))}_exceptions.py"
        family = self.FAMILY_ROOT.match(root)
        if family:
            return top / f"{self._snake(family.group(1))}_errors.py"
        raise self._refusal(
            f"Cannot group {root} of {path}: its name is neither SEInvalid<Model>Exception nor SE<Domain>Error."
        )

    def _sorted_members(self, members: List[str], root: str, bases: Dict[str, List[str]]) -> List[str]:
        """Order the classes of a grouped file: the root, then each class after its bases, ties by name.

        Args:
            members (List[str]): The classes of the file.
            root (str): The root class.
            bases (Dict[str, List[str]]): The base names of every input class.

        Returns:
            List[str]: The classes in the order they are written.
        """
        ordered = [root]
        rest = sorted(name for name in members if name != root)
        while rest:
            ready = [name for name in rest if all(base in ordered for base in bases[name] if base in members)]
            chosen = ready[0] if ready else rest[0]
            ordered.append(chosen)
            rest.remove(chosen)
        return ordered

    def _from_line(self, level: int, module: str, names: List[str]) -> str:
        """Write one ``from`` import, wrapped when it is too long.

        Args:
            level (int): The number of leading dots.
            module (str): The module, without the dots.
            names (List[str]): The names, sorted.

        Returns:
            str: The statement.
        """
        head = f"from {'.' * level}{module} import "
        line = head + ", ".join(names)
        if len(line) <= self.LINE_MAX:
            return line
        body = "".join(f"    {name},\n" for name in names)
        return f"{head}(\n{body})"

    def _covers(self, module: str, old_module: str) -> bool:
        """Tell whether a module is the one that defined a class, or a package above it."""
        return old_module == module or old_module.startswith(f"{module}.")

    def _imports(
        self,
        members: List[str],
        target: Path,
        trees: Dict[Path, Tuple[str, ast.Module]],
        where: Dict[str, Path],
        targets: Dict[str, Path],
    ) -> List[str]:
        """Write the imports of a grouped file, from the files its classes came from.

        Args:
            members (List[str]): The classes of the file.
            target (Path): The grouped file.
            trees (Dict[Path, Tuple[str, ast.Module]]): The input files read.
            where (Dict[str, Path]): The file of every input class.
            targets (Dict[str, Path]): The grouped file of every input class.

        Returns:
            List[str]: The statements, deduplicated and sorted.
        """
        plains: Set[Tuple[str, str]] = set()
        froms: Dict[Tuple[int, str], Set[Tuple[str, str]]] = {}
        for path in sorted({where[name] for name in members}):
            for node in trees[path][1].body:
                if isinstance(node, ast.Import):
                    plains.update((alias.name, alias.asname or "") for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module != "__future__":
                    for alias in node.names:
                        key = (node.level, node.module or "")
                        if (
                            node.level == 0
                            and alias.name in where
                            and self._covers(key[1], self._dotted(where[alias.name]))
                        ):
                            if targets[alias.name] == target:
                                continue
                            key = (0, self._dotted(targets[alias.name].parent))
                        froms.setdefault(key, set()).add((alias.name, alias.asname or ""))
        lines = [f"import {name}" + (f" as {alias}" if alias else "") for name, alias in sorted(plains)]
        for level, module in sorted(froms, key=self._order):
            names = [name + (f" as {alias}" if alias else "") for name, alias in sorted(froms[(level, module)])]
            lines.append(self._from_line(level, module, names))
        self.logger.debug("Wrote %d imports for %s.", len(lines), target)
        return lines

    def _init_text(self, folder: Path, grouped: Dict[Path, List[str]]) -> str:
        """Write the ``__init__.py`` that re-exports the grouped files of a folder.

        Args:
            folder (Path): The exceptions folder.
            grouped (Dict[Path, List[str]]): The class names of each grouped file of the folder.

        Returns:
            str: The text of its ``__init__.py``.
        """
        package = self._dotted(folder)
        lines = [self._from_line(0, f"{package}.{path.stem}", sorted(grouped[path])) for path in sorted(grouped)]
        names = sorted(name for members in grouped.values() for name in members)
        exported = "".join(f'    "{name}",\n' for name in names)
        self.logger.debug("Wrote the exports of %s.", folder)
        return "\n".join([self.FUTURE, "", *lines, "", f"__all__ = [\n{exported}]", ""])

    def _check_folders(self, receiving: Dict[Path, Set[Path]], inputs: Set[Path]) -> None:
        """Refuse a receiving folder that would hold too many Python files.

        Args:
            receiving (Dict[Path, Set[Path]]): The new grouped files of each receiving folder.
            inputs (Set[Path]): The files that are removed.

        Raises:
            SEShapeCodemodError: When a folder would hold more than ``MAX_FILES`` Python files.
        """
        for folder, new in receiving.items():
            kept = [p for p in folder.glob("*.py") if p.name not in self.UNCOUNTED and p not in inputs]
            if len(kept) + len(new) > self.MAX_FILES:
                raise self._refusal(f"Cannot group into {folder}: it would hold more than {self.MAX_FILES} files.")

    def _build(self) -> Tuple[List[ModuleMove], Dict[Path, str], List[Path], Set[Path]]:
        """Plan the whole grouping, writing nothing.

        Returns:
            Tuple[List[ModuleMove], Dict[Path, str], List[Path], Set[Path]]: The moves, the text of each file to write,
            the files to remove and the receiving folders.

        Raises:
            SEShapeCodemodError: When a file does not parse, a class name is defined twice, a root has no accepted name,
            a target exists, or a folder would hold too many files.
        """
        files = self._input_files()
        trees = {path: self._parse(path) for path in files}
        where: Dict[str, Path] = {}
        bases: Dict[str, List[str]] = {}
        texts: Dict[str, str] = {}
        for path in files:
            text, tree = trees[path]
            for node in tree.body:
                if isinstance(node, ast.ClassDef):
                    if node.name in where:
                        raise self._refusal(f"Cannot group {path}: {node.name} is defined twice.")
                    where[node.name] = path
                    bases[node.name] = self._base_names(node)
                    texts[node.name] = self._class_text(text, node)
        roots = {name: self._root(name, bases, where) for name in where}
        root_targets = {root: self._target(root, where[root]) for root in sorted(set(roots.values()))}
        targets = {name: root_targets[roots[name]] for name in where}
        groups: Dict[Path, List[str]] = {}
        for name in sorted(where):
            groups.setdefault(targets[name], []).append(name)
        receiving: Dict[Path, Set[Path]] = {}
        for target in sorted(groups):
            if target.exists():
                raise self._refusal(f"Cannot group into {target}: it already exists.")
            receiving.setdefault(target.parent, set()).add(target)
        self._check_folders(receiving, set(files))
        writes: Dict[Path, str] = {}
        for target, members in groups.items():
            root = roots[members[0]]
            ordered = self._sorted_members(members, root, bases)
            imports = self._imports(members, target, trees, where, targets)
            parts = [self.FUTURE] + (["\n".join(imports)] if imports else [])
            writes[target] = "\n\n".join(parts) + "\n\n\n" + "\n\n\n".join(texts[name] for name in ordered) + "\n"
        for folder, new in receiving.items():
            grouped = {target: groups[target] for target in new}
            for path in folder.glob("*"):
                if path.is_file() and path.name.endswith(self.GROUPED_SUFFIXES) and path not in grouped:
                    classes = [n.name for n in self._parse(path)[1].body if isinstance(n, ast.ClassDef)]
                    grouped[path] = classes
            writes[folder / "__init__.py"] = self._init_text(folder, grouped)
        moves = [ModuleMove(name, self._dotted(where[name]), self._dotted(targets[name].parent)) for name in where]
        self.logger.debug("Planned %d exception moves.", len(moves))
        return sorted(moves, key=attrgetter("old_module", "name")), writes, files, set(receiving)

    def _leftover(self, folder: Path) -> List[Path]:
        """List what a folder holds besides its ``__init__.py`` and its bytecode."""
        return [path for path in folder.iterdir() if path.name not in {"__init__.py", "__pycache__"}]

    def _clean(self, top: Path, receiving: Set[Path]) -> None:
        """Remove the sub-folders a grouping left empty, and the top folder when it receives nothing.

        Args:
            top (Path): A top exceptions folder.
            receiving (Set[Path]): The folders that receive a grouped file.
        """
        folders = sorted((p for p in top.rglob("*") if p.is_dir() and p.name != "__pycache__"), key=self._depth)
        for folder in folders:
            if folder.exists() and folder not in receiving and not self._leftover(folder):
                shutil.rmtree(folder)
                self.logger.info("Removed the empty folder %s.", folder)
        if top.exists() and top not in receiving and not self._leftover(top):
            shutil.rmtree(top)
            self.logger.info("Removed the empty folder %s.", top)

    ############################
    # Publicly Exposed Methods #
    ############################

    def plan(self) -> List[ModuleMove]:
        """List the moves of the grouping, writing nothing.

        Returns:
            List[ModuleMove]: One move per input class, sorted by module then name.

        Raises:
            SEShapeCodemodError: When the source cannot be grouped.
        """
        return self._build()[0]

    def apply(self) -> List[ModuleMove]:
        """Write the grouped files, remove the per-class files and the folders they leave empty.

        Returns:
            List[ModuleMove]: The moves planned before the write, ``[]`` when there is nothing left to group.

        Raises:
            SEShapeCodemodError: When the source cannot be grouped, before any write.
        """
        moves, writes, files, receiving = self._build()
        for path in sorted(writes):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(writes[path], encoding="utf-8")
        for path in files:
            path.unlink()
        for top in sorted({self._top(path) for path in files}):
            self._clean(top, receiving)
        self.logger.info("Grouped %d exception classes of %s.", len(moves), self.source)
        return moves
