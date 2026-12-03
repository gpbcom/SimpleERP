from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional
from xml.etree import ElementTree

# First-party imports
from erp_ci.releases.models.suite import Suite


class ReleaseReports:
    """Read the test reports CI uploads as ``test-report-*`` artifacts, one suite per report file (TKT-26).

    Attributes:
        VITEST_RESULT (re.Pattern[str]): The totals line of a Vitest log.
        TAP_COUNT (re.Pattern[str]): A count line of a TAP log, Node's test runner.
        TAP_FIELDS (Dict[str, str]): The counter each TAP count adds to, ``skipped`` for any other.
        PREFIX (str): What the name of an artifact starts with.
        logger (Logger): Logger instance.

    Notes:
        A JUnit XML report (pytest's, ``.xml``) and a test log (``.log``) are read. Any other file is left out. A
        log with no test in it is noted ``no test ran``, so that a suite that ran nothing never reads as a pass.
    """

    VITEST_RESULT: ClassVar[re.Pattern[str]] = re.compile(
        r"Tests\s+(?:(\d+) failed \| )?(\d+) passed(?: \| (\d+) skipped)?"
    )
    TAP_COUNT: ClassVar[re.Pattern[str]] = re.compile(r"^# (pass|fail|skipped|todo) (\d+)$", re.MULTILINE)
    TAP_FIELDS: ClassVar[Dict[str, str]] = {"pass": "passed", "fail": "failed"}
    PREFIX: ClassVar[str] = "test-report-"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reader.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _junit_suite(self, path: Path, name: str, report: str) -> Suite:
        """Read one JUnit XML report (pytest's): totals of its test suites.

        Args:
            path (Path): The JUnit XML file.
            name (str): The name of the suite.
            report (str): The report name shown in the table.

        Returns:
            Suite: The suite with its counts and its duration.
        """
        self.logger.debug("Reading the JUnit report of %s.", name)
        passed = failed = skipped = 0
        seconds = 0.0
        root = ElementTree.parse(path).getroot()
        for node in [root] if root.tag == "testsuite" else root.iter("testsuite"):
            tests = int(node.get("tests", 0))
            broken = int(node.get("failures", 0)) + int(node.get("errors", 0))
            ignored = int(node.get("skipped", 0))
            failed += broken
            skipped += ignored
            passed += tests - broken - ignored
            seconds += float(node.get("time", 0.0))
        return Suite(name, report, passed, failed, skipped, seconds, ())

    def _log_suite(self, path: Path, name: str, report: str) -> Suite:
        """Read a test log: Vitest or Node's test runner (TAP).

        Args:
            path (Path): The test log file.
            name (str): The name of the suite.
            report (str): The report name shown in the table.

        Returns:
            Suite: The suite with its counts, and a note when no test ran.
        """
        self.logger.debug("Reading the log report of %s.", name)
        counts: Dict[str, int] = {"passed": 0, "failed": 0, "skipped": 0}
        text = path.read_text(encoding="utf-8", errors="replace")
        for broken, passed, ignored in self.VITEST_RESULT.findall(text):
            counts["passed"] += int(passed)
            counts["failed"] += int(broken or 0)
            counts["skipped"] += int(ignored or 0)
        for kind, count in self.TAP_COUNT.findall(text):
            field = self.TAP_FIELDS.get(kind, "skipped")
            counts[field] += int(count)
        notes = ("no test ran",) if sum(counts.values()) == 0 else ()
        return Suite(name, report, counts["passed"], counts["failed"], counts["skipped"], 0.0, notes)

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self, reports: Path) -> List[Suite]:
        """Return one suite per report file under ``reports`` (one folder per CI artifact).

        Args:
            reports (Path): The folder the artifacts were downloaded to.

        Returns:
            List[Suite]: The suites, in the order of their paths.
        """
        suites: List[Suite] = []
        for path in sorted(p for p in reports.rglob("*") if p.is_file()):
            relative = path.relative_to(reports)
            name = "/".join(relative.with_suffix("").parts).removeprefix(self.PREFIX)
            match path.suffix:
                case ".xml":
                    suites.append(self._junit_suite(path, name, relative.as_posix()))
                case ".log":
                    suites.append(self._log_suite(path, name, relative.as_posix()))
        self.logger.debug("Read %d suites under %s.", len(suites), reports.name)
        return suites
