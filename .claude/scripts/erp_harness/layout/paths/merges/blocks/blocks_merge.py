from __future__ import annotations

# Standard library imports
import re
from abc import abstractmethod
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Sequence, Tuple

# First-party imports
from erp_harness.layout.models.source_block import SourceBlock
from erp_harness.layout.paths.merges.key_merge import KeyMerge
from erp_harness.layout.paths.merges.version_merge import VersionMerge


class BlocksMerge(VersionMerge):
    """The merge of two versions of a file laid out by its indentation, one entry at a time.

    Attributes:
        BESIDE (re.Pattern[str]): An empty line or a comment, which goes with the entry under it.
        CLOSER (re.Pattern[str]): A line that closes the entry above it.
        keys (KeyMerge): Merges the entries of one level.
        logger (Logger): Logger instance.

    Notes:
        - An entry one version added, changed or removed is taken from it, whole: no line of two entries is ever mixed,
          which a merge by lines does, since every entry holds the same ``image:`` or ``meta:``.
        - An entry both versions changed is merged in turn, entry by entry under it. The same line changed in two
          ways, and an entry both added in different ways, are left to a person.
        - A level that names one entry twice is left to a person when both versions changed it.
    """

    BESIDE: ClassVar[re.Pattern[str]] = re.compile(r"\s*(?:$|#|//|/\*|\*)")
    CLOSER: ClassVar[re.Pattern[str]] = re.compile(r"\s*[}\])]")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the merge.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.keys = KeyMerge()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    @abstractmethod
    def _key(self, block: SourceBlock) -> str:
        """Return the name of an entry among those of its level.

        Args:
            block (SourceBlock): The entry.

        Returns:
            str: Its name.
        """

    def _indent(self, line: str) -> int:
        """Return the spaces before a line.

        Args:
            line (str): The line.

        Returns:
            int: Their number.
        """
        return len(line) - len(line.lstrip(" "))

    def _read(self, lines: Sequence[str]) -> Tuple[SourceBlock, ...]:
        """Read the entries of one level.

        Args:
            lines (Sequence[str]): The lines of the level and of those under it.

        Returns:
            Tuple[SourceBlock, ...]: The entries, which hold every line.
        """
        blocks: List[SourceBlock] = []
        start = first = 0
        while first < len(lines):
            if self.BESIDE.match(lines[first]):
                first += 1
                continue
            indent, end = self._indent(lines[first]), first + 1
            for place in range(first + 1, len(lines)):
                if self.BESIDE.match(lines[place]):
                    continue
                if self._indent(lines[place]) <= indent:
                    break
                end = place + 1
            closed = end < len(lines) and self._indent(lines[end]) == indent and self.CLOSER.match(lines[end])
            children = self._read(lines[first + 1 : end])
            tail = lines[end] if closed else ""
            blocks.append(SourceBlock("".join(lines[start:first]), lines[first], children, tail))
            start = first = end + bool(closed)
        if start < len(lines):
            blocks.append(SourceBlock("".join(lines[start:]), "", (), ""))
        self.logger.debug("Read %d entries in %d lines.", len(blocks), len(lines))
        return tuple(blocks)

    def _text(self, blocks: Sequence[SourceBlock]) -> str:
        """Return entries as the file holds them.

        Args:
            blocks (Sequence[SourceBlock]): The entries.

        Returns:
            str: Their lines.
        """
        return "".join(f"{block.above}{block.head}{self._text(block.children)}{block.tail}" for block in blocks)

    def _line(self, before: str, mine: str, other: str) -> Optional[str]:
        """Merge two versions of one text.

        Args:
            before (str): The text both started from.
            mine (str): The ticket's text.
            other (str): The text of ``develop``.

        Returns:
            Optional[str]: The version that changed, or ``None`` when both did, in different ways.
        """
        if mine != other and before not in (mine, other):
            self.logger.debug("Both versions changed one line.")
            return None
        return other if mine == before else mine

    def _level(
        self, base: Sequence[SourceBlock], ours: Sequence[SourceBlock], theirs: Sequence[SourceBlock]
    ) -> Optional[Tuple[SourceBlock, ...]]:
        """Merge the entries of one level.

        Args:
            base (Sequence[SourceBlock]): The entries both started from.
            ours (Sequence[SourceBlock]): The ticket's entries.
            theirs (Sequence[SourceBlock]): The entries of ``develop``.

        Returns:
            Optional[Tuple[SourceBlock, ...]]: The merged entries, or ``None`` when a person must merge them.
        """
        named: List[Dict[str, SourceBlock]] = []
        for side in (base, ours, theirs):
            names = {self._key(block): block for block in side}
            if len(names) != len(side):
                self.logger.info("A level of the file names one entry twice: a person merges it.")
                return None
            named.append(names)
        merged = self.keys.merged(*named, both=self._entry)
        return None if merged is None else tuple(merged.values())

    def _entry(self, before: SourceBlock, mine: SourceBlock, other: SourceBlock) -> Optional[SourceBlock]:
        """Merge an entry both versions changed.

        Args:
            before (SourceBlock): The entry both started from.
            mine (SourceBlock): The ticket's entry.
            other (SourceBlock): The entry of ``develop``.

        Returns:
            Optional[SourceBlock]: The merged entry, or ``None`` when a person must merge it.
        """
        above = self._line(before.above, mine.above, other.above)
        head = self._line(before.head, mine.head, other.head)
        tail = self._line(before.tail, mine.tail, other.tail)
        if above is None or head is None or tail is None:
            return None
        children = self._level(before.children, mine.children, other.children)
        self.logger.debug("Merged an entry both versions changed: %s.", children is not None)
        return None if children is None else SourceBlock(above, head, children, tail)

    ############################
    # Publicly Exposed Methods #
    ############################

    def merged(self, base: bytes, ours: bytes, theirs: bytes) -> Optional[bytes]:
        """Merge the ticket's version of the file with the version of ``develop``.

        Args:
            base (bytes): The version both started from.
            ours (bytes): The ticket's version.
            theirs (bytes): The version of ``develop``.

        Returns:
            Optional[bytes]: The merged file, or ``None`` when both changed one line, or a version cannot be read.
        """
        versions: List[Tuple[SourceBlock, ...]] = []
        for content in (base, ours, theirs):
            try:
                text = content.decode("utf-8")
            except UnicodeDecodeError as error:
                self.logger.warning("A version of the file is no text (%s).", type(error).__name__)
                return None
            blocks = self._read(text.splitlines(keepends=True))
            if not text.endswith("\n") or self._text(blocks) != text:
                self.logger.warning("A version of the file would not be written back as it is: a person merges it.")
                return None
            versions.append(blocks)
        merged = self._level(*versions)
        return None if merged is None else self._text(merged).encode("utf-8")
