from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_ci.releases.models.change import Change
from erp_ci.releases.models.delivered_ticket import DeliveredTicket
from erp_ci.releases.models.suite import Suite


class ReleaseRenderer:
    """Write the pages of a release: its changelog section, its release notes and its test report (TKT-26).

    Attributes:
        GROUPS (List[Tuple[str, str]]): The kinds of change, in the order the changelog lists them, with their title.
        RELEASES (Path): The folder of the releases, relative to the repository.
        CHANGELOG (str): The changelog, at the root of the repository.
        PRODUCT (str): The name of the product.
        logger (Logger): Logger instance.

    Notes:
        The pages hold what the repository and the CI reports hold, and no timestamp of their own: the date is the
        one the caller gives.
    """

    GROUPS: ClassVar[List[Tuple[str, str]]] = [
        ("ticket", "🎫 Tickets"),
        ("harness", "🧰 Harness"),
        ("specs", "📐 Specifications"),
        ("ci", "🚦 CI/CD and fixes"),
        ("other", "📦 Other changes"),
    ]
    RELEASES: ClassVar[Path] = Path("docs/releases")
    CHANGELOG: ClassVar[str] = "CHANGELOG.md"
    PRODUCT: ClassVar[str] = "SimpleERP"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the renderer.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _change_line(self, change: Change) -> str:
        """Write one changelog line, with the pull request that brought the change.

        Args:
            change (Change): The change to write.

        Returns:
            str: The Markdown bullet of the change.
        """
        self.logger.debug("Rendering the line of a change of kind %s.", change.kind)
        suffix = (
            f" (#{change.pull_request})"
            if change.pull_request and f"(#{change.pull_request})" not in change.subject
            else ""
        )
        return f"- {change.subject}{suffix}"

    def _suite_table(self, suites: List[Suite]) -> List[str]:
        """Write the table of the test suites: one row per report, with its counts and its link.

        Args:
            suites (List[Suite]): The test suites to list.

        Returns:
            List[str]: The lines of the Markdown table.
        """
        self.logger.debug("Rendering the table of the suites.")
        lines = [
            "| Suite | ✅ Passed | ❌ Failed | ⏭️ Skipped | ⏱️ Time | Report |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for suite in suites:
            icon = "❌" if suite.failed else ("➖" if suite.passed + suite.skipped == 0 else "✅")  # noqa: RUF001
            notes = f" ({'; '.join(suite.notes)})" if suite.notes else ""
            lines.append(
                f"| {icon} {suite.name}{notes} | {suite.passed} | {suite.failed} | {suite.skipped} | "
                f"{suite.seconds:.1f} s | [{Path(suite.report).name}](tests/{suite.report}) |"
            )
        return lines

    def _totals(self, suites: List[Suite]) -> Tuple[int, int, int]:
        """Return the passed, failed and skipped counts of every suite together.

        Args:
            suites (List[Suite]): The test suites to add up.

        Returns:
            Tuple[int, int, int]: The passed, failed and skipped counts.
        """
        return sum(s.passed for s in suites), sum(s.failed for s in suites), sum(s.skipped for s in suites)

    ############################
    # Publicly Exposed Methods #
    ############################

    def changelog_section(self, version: str, day: str, found: List[Change]) -> str:
        """Write the changelog section of the release, its changes grouped by kind.

        Args:
            version (str): The version released.
            day (str): The date of the release, ``yyyy-mm-dd``.
            found (List[Change]): The changes since the previous release.

        Returns:
            str: The section, with its heading.
        """
        self.logger.debug("Rendering the changelog section of v%s.", version)
        lines = [f"## [v{version}]({self.RELEASES.as_posix()}/v{version}/RELEASE_NOTES.md) - {day}", ""]
        for kind, title in self.GROUPS:
            group = [change for change in found if change.kind == kind]
            if group:
                lines += [f"### {title}", "", *[self._change_line(change) for change in group], ""]
        if not found:
            lines += ["No change since the previous release.", ""]
        return "\n".join(lines)

    def report_page(self, version: str, commit: str, suites: List[Suite]) -> str:
        """Write ``TEST_REPORT.md``: the verdict and the table of the test suites.

        Args:
            version (str): The version released.
            commit (str): The released commit.
            suites (List[Suite]): The test suites.

        Returns:
            str: The page.
        """
        self.logger.debug("Rendering the test report of v%s.", version)
        passed, failed, skipped = self._totals(suites)
        verdict = f"❌ {failed} failed" if failed else "✅ Every test passed"
        return "\n".join(
            [
                f"# 🧪 Test report: {self.PRODUCT} v{version}",
                "",
                (
                    f"**Commit:** `{commit}` · **Verdict:** {verdict} · ✅ {passed} passed · ❌ {failed} failed · "
                    f"⏭️ {skipped} skipped"
                ),
                "",
                (
                    "Every suite of CI, run on the released commit with every service, package and front end "
                    "selected. The raw reports are in [tests/](tests/)."
                ),
                "",
                *self._suite_table(suites),
                "",
            ]
        )

    def release_notes(
        self,
        version: str,
        day: str,
        commit: str,
        since: Optional[str],
        tickets: List[DeliveredTicket],
        found: List[Change],
        suites: List[Suite],
    ) -> str:
        """Write ``RELEASE_NOTES.md``: the tickets delivered, the test summary and the changes by kind.

        Args:
            version (str): The version released.
            day (str): The date of the release, ``yyyy-mm-dd``.
            commit (str): The released commit.
            since (Optional[str]): The previous release, or ``None`` for the first one.
            tickets (List[DeliveredTicket]): The tickets delivered.
            found (List[Change]): The changes since the previous release.
            suites (List[Suite]): The test suites.

        Returns:
            str: The page.
        """
        self.logger.debug("Rendering the release notes of v%s.", version)
        passed, failed, skipped = self._totals(suites)
        lines = [
            f"# 🚀 {self.PRODUCT} v{version}",
            "",
            f"**Released:** {day} · **Commit:** `{commit}` · **Since:** `{since or 'the first commit'}`",
            "",
            (
                f"> [!NOTE]\n> {len(tickets)} ticket(s) delivered, {len(found)} change(s), "
                f"tests: ✅ {passed} passed, ❌ {failed} failed, ⏭️ {skipped} skipped."
            ),
            "",
            "## 🎫 Tickets delivered",
            "",
        ]
        if tickets:
            lines += ["| Ticket | Title | Features, use cases and business rules |", "| --- | --- | --- |"]
            for ticket, title, features in tickets:
                link = f"[{ticket}](../../tickets/{ticket}/EXPLAIN.md)"
                lines.append(f"| {link} | {title} | {'<br>'.join(features) or '➖'} |")  # noqa: RUF001
        else:
            lines.append("No roadmap ticket was finished in this release.")
        lines += ["", "## 🧪 Tests", "", "[🧪 Full test report](TEST_REPORT.md)", "", *self._suite_table(suites), ""]
        lines += ["## 📜 Changes", "", f"The [changelog](../../../{self.CHANGELOG}) lists every commit. By kind:", ""]
        for kind, title in self.GROUPS:
            count = len([change for change in found if change.kind == kind])
            if count:
                lines.append(f"- {title}: {count}")
        return "\n".join(lines).rstrip() + "\n"
