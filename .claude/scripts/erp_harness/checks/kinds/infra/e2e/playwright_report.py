from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from typing import ClassVar, List, Optional


class PlaywrightReport:
    """The reading of what ``playwright test`` printed with its ``list`` reporter: which tests failed, and how.

    Attributes:
        COUNT_LINE (re.Pattern[str]): A line of the summary that counts the tests of one outcome (``31 failed``).
        FAILURE_HEADER (re.Pattern[str]): The first line of one failure's detail (``1) [light] › e2e/x.e2e.ts:8:3 ›``).
        TEST_TIMEOUT (re.Pattern[str]): The error of a test that ran out of its time, in the test or in a fixture's
            tear-down (``Test timeout of 30000ms exceeded``, ``Tearing down "page" exceeded the test timeout``).
        logger (Logger): Logger instance.

    Notes:
        The summary lists every failed test under its count, one title a line (``[light] › e2e/x.e2e.ts:8:3 › ...``),
        and the detail of each failure comes before it, opened by its number. The same title in two runs is the same
        test in the same project.
    """

    COUNT_LINE: ClassVar[re.Pattern[str]] = re.compile(
        r"^ {0,2}(\d+) (failed|flaky|passed|skipped|did not run|interrupted)\b"
    )
    FAILURE_HEADER: ClassVar[re.Pattern[str]] = re.compile(r"^ {1,4}\d+\) \S")
    TEST_TIMEOUT: ClassVar[re.Pattern[str]] = re.compile(
        r"Test timeout of \d+ms exceeded|exceeded the test timeout of \d+ms"
    )

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the reading.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def failed_tests(self, out: str) -> List[str]:
        """Return the title of every test the summary lists as failed.

        Args:
            out (str): The output of ``playwright test``.

        Returns:
            List[str]: The titles, in the order of the summary, empty when the summary lists no failed test.
        """
        titles: List[str] = []
        inside = False
        for line in out.splitlines():
            count = self.COUNT_LINE.match(line)
            if count:
                inside = count.group(2) == "failed"
                continue
            if inside and " › " in line:
                titles.append(line.strip())
        self.logger.debug("The summary lists %d failed tests.", len(titles))
        return titles

    def failure_blocks(self, out: str) -> List[str]:
        """Return the detail of each failure, from its numbered header to the next one or to the summary.

        Args:
            out (str): The output of ``playwright test``.

        Returns:
            List[str]: The detail of each failure, header included.
        """
        blocks: List[List[str]] = []
        for line in out.splitlines():
            if self.FAILURE_HEADER.match(line):
                blocks.append([line])
            elif self.COUNT_LINE.match(line):
                break
            elif blocks:
                blocks[-1].append(line)
        self.logger.debug("The output holds %d failure blocks.", len(blocks))
        return ["\n".join(block) for block in blocks]

    def first_error(self, block: str) -> str:
        """Return the first line of a failure's detail after its header: the error that failed the test.

        Args:
            block (str): The detail of one failure.

        Returns:
            str: The line, stripped, or an empty string when the detail has none.
        """
        return next((line.strip() for line in block.splitlines()[1:] if line.strip()), "")

    def timeouts_only(self, out: str) -> bool:
        """Tell whether every failure of a run is a test that ran out of its time, and nothing else failed.

        Args:
            out (str): The output of ``playwright test``.

        Returns:
            bool: True when the run failed tests, and the first error of each failure is a test timeout.

        Notes:
            Only the first error counts: an assertion that failed (``expect(received).toBeLessThan(expected)``) and
            then left a fixture's tear-down to run out of time is the assertion's failure, not a timeout.
        """
        blocks = self.failure_blocks(out)
        failed = self.failed_tests(out)
        only = (
            bool(blocks)
            and len(blocks) == len(failed)
            and all(self.TEST_TIMEOUT.search(self.first_error(block)) for block in blocks)
        )
        self.logger.debug("%d failures of %d failed tests: timeouts only is %s.", len(blocks), len(failed), only)
        return only
