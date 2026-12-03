from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes


class LinkChecker:
    """The ``links`` tool check: every relative link of a page opens a file, a heading or an anchor (BR-F25-16).

    Attributes:
        LINK (re.Pattern[str]): A Markdown link, with its text and its target.
        HEADING (re.Pattern[str]): A heading line of any level, with its text.
        ID_ANCHOR (re.Pattern[str]): An ``id`` attribute written in a page, such as ``<a id="custom"></a>``.
        TAG (re.Pattern[str]): An HTML tag inside a heading.
        PUNCTUATION (re.Pattern[str]): What GitHub drops from a heading to make its anchor.
        EXTERNAL (Tuple[str, ...]): The starts of a target that leaves the repository.
        root (Path): The repository under check.
        logger (Logger): Logger instance.

    Notes:
        - The anchors are those GitHub renders: lower-case headings without punctuation, spaces as hyphens, and
          ``-1``, ``-2`` after a repeated heading.
        - A fragment is only checked in a Markdown file.
    """

    LINK: ClassVar[re.Pattern[str]] = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
    HEADING: ClassVar[re.Pattern[str]] = re.compile(r"^#{1,6} (.+?)\s*#*\s*$", re.MULTILINE)
    ID_ANCHOR: ClassVar[re.Pattern[str]] = re.compile(r'id="([^"]+)"')
    TAG: ClassVar[re.Pattern[str]] = re.compile(r"<[^>]+>")
    PUNCTUATION: ClassVar[re.Pattern[str]] = re.compile(r"[^\w\- ]")
    EXTERNAL: ClassVar[Tuple[str, ...]] = ("http://", "https://", "mailto:")

    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None:
        """Create the check.

        Args:
            root (Path): The repository under check.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _slug(self, heading: str) -> str:
        """Return the anchor GitHub gives a heading.

        Args:
            heading (str): The text of the heading.

        Returns:
            str: Its anchor.
        """
        text = self.TAG.sub("", heading).strip().lower()
        self.logger.debug("Slugged the heading %r.", text)
        return self.PUNCTUATION.sub("", text).replace(" ", "-")

    def _anchors_of(self, page: Path) -> List[str]:
        """Return the anchors of a Markdown page: its ``id`` anchors, then its heading anchors.

        Args:
            page (Path): The page.

        Returns:
            List[str]: Every anchor of the page.
        """
        text = page.read_text(encoding="utf-8")
        anchors = self.ID_ANCHOR.findall(text)
        seen: Dict[str, int] = {}
        for heading in self.HEADING.findall(text):
            base = self._slug(heading)
            anchors.append(f"{base}-{seen[base]}" if base in seen else base)
            seen[base] = seen.get(base, 0) + 1
        self.logger.debug("Found %d anchors in %s.", len(anchors), page.name)
        return anchors

    ############################
    # Publicly Exposed Methods #
    ############################

    def check(self, page: str, lines: List[str]) -> List[JsonTypes.Object]:
        """List the relative links of a page that open no file, heading or anchor.

        Args:
            page (str): The page, relative to the root.
            lines (List[str]): Its lines.

        Returns:
            List[JsonTypes.Object]: One finding per broken link, with its line and its target.
        """
        findings: List[JsonTypes.Object] = []
        here = (self.root / page).parent
        for number, text in enumerate(lines, start=1):
            for _, target in self.LINK.findall(text):
                if target.startswith(self.EXTERNAL):
                    continue
                path, _, anchor = target.partition("#")
                if path.startswith("/"):
                    found = self.root / path.lstrip("/")
                else:
                    found = (here / path) if path else (self.root / page)
                if not found.exists():
                    message = f"The link {target} opens no file."
                    findings.append({"page": page, "line": number, "message": message})
                elif anchor and found.suffix == ".md" and anchor not in self._anchors_of(found):
                    message = f"The link {target} opens no heading or anchor."
                    findings.append({"page": page, "line": number, "message": message})
        self.logger.debug("Found %d broken links in %s.", len(findings), page)
        return findings
