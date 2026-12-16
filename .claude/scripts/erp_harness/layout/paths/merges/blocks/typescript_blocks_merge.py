from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.layout.models.member_list import MemberList
from erp_harness.layout.models.source_block import SourceBlock
from erp_harness.layout.paths.merges.blocks.blocks_merge import BlocksMerge


class TypescriptBlocksMerge(BlocksMerge):
    """The merge of two versions of a list of a front end, such as its routes, one entry at a time.

    Attributes:
        LINE_LENGTH (int): The longest line the front ends hold.
        IMPORT (re.Pattern[str]): An import of names, on one line.
        UNION (re.Pattern[str]): A type or a field that is one of some texts, on one line.
        MODULE (re.Pattern[str]): The module an import reads.
        NAME (re.Pattern[str]): What names an object of a list: its path or its identifier.
        DECLARATION (re.Pattern[str]): What a statement declares.
        FIELD (re.Pattern[str]): The name of a field.

    Notes:
        - A route is named by its path and a navigation item by its identifier, so each is kept whole. The route that
          catches every other path stays last: a new route goes after the one it follows.
        - Two tickets that add a name to one import or to one union change the same line: the names of both are kept.
    """

    LINE_LENGTH: ClassVar[int] = 120
    IMPORT: ClassVar[re.Pattern[str]] = re.compile(r"(import (?:type )?\{) (\w[\w, ]*\w|\w),? (\} from '[^']+')")
    UNION: ClassVar[re.Pattern[str]] = re.compile(
        r"((?:(?:export )?type \w+ =)|(?:\w+\??:)) (?:\| )?('[^']*'(?: \| '[^']*')*)()"
    )
    MODULE: ClassVar[re.Pattern[str]] = re.compile(r"(import(?: type)?)\b.*? from ('[^']+')")
    NAME: ClassVar[re.Pattern[str]] = re.compile(r"\b(?:id|path): ('[^']*')")
    DECLARATION: ClassVar[re.Pattern[str]] = re.compile(
        r"(?:export )?(?:declare )?((?:const|type|interface|module|function) ['\w-]+)"
    )
    FIELD: ClassVar[re.Pattern[str]] = re.compile(r"(?:readonly )?(\w+)\??:")

    ############################
    # Internal Helpers Methods #
    ############################

    def _flat(self, block: SourceBlock) -> str:
        """Return an entry on one line, without its comments.

        Args:
            block (SourceBlock): The entry.

        Returns:
            str: Its lines, one space between them.
        """
        lines = [block.head, *(self._flat(child) for child in block.children), block.tail]
        self.logger.debug("Wrote an entry of %d parts on one line.", len(lines))
        return " ".join(line.strip() for line in lines if line.strip())

    def _key(self, block: SourceBlock) -> str:
        """Return the name of an entry among those of its level.

        Args:
            block (SourceBlock): The entry.

        Returns:
            str: The path or identifier of an object, the module of an import, the name of a declaration or of a field,
            or the whole line of anything else.
        """
        flat = self._flat(block)
        imported = self.MODULE.match(flat)
        if imported:
            return f"{imported[1]} {imported[2]}"
        found = (
            self.NAME.search(flat) if flat.startswith("{") else self.DECLARATION.match(flat) or self.FIELD.match(flat)
        )
        self.logger.debug("An entry is named by what it declares: %s.", found is not None)
        return found[1] if found else flat

    def _listed(self, block: SourceBlock) -> Optional[MemberList]:
        """Read an entry that only lists names.

        Args:
            block (SourceBlock): The entry.

        Returns:
            Optional[MemberList]: Its names, or ``None`` for another entry, or one with comments between its names.
        """
        if any(child.above or child.children for child in block.children):
            return None
        flat = self._flat(block)
        for pattern, separator in ((self.IMPORT, ", "), (self.UNION, " | ")):
            found = pattern.fullmatch(flat)
            if found:
                self.logger.debug("Read a list of names.")
                return MemberList(found[1], tuple(found[2].split(separator)), found[3], bool(block.children))
        return None

    def _written(self, names: MemberList, above: str, indent: int) -> SourceBlock:
        """Return the entry that lists some names.

        Args:
            names (MemberList): The names.
            above (str): The lines above the entry.
            indent (int): The spaces before it.

        Returns:
            SourceBlock: The entry, on one line when it fits and no version wrote one name per line.
        """
        space, separator = " " * indent, ", " if names.end else " | "
        line = f"{space}{names.start} {separator.join(names.members)}{' ' * bool(names.end)}{names.end}\n"
        if not names.wrapped and len(line) <= self.LINE_LENGTH + 1:
            return SourceBlock(above, line, (), "")
        self.logger.debug("Wrote %d names on their own lines.", len(names.members))
        written = [f"{space}  {name},\n" if names.end else f"{space}  | {name}\n" for name in names.members]
        children = tuple(SourceBlock("", text, (), "") for text in written)
        return SourceBlock(above, f"{space}{names.start}\n", children, f"{space}{names.end}\n" if names.end else "")

    def _entry(self, before: SourceBlock, mine: SourceBlock, other: SourceBlock) -> Optional[SourceBlock]:
        """Merge an entry both versions changed: the names of both when it only lists names.

        Args:
            before (SourceBlock): The entry both started from.
            mine (SourceBlock): The ticket's entry.
            other (SourceBlock): The entry of ``develop``.

        Returns:
            Optional[SourceBlock]: The merged entry, or ``None`` when a person must merge it.
        """
        sides: List[MemberList] = [names for names in map(self._listed, (before, mine, other)) if names is not None]
        if len(sides) != 3 or len({(names.start, names.end) for names in sides}) != 1:
            return super()._entry(before, mine, other)
        above = self._line(before.above, mine.above, other.above)
        merged = self.keys.merged(*({name: name for name in names.members} for names in sides))
        if above is None or not merged:
            return None
        members = sorted(merged) if all(list(names.members) == sorted(names.members) for names in sides) else merged
        self.logger.debug("Merged %d names.", len(merged))
        wrapped = any(names.wrapped for names in sides)
        names = MemberList(sides[0].start, tuple(members), sides[0].end, wrapped)
        return self._written(names, above, self._indent(other.head))
