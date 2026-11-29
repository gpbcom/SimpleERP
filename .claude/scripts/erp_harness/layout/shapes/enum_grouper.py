from __future__ import annotations

# Standard library imports
import ast
import shutil
import sys
from logging import Logger, getLogger
from operator import attrgetter
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Optional, Set, Tuple

# First-party imports
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove


class EnumGrouper:
    """Group each ``enums/`` package of a source folder into one ``enums.py`` module beside it.

    Attributes:
        ENUMS (str): The name of the folders that are grouped.
        FUTURE (str): The first line of every written module.
        MAX_FILES (int): The most Python files a folder may hold.
        UNCOUNTED (FrozenSet[str]): The files that do not count towards ``MAX_FILES``.
        LINE_MAX (int): The longest line written.
        GROUP_COMMENTS (Tuple[str, ...]): The comments of the standard library, third-party and first-party imports.
        source (Path): The ``src/`` folder of the package.
        logger (Logger): Logger instance.

    Notes:
        - **The whole change is planned before the first write**, so that a refusal leaves the tree unchanged.
        - Once applied, no ``enums`` folder is left, so a second call plans nothing and writes nothing.
        - The callers' imports are not rewritten here: ``ImportRewriter`` does it from the moves returned.
    """

    ENUMS: ClassVar[str] = "enums"
    FUTURE: ClassVar[str] = "from __future__ import annotations"
    MAX_FILES: ClassVar[int] = 5
    UNCOUNTED: ClassVar[FrozenSet[str]] = frozenset({"__init__.py", "conftest.py"})
    LINE_MAX: ClassVar[int] = 120
    GROUP_COMMENTS: ClassVar[Tuple[str, ...]] = (
        "# Standard library imports",
        "# Third-party imports",
        "# First-party imports",
    )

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

    def _folders(self) -> List[Path]:
        """Find the outermost ``enums`` folders of the source, sorted.

        Returns:
            List[Path]: The folders.
        """
        found = sorted(path for path in self.source.rglob(self.ENUMS) if path.is_dir())
        outer: List[Path] = []
        for path in found:
            if not any(parent in outer for parent in path.parents):
                outer.append(path)
        self.logger.debug("Found %d enums folders under %s.", len(outer), self.source)
        return outer

    def _check(self, folder: Path) -> None:
        """Refuse a folder whose grouping would collide or overfill its parent.

        Args:
            folder (Path): An ``enums`` folder.

        Raises:
            SEShapeCodemodError: When ``enums.py`` exists, or the parent would hold too many Python files.
        """
        target = folder.parent / f"{self.ENUMS}.py"
        if target.exists():
            raise self._refusal(f"Cannot group {folder}: {target} already exists.")
        count = len([path for path in folder.parent.glob("*.py") if path.name not in self.UNCOUNTED])
        if count + 1 > self.MAX_FILES:
            raise self._refusal(f"Cannot group {folder}: {folder.parent} would hold more than {self.MAX_FILES} files.")
        self.logger.debug("The folder %s can be grouped.", folder)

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

    def _group(self, module: str, level: int, package: str) -> int:
        """Tell the import group of a module.

        Args:
            module (str): The dotted module.
            level (int): The number of leading dots.
            package (str): The package of the source.

        Returns:
            int: 0 for the standard library, 1 for third-party, 2 for first-party.
        """
        top = module.split(".")[0]
        if level > 0 or top == package or top.startswith("erp_"):
            return 2
        return 0 if top in sys.stdlib_module_names else 1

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

    def _order(self, key: Tuple[int, str]) -> Tuple[bool, str, int]:
        """Sort key of a ``from`` import: absolute modules first, then by name."""
        return (key[0] > 0, key[1], key[0])

    def _gather(
        self, folder: Path, trees: Dict[Path, Tuple[str, ast.Module]]
    ) -> Tuple[Set[Tuple[str, str]], Dict[Tuple[int, str], Set[Tuple[str, str]]]]:
        """Union the imports of the modules of a folder, without those of its siblings.

        Args:
            folder (Path): The ``enums`` folder.
            trees (Dict[Path, Tuple[str, ast.Module]]): The modules read.

        Returns:
            Tuple[Set[Tuple[str, str]], Dict[Tuple[int, str], Set[Tuple[str, str]]]]: The ``import`` statements as
            ``(name, alias)``, and the ``from`` statements by ``(level, module)`` with their ``(name, alias)``.
        """
        package = self._dotted(folder)
        stems = {path.stem for path in trees}
        plains: Set[Tuple[str, str]] = set()
        froms: Dict[Tuple[int, str], Set[Tuple[str, str]]] = {}
        for _text, tree in trees.values():
            for node in tree.body:
                if isinstance(node, ast.Import):
                    plains.update((a.name, a.asname or "") for a in node.names if not a.name.startswith(f"{package}."))
                elif isinstance(node, ast.ImportFrom) and node.module != "__future__":
                    module = node.module or ""
                    sibling_package = node.level == 0 and (module == package or module.startswith(f"{package}."))
                    sibling_relative = node.level == 1 and module.split(".")[0] in stems
                    if not (sibling_package or sibling_relative):
                        froms.setdefault((node.level, module), set()).update(
                            (a.name, a.asname or "") for a in node.names
                        )
        self.logger.debug("Gathered %d imports for %s.", len(plains) + len(froms), folder)
        return plains, froms

    def _imports(self, folder: Path, trees: Dict[Path, Tuple[str, ast.Module]]) -> str:
        """Write the union of the imports of the modules of a folder, under their group comments.

        Args:
            folder (Path): The ``enums`` folder.
            trees (Dict[Path, Tuple[str, ast.Module]]): The modules read.

        Returns:
            str: The import block, without the future import.
        """
        root = self._dotted(folder).split(".")[0]
        plains, froms = self._gather(folder, trees)
        blocks: List[str] = []
        for index, comment in enumerate(self.GROUP_COMMENTS):
            lines = [
                f"import {name}" + (f" as {alias}" if alias else "")
                for name, alias in sorted(plains)
                if self._group(name, 0, root) == index
            ]
            for level, module in sorted(froms, key=self._order):
                if self._group(module, level, root) == index:
                    names = [name + (f" as {alias}" if alias else "") for name, alias in sorted(froms[(level, module)])]
                    lines.append(self._from_line(level, module, names))
            if lines:
                blocks.append("\n".join([comment, *lines]))
        self.logger.debug("Wrote %d import groups for %s.", len(blocks), folder)
        return "\n\n".join(blocks)

    def _collect(self, folder: Path) -> Tuple[List[ModuleMove], str]:
        """Plan the grouping of one folder.

        Args:
            folder (Path): An ``enums`` folder.

        Returns:
            Tuple[List[ModuleMove], str]: Its moves and the text of its ``enums.py``.

        Raises:
            SEShapeCodemodError: When a module does not parse, or two modules define one class name.
        """
        self._check(folder)
        trees = {path: self._parse(path) for path in sorted(folder.rglob("*.py")) if path.name != "__init__.py"}
        new_module = f"{self._dotted(folder.parent)}.{self.ENUMS}" if folder.parent != self.source else self.ENUMS
        moves: List[ModuleMove] = []
        classes: Dict[str, str] = {}
        for path, (text, tree) in trees.items():
            for node in tree.body:
                if isinstance(node, ast.ClassDef):
                    if node.name in classes:
                        raise self._refusal(f"Cannot group {folder}: {node.name} is defined twice.")
                    classes[node.name] = self._class_text(text, node)
                    moves.append(ModuleMove(node.name, self._dotted(path), new_module))
        imports = self._imports(folder, trees)
        parts = [self.FUTURE, imports] if imports else [self.FUTURE]
        body = "\n\n\n".join(classes[name] for name in sorted(classes))
        text = "\n\n".join(parts) + ("\n\n\n" + body if body else "") + "\n"
        self.logger.debug("Planned %d moves for %s.", len(moves), folder)
        return sorted(moves, key=attrgetter("old_module", "name")), text

    ############################
    # Publicly Exposed Methods #
    ############################

    def plan(self) -> List[ModuleMove]:
        """List the moves of the grouping, writing nothing.

        Returns:
            List[ModuleMove]: One move per top-level class of every ``enums`` module, sorted.

        Raises:
            SEShapeCodemodError: When a folder cannot be grouped.
        """
        moves: List[ModuleMove] = []
        for folder in self._folders():
            moves.extend(self._collect(folder)[0])
        self.logger.debug("Planned %d enum moves.", len(moves))
        return sorted(moves, key=attrgetter("old_module", "name"))

    def apply(self) -> List[ModuleMove]:
        """Write each ``enums.py`` and remove each ``enums/`` folder.

        Returns:
            List[ModuleMove]: The moves planned before the write, ``[]`` when there is nothing left to group.

        Raises:
            SEShapeCodemodError: When a folder cannot be grouped, before any write.
        """
        planned = [(folder, *self._collect(folder)) for folder in self._folders()]
        moves: List[ModuleMove] = []
        for folder, folder_moves, text in planned:
            (folder.parent / f"{self.ENUMS}.py").write_text(text, encoding="utf-8")
            shutil.rmtree(folder)
            moves.extend(folder_moves)
            self.logger.info("Grouped %d enums of %s.", len(folder_moves), folder)
        return sorted(moves, key=attrgetter("old_module", "name"))
