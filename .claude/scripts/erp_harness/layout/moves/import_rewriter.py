from __future__ import annotations

# Standard library imports
import ast
import re
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Set, Tuple


class ImportRewriter:
    """Point the imports and the dotted string literals of moved modules at their new modules.

    Attributes:
        LINE_MAX (int): The longest line written when a statement is split.
        modules (Dict[str, str]): The old dotted module or package, mapped to its new one.
        names (Dict[Tuple[str, str], str]): ``(old package, imported name)`` mapped to the new module of a name that
            the old package re-exports from a module that moves elsewhere.
        logger (Logger): Logger instance.

    Notes:
        - **Only the spans of the rewritten names and statements are replaced**, so every other character of a
          file, its comments and its formatting included, stays as written.
        - Modules match on whole dotted parts, the longest first: ``a.bc`` is not ``a.b``.
        - Relative imports are left as written, and a text with nothing to rewrite is returned equal.
        - A text that does not parse is returned as it is, with a warning.
    """

    LINE_MAX: ClassVar[int] = 120
    FROM_KEYWORD: ClassVar[re.Pattern[bytes]] = re.compile(rb"from\s+")

    def __init__(
        self, modules: Dict[str, str], names: Dict[Tuple[str, str], str], logger: Optional[Logger] = None
    ) -> None:
        """Create the rewriter.

        Args:
            modules (Dict[str, str]): The old dotted module or package, mapped to its new one.
            names (Dict[Tuple[str, str], str]): The new module of a name that an old package re-exports.
            logger (Optional[Logger]): Logger instance.
        """
        self.modules = modules
        self.names = names
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _match(self, dotted: str) -> Optional[Tuple[str, str]]:
        """Find the old module that a dotted name is or starts with, the longest first.

        Args:
            dotted (str): A dotted name.

        Returns:
            Optional[Tuple[str, str]]: The old module and its new one, or ``None`` when no module matches.
        """
        parts = dotted.split(".")
        for size in range(len(parts), 0, -1):
            prefix = ".".join(parts[:size])
            if prefix in self.modules:
                return prefix, self.modules[prefix]
        return None

    def _offsets(self, data: bytes) -> List[int]:
        """Find the byte offset where each line starts.

        Args:
            data (bytes): The text.

        Returns:
            List[int]: One offset per line, the first being 0.
        """
        offsets = [0]
        for line in data.split(b"\n")[:-1]:
            offsets.append(offsets[-1] + len(line) + 1)
        return offsets

    def _statement(self, module: str, aliases: List[ast.alias], indent: str, wrap: bool) -> str:
        """Write one ``from`` import, wrapped in parentheses when it is too long.

        Args:
            module (str): The module.
            aliases (List[ast.alias]): The names, with their aliases.
            indent (str): The indentation of the statement.
            wrap (bool): Whether the statement may span several lines.

        Returns:
            str: The statement, without its first indentation.
        """
        items = [alias.name + (f" as {alias.asname}" if alias.asname else "") for alias in aliases]
        head = f"from {module} import "
        line = head + ", ".join(items)
        if not wrap or len(indent) + len(line) <= self.LINE_MAX:
            return line
        body = "".join(f"{indent}    {item},\n" for item in items)
        return f"{head}(\n{body}{indent})"

    def _import_edits(self, node: ast.Import, data: bytes, offsets: List[int]) -> List[Tuple[int, int, str]]:
        """Build the edits of one plain import.

        Args:
            node (ast.Import): The import.
            data (bytes): The text.
            offsets (List[int]): The start offset of each line.

        Returns:
            List[Tuple[int, int, str]]: The ``(start, end, replacement)`` byte spans.
        """
        edits: List[Tuple[int, int, str]] = []
        for alias in node.names:
            found = self._match(alias.name)
            if found is None:
                continue
            new = found[1] + alias.name[len(found[0]) :]
            start = offsets[alias.lineno - 1] + alias.col_offset
            end = start + len(alias.name.encode("utf-8"))
            if new == alias.name or data[start:end] != alias.name.encode("utf-8"):
                continue
            edits.append((start, end, new))
        return edits

    def _from_edits(self, node: ast.ImportFrom, data: bytes, offsets: List[int]) -> List[Tuple[int, int, str]]:
        """Build the edits of one absolute ``from`` import.

        Args:
            node (ast.ImportFrom): The import.
            data (bytes): The text.
            offsets (List[int]): The start offset of each line.

        Returns:
            List[Tuple[int, int, str]]: The ``(start, end, replacement)`` byte spans.
        """
        module = node.module or ""
        found = self._match(module)
        default = found[1] + module[len(found[0]) :] if found else module
        groups: Dict[str, List[ast.alias]] = {}
        for alias in node.names:
            groups.setdefault(self.names.get((module, alias.name), default), []).append(alias)
        if list(groups) == [module]:
            return []
        start = offsets[node.lineno - 1] + node.col_offset
        end = offsets[(node.end_lineno or node.lineno) - 1] + (node.end_col_offset or 0)
        if len(groups) == 1:
            keyword = self.FROM_KEYWORD.match(data, start, end)
            first = keyword.end() if keyword else start
            last = first + len(module.encode("utf-8"))
            if keyword is None or data[first:last] != module.encode("utf-8"):
                self.logger.warning("Cannot locate the module of the import at line %d.", node.lineno)
                return []
            return [(first, last, next(iter(groups)))]
        prefix = data[offsets[node.lineno - 1] : start].decode("utf-8")
        blank = not prefix.strip()
        indent = prefix if blank else ""
        statements = [self._statement(target, aliases, indent, blank) for target, aliases in groups.items()]
        newline = "\r\n" if b"\r\n" in data else "\n"
        separator = (newline + indent) if blank else "; "
        return [(start, end, separator.join(item.replace("\n", newline) for item in statements))]

    def _string_edit(self, node: ast.Constant, data: bytes, offsets: List[int]) -> Optional[Tuple[int, int, str]]:
        """Build the edit of one string literal that names an old module.

        Args:
            node (ast.Constant): The string constant.
            data (bytes): The text.
            offsets (List[int]): The start offset of each line.

        Returns:
            Optional[Tuple[int, int, str]]: The ``(start, end, replacement)`` byte span, or ``None``.
        """
        value = str(node.value)
        found = self._match(value)
        if found is None or found[0] == found[1]:
            return None
        start = offsets[node.lineno - 1] + node.col_offset
        end = offsets[(node.end_lineno or node.lineno) - 1] + (node.end_col_offset or 0)
        literal = data[start:end].decode("utf-8")
        position = literal.find(found[0])
        if literal[:1] not in ("'", '"') or position < 0 or ast.literal_eval(literal) != value:
            return None
        return start, end, literal[:position] + found[1] + literal[position + len(found[0]) :]

    def _edits(self, tree: ast.Module, data: bytes) -> List[Tuple[int, int, str]]:
        """Collect every edit of a parsed text.

        Args:
            tree (ast.Module): The parsed text.
            data (bytes): The text.

        Returns:
            List[Tuple[int, int, str]]: The ``(start, end, replacement)`` byte spans.
        """
        offsets = self._offsets(data)
        formatted: Set[int] = set()
        edits: List[Tuple[int, int, str]] = []
        for node in ast.walk(tree):
            if isinstance(node, ast.JoinedStr):
                formatted.update(id(child) for child in ast.walk(node))
            elif isinstance(node, ast.Import):
                edits.extend(self._import_edits(node, data, offsets))
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                edits.extend(self._from_edits(node, data, offsets))
            elif isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in formatted:
                edit = self._string_edit(node, data, offsets)
                if edit is not None:
                    edits.append(edit)
        return edits

    ############################
    # Publicly Exposed Methods #
    ############################

    def rewrite(self, text: str) -> str:
        """Rewrite the imports and dotted string literals of moved modules in one text.

        Args:
            text (str): The text of a Python file.

        Returns:
            str: The rewritten text, equal to ``text`` when nothing matched.
        """
        if not self.modules and not self.names:
            return text
        try:
            tree = ast.parse(text)
        except SyntaxError:
            self.logger.warning("A text does not parse, so its imports are left as they are.")
            return text
        data = text.encode("utf-8")
        edits = self._edits(tree, data)
        for start, end, replacement in sorted(edits, reverse=True):
            data = data[:start] + replacement.encode("utf-8") + data[end:]
        if edits:
            self.logger.debug("Rewrote %d spans.", len(edits))
        return data.decode("utf-8")

    def map_module(self, dotted: str) -> Optional[str]:
        """Give the new name of a dotted module that an old module covers.

        Args:
            dotted (str): A dotted module.

        Returns:
            Optional[str]: The new dotted name, or ``None`` when no old module covers it.
        """
        found = self._match(dotted)
        if found is None:
            return None
        return found[1] + dotted[len(found[0]) :]
