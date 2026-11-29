from __future__ import annotations

import re
from dataclasses import dataclass
from typing import ClassVar, Dict, List, Optional, Set, Tuple


@dataclass(frozen=True)
class FencedBlock:
    """One fenced code block of a Markdown file.

    Attributes:
        info (str): The info string after the opening fence, such as ``mermaid`` or ``json``.
        start (int): The 1-based line of the opening fence.
        text (str): The block's content, ending with a newline, as it would be extracted to a file.
    """

    info: str
    start: int
    text: str


@dataclass(frozen=True)
class Link:
    """One inline link or image of a Markdown file.

    Attributes:
        target (str): What the link points to, as written.
        line (int): The 1-based line it is on.
    """

    target: str
    line: int


class MarkdownDocument:
    """The parts of a Markdown file the docs checks read: fenced blocks, headings, anchors and links.

    Attributes:
        FENCE (re.Pattern[str]): An opening or closing fence of three or more backticks or tildes (CommonMark).
        HEADING (re.Pattern[str]): An ATX heading.
        ANCHOR (re.Pattern[str]): An HTML anchor, ``<a id="...">`` or ``<a name="...">``.
        LINK (re.Pattern[str]): An inline link or image, ``[text](target)``.
        INLINE_CODE (re.Pattern[str]): A code span, whose content holds no link.
        text (str): The file's text.
        lines (List[str]): Its lines.

    Notes:
        A closing fence uses the opening fence's character, at least as many times, and nothing else: a block fenced
        with four backticks may hold blocks fenced with three, as Appendix A does.
    """

    FENCE: ClassVar[re.Pattern[str]] = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
    HEADING: ClassVar[re.Pattern[str]] = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
    ANCHOR: ClassVar[re.Pattern[str]] = re.compile(r"<a\s+(?:id|name)=\"([^\"]+)\"")
    LINK: ClassVar[re.Pattern[str]] = re.compile(r"!?\[(?:\\.|[^\]\\])*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
    INLINE_CODE: ClassVar[re.Pattern[str]] = re.compile(r"(`+)(?:(?!\1).)+?\1")

    def __init__(self, text: str) -> None:
        """Parse one Markdown text.

        Args:
            text (str): The text.
        """
        self.text = text
        self.lines = text.split("\n")

    def _segments(self) -> List[Tuple[Optional[FencedBlock], int, int]]:
        """Split the lines into fenced blocks and prose: each segment with its block, or None, and its line span."""
        segments: List[Tuple[Optional[FencedBlock], int, int]] = []
        index = 0
        prose_start = 0
        while index < len(self.lines):
            opening = self.FENCE.match(self.lines[index])
            if not opening or (opening.group(1)[0] == "`" and "`" in opening.group(2)):
                index += 1
                continue
            fence = opening.group(1)
            close = re.compile(rf"^ {{0,3}}{re.escape(fence[0])}{{{len(fence)},}}\s*$")
            end = index + 1
            while end < len(self.lines) and not close.match(self.lines[end]):
                end += 1
            if prose_start < index:
                segments.append((None, prose_start, index))
            content = "\n".join(self.lines[index + 1 : end]) + "\n"
            segments.append((FencedBlock(opening.group(2).strip(), index + 1, content), index, end + 1))
            index = end + 1
            prose_start = index
        if prose_start < len(self.lines):
            segments.append((None, prose_start, len(self.lines)))
        return segments

    def blocks(self, info: Optional[str] = None) -> List[FencedBlock]:
        """Return the top-level fenced blocks, optionally only those of one info string.

        Args:
            info (Optional[str]): The info string to keep, such as ``mermaid``.

        Returns:
            List[FencedBlock]: The blocks, in order.
        """
        found = [block for block, _, _ in self._segments() if block is not None]
        return [block for block in found if info is None or block.info == info]

    def prose_lines(self) -> List[Tuple[int, str]]:
        """Return every line outside the fenced blocks, with its 1-based number."""
        found: List[Tuple[int, str]] = []
        for block, start, end in self._segments():
            if block is None:
                found.extend((number + 1, self.lines[number]) for number in range(start, end))
        return found

    def block_after(self, line: int) -> Optional[FencedBlock]:
        """Return the first fenced block that opens after a line.

        Args:
            line (int): A 1-based line number.

        Returns:
            Optional[FencedBlock]: The block, or None when no block follows.
        """
        return next((block for block in self.blocks() if block.start > line), None)

    def headings(self) -> List[Tuple[int, int, str]]:
        """Return every heading outside the fenced blocks, as its line, level and text."""
        found: List[Tuple[int, int, str]] = []
        for number, line in self.prose_lines():
            match = self.HEADING.match(line)
            if match:
                found.append((number, len(match.group(1)), match.group(2)))
        return found

    def slug(self, heading: str) -> str:
        """Return the anchor GitHub gives a heading.

        Args:
            heading (str): The heading's text, as written.

        Returns:
            str: Lower case, without punctuation but ``-`` and ``_``, spaces turned to ``-``.
        """
        text = re.sub(r"\\(.)", r"\1", heading).lower()
        text = re.sub(r"[^\w\- ]", "", text)
        return text.replace(" ", "-")

    def anchors(self) -> Set[str]:
        """Return every anchor of the document: its HTML anchors and its heading slugs."""
        found: Set[str] = set()
        counts: Dict[str, int] = {}
        for _, line in self.prose_lines():
            found.update(self.ANCHOR.findall(line))
        for _, _, heading in self.headings():
            slug = self.slug(heading)
            found.add(slug if slug not in counts else f"{slug}-{counts[slug]}")
            counts[slug] = counts.get(slug, 0) + 1
        return found

    def links(self) -> List[Link]:
        """Return every inline link and image outside the fenced blocks and the code spans."""
        found: List[Link] = []
        for number, line in self.prose_lines():
            bare = self.INLINE_CODE.sub("", line)
            found.extend(Link(match.group(1), number) for match in self.LINK.finditer(bare))
        return found
