from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes


class ReportComment:
    """The Markdown comment that carries a spec check report on its pull request (UC-F25-23, E-F25-13).

    Attributes:
        MARKER (str): The first line of the comment, so that a later run finds and updates it.
        PASSED (str): The ``result`` of a report with nothing to fix.
        logger (Logger): Logger instance.

    Notes:
        - The comment addresses the agent when the report goes back to it, and the maintainers when it passed.
    """

    MARKER: ClassVar[str] = "<!-- spec-check-report -->"
    PASSED: ClassVar[str] = "passed"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the writer.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _items(self, data: JsonTypes.Object, key: str) -> List[JsonTypes.Object]:
        """Read a list of objects out of a JSON object.

        Args:
            data (JsonTypes.Object): The JSON object.
            key (str): The key of the list.

        Returns:
            List[JsonTypes.Object]: The objects of the list, empty when the key is missing.
        """
        value = data.get(key)
        if not isinstance(value, list):
            self.logger.debug("The key %s holds no list.", key)
            return []
        return [item for item in value if isinstance(item, dict)]

    def _link(self, pull_request: str, page: str) -> str:
        """Return the URL of a page on the repository of the pull request.

        Args:
            pull_request (str): The pull request, ``owner/name#number``.
            page (str): The page, relative to the root.

        Returns:
            str: The URL of the page on ``develop``.
        """
        return f"https://github.com/{pull_request.split('#')[0]}/blob/develop/{page}"

    def _table(self, report: JsonTypes.Object) -> List[str]:
        """Write the table of the tool checks.

        Args:
            report (JsonTypes.Object): The report.

        Returns:
            List[str]: The Markdown lines of the table.
        """
        lines = ["| Check | Result |", "| --- | --- |"]
        for check in self._items(report, "tool_checks"):
            lines.append(f"| {check.get('name')} | {'passed' if check.get('passed') else 'failed'} |")
        self.logger.debug("Wrote a table of %d tool checks.", len(lines) - 2)
        return lines

    ############################
    # Publicly Exposed Methods #
    ############################

    def write(self, report: JsonTypes.Object) -> str:
        """Write the Markdown comment of a report.

        Args:
            report (JsonTypes.Object): The report.

        Returns:
            str: The comment, whose first line is the marker.
        """
        pull_request = str(report["pull_request"])
        lines = [self.MARKER, "", "## Spec check report", ""]
        if report["result"] == self.PASSED:
            lines.append("The spec check passed. The maintainers are asked to review this pull request.")
        else:
            lines.append("The spec check sent this pull request back to the agent. Fix each item below.")
        ai_checker = report["ai_checker"]
        if isinstance(ai_checker, dict) and not ai_checker.get("ran"):
            lines += ["", "The AI checker did not run, so the report cannot pass."]
        unsourced = self._items(report, "unsourced")
        if unsourced:
            lines += ["", "### Unsourced statements", ""]
            for item in unsourced:
                lines.append(
                    f"- `{item.get('page')}:{item.get('line')}` {item.get('statement')} ({item.get('found_by')})"
                )
        contradictions = self._items(report, "contradictions")
        if contradictions:
            lines += ["", "### Contradictions", ""]
            for item in contradictions:
                url = self._link(pull_request, str(item.get("decision_page")))
                lines.append(
                    f"- `{item.get('page')}:{item.get('line')}` {item.get('statement')}: "
                    f"contradicts [{item.get('decision')}]({url}). {item.get('reason')}"
                )
        failed = [check for check in self._items(report, "tool_checks") if not check.get("passed")]
        if failed:
            lines += ["", "### Tool check findings", ""]
        for check in failed:
            for finding in self._items(check, "findings"):
                lines.append(f"- `{finding.get('page')}:{finding.get('line')}` {finding.get('message')}")
        lines += ["", "### Tool checks", "", *self._table(report), ""]
        self.logger.debug("Wrote a comment of %d lines.", len(lines))
        return "\n".join(lines)
