from __future__ import annotations

# Standard library imports
import shutil
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Optional

# First-party imports
from erp_ci.releases.models.exceptions import SEReleaseReportsMissing
from erp_ci.releases.models.release_summary import ReleaseSummary
from erp_ci.releases.release_git import ReleaseGit
from erp_ci.releases.release_renderer import ReleaseRenderer
from erp_ci.releases.release_reports import ReleaseReports


class ReleaseWriter:
    """Write what a release delivers to master: the changelog, the release notes and the test reports (TKT-26).

    Attributes:
        CHANGELOG_HEADER (str): The header of a changelog that does not exist yet.
        UNRELEASED (str): The heading of the section of what no release holds yet.
        root (Path): The repository written.
        git (ReleaseGit): What the release reads from git.
        report_reader (ReleaseReports): The reader of the test reports.
        renderer (ReleaseRenderer): The writer of the pages.
        logger (Logger): Logger instance.

    Notes:
        **Nothing is written without a test report**: a release never reaches master without its tests, so the
        reports are read first and the folder of the release is only touched when there is at least one.
    """

    CHANGELOG_HEADER: ClassVar[str] = (
        "# Changelog\n\nEvery release of SimpleERP, newest first: one line per commit of each pull request merged into "
        "`develop`, written by the release workflow (TKT-26).\n"
    )
    UNRELEASED: ClassVar[str] = "## [Unreleased]"

    def __init__(
        self,
        root: Path,
        git: Optional[ReleaseGit] = None,
        reports: Optional[ReleaseReports] = None,
        renderer: Optional[ReleaseRenderer] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the writer of one repository.

        Args:
            root (Path): The repository.
            git (Optional[ReleaseGit]): What the release reads from git. A new one on ``root`` by default.
            reports (Optional[ReleaseReports]): The reader of the test reports. A new one by default.
            renderer (Optional[ReleaseRenderer]): The writer of the pages. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        self.root = root
        self.git = git if git else ReleaseGit(root)
        self.report_reader = reports if reports else ReleaseReports()
        self.renderer = renderer if renderer else ReleaseRenderer()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _write_changelog(self, section: str) -> None:
        """Put the release's section on top of the released ones, below the header and an ``[Unreleased]`` section.

        Args:
            section (str): The Markdown section of the release.
        """
        self.logger.debug("Writing the changelog.")
        path = self.root / self.renderer.CHANGELOG
        old = path.read_text(encoding="utf-8") if path.is_file() else self.CHANGELOG_HEADER
        head, _, rest = old.partition("\n## ")
        body = f"## {rest}" if rest else ""
        if body.startswith(self.UNRELEASED):
            unreleased, _, released = body.partition("\n## ")
            head = f"{head.rstrip()}\n\n{unreleased.rstrip()}"
            body = f"## {released}" if released else ""
        path.write_text(f"{head.rstrip()}\n\n{section.rstrip()}\n\n{body}".rstrip() + "\n", encoding="utf-8")

    ############################
    # Publicly Exposed Methods #
    ############################

    def write(self, version: str, reports: Path, day: str) -> ReleaseSummary:
        """Write the changelog, the release notes, the test report and the raw reports.

        Args:
            version (str): The version released, ``x.y.z``.
            reports (Path): The folder of the CI test reports.
            day (str): The date of the release, ``yyyy-mm-dd``.

        Returns:
            ReleaseSummary: What was written.

        Raises:
            SEReleaseReportsMissing: ``reports`` holds no test report. Nothing is written.
        """
        suites = self.report_reader.read(reports) if reports.is_dir() else []
        if not suites:
            self.logger.error("No test report in %s.", reports.name)
            raise SEReleaseReportsMissing(
                f"No test report in {reports}: a release never reaches master without its tests."
            )
        since = self.git.previous_release()
        commit = self.git.git("rev-parse", "HEAD")
        found = self.git.changes(since)
        folder = self.root / self.renderer.RELEASES / f"v{version}"
        if folder.exists():
            shutil.rmtree(folder)
        shutil.copytree(reports, folder / "tests")
        tickets = self.git.delivered_tickets(since)
        (folder / "TEST_REPORT.md").write_text(self.renderer.report_page(version, commit, suites), encoding="utf-8")
        notes = self.renderer.release_notes(version, day, commit, since, tickets, found, suites)
        (folder / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8")
        self._write_changelog(self.renderer.changelog_section(version, day, found))
        self.logger.info("Wrote the release v%s.", version)
        return ReleaseSummary(version, len(found), len(tickets), len(suites), folder)
