from __future__ import annotations

import json
import re
from pathlib import Path
from typing import ClassVar, Dict, Optional, Set, Tuple

from qa_orchestrator.validate.issues import Check, CheckReport
from qa_orchestrator.validate.markdown import MarkdownDocument


class AppendixCheck(Check):
    """Check that ``CLAUDE.md`` and ``contracts/`` are still the verbatim copies of Appendices A, C and D (QA-004).

    Attributes:
        name (str): ``appendices``.
        DESIGN (str): The design document, relative to the QA root.
        CLAUDE (str): The agents' instructions, a copy of Appendix A.
        APPENDIX_A (re.Pattern[str]): The heading of Appendix A.
        COPY (re.Pattern[str]): The heading of a schema of Appendix C or an example of Appendix D, which names its file.
        COPIED_GLOBS (Tuple[str, ...]): The files of ``contracts/`` that must each come from an appendix.

    Notes:
        A copy is the text of its fenced block, byte for byte, with the block's final newline. A file that differs is
        reported at its first differing line, so that the doc and the file are fixed together (CLAUDE.md §4).
    """

    name: ClassVar[str] = "appendices"
    DESIGN: ClassVar[str] = "docs/SIMPLEERP-QA-FLEET.md"
    CLAUDE: ClassVar[str] = "CLAUDE.md"
    APPENDIX_A: ClassVar[re.Pattern[str]] = re.compile(r"^Appendix A\.")
    COPY: ClassVar[re.Pattern[str]] = re.compile(r"^[CD]\.\d+ (contracts/\S+\.json)$")
    COPIED_GLOBS: ClassVar[Tuple[str, ...]] = ("contracts/*.schema.json", "contracts/examples/*.example.json")

    def _compare(self, report: CheckReport, file: str, expected: str, origin: str) -> None:
        """Compare one file with the block it is copied from, and report the first line that differs."""
        path = self.root / file
        if not path.is_file():
            report.add(file, "line 1", f"The file is missing: extract it from {origin} of {self.DESIGN}.")
            return
        actual = path.read_text(encoding="utf-8")
        if actual == expected:
            report.count("copies")
            return
        ours, theirs = actual.split("\n"), expected.split("\n")
        line = next((n for n, (a, b) in enumerate(zip(ours, theirs, strict=False), 1) if a != b), None)
        line = line if line is not None else min(len(ours), len(theirs)) + 1
        report.add(file, f"line {line}", f"Differs from {origin} of {self.DESIGN}: update both in the same change.")

    def expected_copies(self, document: MarkdownDocument, report: CheckReport) -> Dict[str, str]:
        """Return each file the appendices hold, with its expected text.

        Args:
            document (MarkdownDocument): The design document.
            report (CheckReport): Where a heading without its block is reported.

        Returns:
            Dict[str, str]: For each file relative to the QA root, the text of its block.
        """
        copies: Dict[str, str] = {}
        for line, _, heading in document.headings():
            target: Optional[str] = None
            if self.APPENDIX_A.match(heading):
                target = self.CLAUDE
            elif match := self.COPY.match(heading):
                target = match.group(1)
            if target is None:
                continue
            block = document.block_after(line)
            if block is None:
                report.add(self.DESIGN, f"line {line}", f"No fenced block after the heading of {target}.")
                continue
            if target.endswith(".json"):
                try:
                    json.loads(block.text)
                except json.JSONDecodeError as error:
                    report.add(self.DESIGN, f"line {block.start + error.lineno}", f"{target}: invalid JSON: {error}")
            copies[target] = block.text
        return copies

    def run(self) -> CheckReport:
        """Compare ``CLAUDE.md`` with Appendix A, and ``contracts/`` with Appendices C and D.

        Returns:
            CheckReport: The files missing, extra or different.
        """
        report = CheckReport(self.name)
        design = self.root / self.DESIGN
        if not design.is_file():
            report.add(self.DESIGN, "line 1", "The design document is missing.")
            return report
        document = MarkdownDocument(design.read_text(encoding="utf-8"))
        copies = self.expected_copies(document, report)
        if self.CLAUDE not in copies:
            report.add(self.DESIGN, "line 1", "No Appendix A with the fenced text of CLAUDE.md.")
        for file, expected in sorted(copies.items()):
            origin = "Appendix A" if file == self.CLAUDE else f"the appendix block of {Path(file).name}"
            self._compare(report, file, expected, origin)
        present: Set[str] = {self.relative(path) for pattern in self.COPIED_GLOBS for path in self.root.glob(pattern)}
        for extra in sorted(present - set(copies)):
            report.add(extra, "line 1", f"No appendix of {self.DESIGN} holds this file.")
        return report
