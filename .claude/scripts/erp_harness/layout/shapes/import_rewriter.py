from __future__ import annotations

# Standard library imports
import ast
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple

# First-party imports
from erp_harness.layout.shapes.models.exceptions import SEShapeCodemodError
from erp_harness.layout.shapes.models.module_move import ModuleMove


class ImportRewriter:
    """Point the imports of the moved classes at their new modules, changing nothing else.

    Attributes:
        SEGMENTS (Tuple[str, ...]): The folder names that mark a grouped module.
        LINE_MAX (int): The longest line written.
        moves (List[ModuleMove]): The classes that moved.
        by_name (Dict[str, List[ModuleMove]]): The moves, by class name.
        old_modules (Set[str]): Every module a moved class could be imported from.
        logger (Logger): Logger instance.

    Notes:
        - **Only the line ranges of the import statements are replaced**, so every other character of a file is kept.
        - A statement that already points where it should is left as it is, so a second call changes nothing.
        - A plain ``import <moved module>`` cannot be rewritten, because the names used below it would break.
    """

    SEGMENTS: ClassVar[Tuple[str, ...]] = ("enums", "exceptions")
    LINE_MAX: ClassVar[int] = 120

    def __init__(self, moves: List[ModuleMove], logger: Optional[Logger] = None) -> None:
        """Create the rewriter.

        Args:
            moves (List[ModuleMove]): The classes that moved.
            logger (Optional[Logger]): Logger instance.
        """
        self.moves = moves
        self.logger = logger if logger else getLogger(__name__)
        self.by_name: Dict[str, List[ModuleMove]] = {}
        self.old_modules: Set[str] = set()
        for move in moves:
            self.by_name.setdefault(move.name, []).append(move)
            self.old_modules.update(self._covered(move))

    ############################
    # Internal Helpers Methods #
    ############################

    def _covered(self, move: ModuleMove) -> Set[str]:
        """List the modules a move can be imported from: its module and the packages above it.

        Args:
            move (ModuleMove): The move.

        Returns:
            Set[str]: The dotted modules, from its outermost ``enums`` or ``exceptions`` segment down to its module.
        """
        parts = move.old_module.split(".")
        starts = [index for index, part in enumerate(parts) if part in self.SEGMENTS]
        if not starts:
            return {move.old_module}
        return {".".join(parts[:size]) for size in range(starts[0] + 1, len(parts) + 1)}

    def _target(self, module: str, name: str) -> str:
        """Find the module a name is imported from now.

        Args:
            module (str): The module of the statement.
            name (str): The imported name.

        Returns:
            str: The new module, or ``module`` when no move covers the name.
        """
        for move in self.by_name.get(name, []):
            if module in self._covered(move):
                return move.new_module
        return module

    def _statement(self, module: str, names: List[ast.alias]) -> str:
        """Write one ``from`` import, wrapped when it is too long.

        Args:
            module (str): The module.
            names (List[ast.alias]): The names, with their aliases.

        Returns:
            str: The statement, without its indentation.
        """
        items = [alias.name + (f" as {alias.asname}" if alias.asname else "") for alias in names]
        head = f"from {module} import "
        line = head + ", ".join(items)
        if len(line) <= self.LINE_MAX:
            return line
        return f"{head}(\n" + "".join(f"    {item},\n" for item in items) + ")"

    def _replacement(self, node: ast.ImportFrom) -> Optional[List[str]]:
        """Build the statements that replace one ``from`` import.

        Args:
            node (ast.ImportFrom): The import.

        Returns:
            Optional[List[str]]: The statements, or ``None`` when the import stays as it is.
        """
        module = node.module or ""
        if node.level > 0 or module not in self.old_modules:
            return None
        groups: Dict[str, List[ast.alias]] = {}
        for alias in node.names:
            groups.setdefault(self._target(module, alias.name), []).append(alias)
        if list(groups) == [module]:
            self.logger.debug("The import of %s already points at its modules.", module)
            return None
        return [
            self._statement(target, sorted(groups[target], key=lambda alias: alias.name)) for target in sorted(groups)
        ]

    def _refuse_plain(self, node: ast.Import) -> None:
        """Refuse a plain import of a moved module.

        Args:
            node (ast.Import): The import.

        Raises:
            SEShapeCodemodError: When a name of the import is a moved module or a package above it.
        """
        for alias in node.names:
            if alias.name in self.old_modules:
                message = f"Cannot rewrite line {node.lineno}: import {alias.name} names a moved module."
                self.logger.error("%s", message)
                raise SEShapeCodemodError(message)

    def _splice(self, lines: List[str], node: ast.ImportFrom, statements: List[str]) -> None:
        """Replace the line range of one import in a list of lines.

        Args:
            lines (List[str]): The lines of the text, split on newlines.
            node (ast.ImportFrom): The import.
            statements (List[str]): The statements that replace it.
        """
        last_line = node.end_lineno or node.lineno
        first = lines[node.lineno - 1].encode("utf-8")
        last = lines[last_line - 1].encode("utf-8")
        head = first[: node.col_offset].decode("utf-8")
        tail = last[node.end_col_offset or 0 :].decode("utf-8")
        newline = "\r\n" if tail.endswith("\r") else "\n"
        written = (newline + head).join(line.replace("\n", newline) for line in statements)
        lines[node.lineno - 1 : last_line] = [head + written + tail]
        self.logger.debug("Rewrote the import at line %d.", node.lineno)

    ############################
    # Publicly Exposed Methods #
    ############################

    def rewrite_text(self, text: str) -> str:
        """Rewrite the moved imports of one text.

        Args:
            text (str): The text of a Python file.

        Returns:
            str: The text with the moved imports rewritten, the same text when there is none.

        Raises:
            SEShapeCodemodError: When the text does not parse, or has a plain import of a moved module.
        """
        if not self.moves:
            return text
        try:
            tree = ast.parse(text)
        except SyntaxError as error:
            message = "Cannot parse a file to rewrite its imports."
            self.logger.error("%s", message)
            raise SEShapeCodemodError(message) from error
        found: List[Tuple[ast.ImportFrom, List[str]]] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                self._refuse_plain(node)
            elif isinstance(node, ast.ImportFrom):
                statements = self._replacement(node)
                if statements is not None:
                    found.append((node, statements))
        lines = text.split("\n")
        for node, statements in sorted(found, key=lambda item: item[0].lineno, reverse=True):
            self._splice(lines, node, statements)
        return "\n".join(lines)

    def rewrite(self, paths: List[Path]) -> List[Path]:
        """Rewrite the moved imports of files, in place.

        Args:
            paths (List[Path]): The Python files.

        Returns:
            List[Path]: The files that changed, sorted.

        Raises:
            SEShapeCodemodError: When a file does not parse, or has a plain import of a moved module.
        """
        changed: List[Path] = []
        for path in sorted(paths):
            text = path.read_text(encoding="utf-8")
            result = self.rewrite_text(text)
            if result != text:
                path.write_text(result, encoding="utf-8")
                changed.append(path)
                self.logger.info("Rewrote the imports of %s.", path)
        return changed
