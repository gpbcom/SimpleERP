from __future__ import annotations

from pathlib import Path
from typing import List, Optional, Sequence

from qa_orchestrator.validate.agents_check import AgentFilesCheck
from qa_orchestrator.validate.appendices import AppendixCheck
from qa_orchestrator.validate.issues import Check, CheckReport, Issue
from qa_orchestrator.validate.links import LinkCheck
from qa_orchestrator.validate.mermaid import MermaidCheck
from qa_orchestrator.validate.schemas import SchemaCheck


class Validation:
    """Every check of ``qa validate``, run in order (§12.3, CLAUDE.md §5).

    Attributes:
        root (Path): The QA root.
        checks (List[Check]): The checks: schemas and examples (QA-002), agent files (QA-003), the appendix copies,
            the Mermaid blocks and the links (QA-004).
        reports (List[CheckReport]): The reports of the last run.

    Notes:
        Later tickets add their checks to ``checks``: catalogue integrity and traceability (QA-051), the determinism
        lint (QA-054), the request-text lint (QA-092).
    """

    def __init__(self, root: Path, checks: Optional[Sequence[Check]] = None, node: Optional[str] = None) -> None:
        """Create the validation of one QA root.

        Args:
            root (Path): The QA root.
            checks (Optional[Sequence[Check]]): The checks; every check of Q0 by default.
            node (Optional[str]): The Node executable of the Mermaid check.
        """
        self.root = root
        self.checks: List[Check] = (
            list(checks)
            if checks is not None
            else [
                SchemaCheck(root),
                AgentFilesCheck(root),
                AppendixCheck(root),
                MermaidCheck(root, node),
                LinkCheck(root),
            ]
        )
        self.reports: List[CheckReport] = []

    def run(self) -> List[Issue]:
        """Run every check.

        Returns:
            List[Issue]: Every problem found, in check order; empty when the QA root is valid.
        """
        self.reports = [check.run() for check in self.checks]
        return [issue for report in self.reports for issue in report.issues]

    def summary(self) -> str:
        """Return one line saying what the last run checked, such as ``schemas: 7 schemas, 7 documents``."""
        parts: List[str] = []
        for report in self.reports:
            counts = ", ".join(f"{number} {kind}" for kind, number in sorted(report.counts.items()))
            parts.append(f"{report.check} ({counts if counts else 'nothing to check'})")
        return "; ".join(parts)
