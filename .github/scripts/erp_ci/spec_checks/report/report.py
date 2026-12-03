from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.spec_checks.report.ai_findings import AiFindings
from erp_ci.spec_checks.report.report_comment import ReportComment
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient


class SpecCheckReport:
    """The report of the checks of one spec pull request, and the comment that carries it (E-F25-13, BR-F25-16).

    Attributes:
        PASSED (str): The ``result`` of a report with nothing to fix.
        BACK (str): The ``result`` of a report that goes back to the agent.
        root (Path): The root of the repository whose specifications are checked.
        spec_ids (SpecIdsClient): The one resolver of IDs, the harness command run as a child process.
        guard (AiFindings): Keeps only the findings of the AI checker that the specifications back.
        writer (ReportComment): Writes the comment.
        logger (Logger): Logger instance.

    Notes:
        - **The AI checker is never trusted:** see ``AiFindings``.
        - **A report never passes without the AI checker:** ``findings`` is ``None`` when it did not run.
        - No ID pattern is written here: the IDs are resolved through ``spec_ids``.
    """

    PASSED: ClassVar[str] = ReportComment.PASSED
    BACK: ClassVar[str] = "back to the agent"

    def __init__(self, root: Path, spec_ids: Optional[SpecIdsClient] = None, logger: Optional[Logger] = None) -> None:
        """Create the report builder of a repository.

        Args:
            root (Path): The root of the repository whose specifications are checked.
            spec_ids (Optional[SpecIdsClient]): The resolver of IDs. Defaults to ``SpecIdsClient(root)``.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.logger = logger if logger else getLogger(__name__)
        self.spec_ids = spec_ids if spec_ids else SpecIdsClient(root)
        self.guard = AiFindings(root, self.spec_ids)
        self.writer = ReportComment()

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(
        self,
        pull_request: str,
        tools: JsonTypes.Object,
        statements: JsonTypes.Object,
        findings: Optional[JsonTypes.Object],
    ) -> JsonTypes.Object:
        """Merge the tools' and the AI checker's findings into the report.

        Args:
            pull_request (str): The pull request, ``owner/name#number``.
            tools (JsonTypes.Object): The tool checks, under ``tool_checks``.
            statements (JsonTypes.Object): The new ``statements`` and the ``unsourced`` ones the tools found.
            findings (Optional[JsonTypes.Object]): The AI checker's findings, or ``None`` when it did not run.

        Returns:
            JsonTypes.Object: The report, with its ``result``.

        Raises:
            SESpecIdsFailed: When the resolver of IDs fails.
        """
        new = {self.guard.location(item): item for item in self.guard.items(statements, "statements")}
        unsourced: List[JsonTypes.Object] = []
        seen: List[Tuple[JsonTypes.Value, JsonTypes.Value]] = []
        for item in self.guard.items(statements, "unsourced"):
            if self.guard.location(item) not in seen:
                seen.append(self.guard.location(item))
                unsourced.append({**item, "found_by": "tools"})
        contradictions: List[JsonTypes.Object] = []
        ignored: List[JsonTypes.Object] = []
        if findings is not None:
            kept, dropped = self.guard.unsourced(findings, new, seen)
            unsourced += kept
            ignored += dropped
            kept, dropped = self.guard.contradictions(findings, new)
            contradictions += kept
            ignored += dropped
        checks = self.guard.items(tools, "tool_checks")
        clean = not unsourced and not contradictions and all(check.get("passed") for check in checks)
        ran = findings is not None
        result = self.PASSED if clean and ran else self.BACK
        self.logger.info("Spec check report of %s: %s.", pull_request, result)
        return {
            "pull_request": pull_request,
            "result": result,
            "unsourced": list(unsourced),
            "contradictions": list(contradictions),
            "tool_checks": list(checks),
            "ai_checker": {"ran": ran, "ignored": list(ignored)},
        }

    def comment(self, report: JsonTypes.Object) -> str:
        """Write the Markdown comment of a report.

        Args:
            report (JsonTypes.Object): The report.

        Returns:
            str: The comment, whose first line is the marker.
        """
        return self.writer.write(report)
