from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, Dict, List, Set, Tuple
from urllib.parse import unquote

from qa_orchestrator.validate.issues import Check, CheckReport
from qa_orchestrator.validate.markdown import MarkdownDocument


class LinkCheck(Check):
    """Check every relative link of the design documents and of ``CLAUDE.md`` (QA-004).

    Attributes:
        name (str): ``links``.
        GLOBS (Tuple[str, ...]): The Markdown files whose links are checked.
        EXTERNAL (re.Pattern[str]): A link with a scheme (``https:``, ``mailto:``) or protocol-relative, not checked.
        documents (Dict[Path, MarkdownDocument]): The Markdown files read so far, parsed once each.

    Notes:
        - A link resolves to a file under the QA root, and its ``#fragment``, if any, to an anchor of that file: an
          ``<a id>`` anchor or a heading's GitHub slug.
        - **A link that leaves the QA root is an error**: QA runners check out ``qa/`` only (D-16), where it would be
          broken, and the fleet must not point at the monorepo's code.
    """

    name: ClassVar[str] = "links"
    GLOBS: ClassVar[Tuple[str, ...]] = ("docs/**/*.md", "CLAUDE.md")
    EXTERNAL: ClassVar[re.Pattern[str]] = re.compile(r"^([a-zA-Z][a-zA-Z0-9+.-]*:|//)")

    def __init__(self, root: Path) -> None:
        """Create the check.

        Args:
            root (Path): The QA root.
        """
        super().__init__(root)
        self.documents: Dict[Path, MarkdownDocument] = {}

    def _document(self, path: Path) -> MarkdownDocument:
        """Return a Markdown file, parsed once."""
        resolved = path.resolve()
        if resolved not in self.documents:
            self.documents[resolved] = MarkdownDocument(resolved.read_text(encoding="utf-8"))
        return self.documents[resolved]

    def files(self) -> List[Path]:
        """Return the Markdown files whose links are checked, sorted."""
        found: Set[Path] = set()
        for pattern in self.GLOBS:
            found.update(path for path in self.root.glob(pattern) if path.is_file())
        return sorted(found)

    def check_link(self, source: Path, target: str, line: int, report: CheckReport) -> None:
        """Check one link of a file.

        Args:
            source (Path): The file that holds the link.
            target (str): The link's target, as written.
            line (int): Its 1-based line.
            report (CheckReport): Where a broken link is recorded.
        """
        if self.EXTERNAL.match(target):
            return
        report.count("links")
        name = self.relative(source)
        where, _, fragment = target.partition("#")
        destination = (source.parent / unquote(where)).resolve() if where else source.resolve()
        root = self.root.resolve()
        if destination != root and root not in destination.parents:
            report.add(name, f"line {line}", f"The link {target!r} leaves the QA root.")
            return
        if not destination.exists():
            report.add(name, f"line {line}", f"The link {target!r} points to a file that does not exist.")
            return
        is_markdown = destination.is_file() and destination.suffix == ".md"
        if fragment and is_markdown and unquote(fragment) not in self._document(destination).anchors():
            report.add(name, f"line {line}", f"The link {target!r} names an anchor its file does not have.")

    def run(self) -> CheckReport:
        """Check the links of every file of ``GLOBS``.

        Returns:
            CheckReport: The broken links, each with its file and line.
        """
        report = CheckReport(self.name)
        for path in self.files():
            for link in self._document(path).links():
                self.check_link(path, link.target, link.line, report)
        return report
