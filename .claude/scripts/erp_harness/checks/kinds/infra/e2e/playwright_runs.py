from __future__ import annotations

# Standard library imports
import time
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_harness.checks.kinds.infra.e2e.machine_load import MachineLoad
from erp_harness.checks.kinds.infra.e2e.playwright_report import PlaywrightReport
from erp_harness.checks.ticket_checks import TicketChecks


class PlaywrightRuns:
    """One front end's Playwright tests in the end-to-end step: a run on a few workers, then one serial retry.

    Attributes:
        WORKERS (int): The Playwright workers of the first run.
        RETRY_WORKERS (int): The Playwright workers of the retry.
        RETRY_WAIT_S (float): How long to wait before the retry, so that the load of the first run settles.
        LOAD_PER_CPU_MAX (float): The load for each processor above which tests that ran out of time twice are the
            machine's fault, not the code's.
        report (PlaywrightReport): Reads what Playwright printed.
        load (MachineLoad): Reads the load of the machine.
        retry_wait_s (float): How long to wait before the retry.
        logger (Logger): Logger instance.

    Notes:
        - **Load-driven timeouts are never code failures** (T1.40, 2026-12-01): two end-to-end steps at once pushed
          the load to about 90 on 22 cores, 33 of 282 tests failed on ``Test timeout of 30000ms exceeded`` only, and
          the fixers sent to those test files started weakening the tests.
        - ``WORKERS`` is 4, against Playwright's default of half the processors (11 on the 22 of the machine of
          T1.40): each worker drives its own Chromium, which needs about one processor and 300 to 500 MiB while a
          screen renders, so 4 workers stay under a fifth of the processors and about 2 GiB beside the stack and the
          other tickets' checks. CI's runners have 4 processors, so CI itself runs 2 workers. The tests of T1.40 took
          2 to 6 s each: 282 of them on 4 workers take about 4 minutes, well within the step's 900 s.
        - The tests that failed are run once more, alone and one at a time (Playwright's own ``--last-failed``, with
          ``--workers=1``), after ``RETRY_WAIT_S``. A test that passes then is reported as flaky in the evidence, never
          as a failure: only a test that fails twice reaches the verdict, and the verdict is read from the retry's
          output, so a flaky test's file goes to no fixer.
        - **A test that ran out of its time twice, the second time alone, on a machine whose load is above
          ``LOAD_PER_CPU_MAX`` for each processor, is the environment's fault**: when every failure of the retry is
          such a timeout, the failure is flagged ``environment`` and goes to the person, never to a fixer, who could
          only make it pass by weakening the test (TKT-6). On a machine below that load, a timeout is the code's.
        - Both runs are written to the check's evidence, with the flaky tests and those that failed twice.
    """

    WORKERS: ClassVar[int] = 4
    RETRY_WORKERS: ClassVar[int] = 1
    RETRY_WAIT_S: ClassVar[float] = 15.0
    LOAD_PER_CPU_MAX: ClassVar[float] = 1.0

    def __init__(
        self,
        report: Optional[PlaywrightReport] = None,
        load: Optional[MachineLoad] = None,
        retry_wait_s: Optional[float] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the runs.

        Args:
            report (Optional[PlaywrightReport]): Reads what Playwright printed. Defaults to a new one.
            load (Optional[MachineLoad]): Reads the load of the machine. Defaults to a new one.
            retry_wait_s (Optional[float]): How long to wait before the retry. Defaults to ``RETRY_WAIT_S``.
            logger (Optional[Logger]): Logger instance.
        """
        self.report = report if report else PlaywrightReport()
        self.load = load if load else MachineLoad()
        self.retry_wait_s = retry_wait_s if retry_wait_s is not None else self.RETRY_WAIT_S
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _evidence(
        self, first: str, out: str, retry: str, retry_out: str, flaky: List[str], twice: List[str], load: float
    ) -> str:
        """Return the evidence of both runs, with the flaky tests and those that failed twice.

        Args:
            first (str): The command of the first run.
            out (str): Its output.
            retry (str): The command of the retry.
            retry_out (str): Its output.
            flaky (List[str]): The tests that failed once and passed on the retry.
            twice (List[str]): The tests that failed twice.
            load (float): The highest load for each processor read around the retry.

        Returns:
            str: The evidence.
        """
        lines = [
            f"== Run 1, {self.WORKERS} workers ==",
            f"$ {first}",
            out,
            "",
            f"== Run 2, the failed tests only, {self.RETRY_WORKERS} worker, after {self.retry_wait_s:.0f} s ==",
            f"$ {retry}",
            retry_out,
            "",
            f"== Verdict (load {load:.2f} for each processor, threshold {self.LOAD_PER_CPU_MAX:.2f}) ==",
            f"Flaky, failed once and passed on the serial retry, not failures: {len(flaky)}",
            *[f"  - {title}" for title in flaky],
            f"Failed twice, the verdict: {len(twice)}",
            *[f"  - {title}" for title in twice],
        ]
        self.logger.debug("Wrote the evidence of two runs: %d flaky tests, %d failed twice.", len(flaky), len(twice))
        return "\n".join(lines)

    ############################
    # Publicly Exposed Methods #
    ############################

    def test_app(self, checks: TicketChecks, name: str, command: List[str], file: str, env: Dict[str, str]) -> bool:
        """Run a front end's Playwright tests on ``WORKERS`` workers, retry the failed ones serially, and judge.

        Args:
            checks (TicketChecks): The checks of the ticket.
            name (str): The check, ``playwright <app>``.
            command (List[str]): ``playwright test`` with its configuration, without its workers.
            file (str): The file a failure goes to when its output names none of the ticket's.
            env (Dict[str, str]): The variables of the run.

        Returns:
            bool: True when every test passed, at the first run or at the retry.
        """
        root = checks.root
        first = [*command, f"--workers={self.WORKERS}"]
        code, out = checks.runner.run(first, root, env)
        failed = self.report.failed_tests(out)
        if code == 0 or not failed or checks.environment.environment_failure(code, out, root):
            checks.save(name, f"$ {' '.join(first)}", "cwd .", out)
            return checks.judge(name, code, out, file)
        self.logger.info(
            "%d tests of %s failed: retrying them serially in %.0f s.", len(failed), name, self.retry_wait_s
        )
        time.sleep(self.retry_wait_s)
        before = self.load.per_cpu()
        retry = [*command, "--last-failed", f"--workers={self.RETRY_WORKERS}"]
        retry_code, retry_out = checks.runner.run(retry, root, env)
        load = max(before, self.load.per_cpu())
        again = (self.report.failed_tests(retry_out) or failed) if retry_code != 0 else []
        flaky = [title for title in failed if title not in again]
        if flaky:
            self.logger.warning("%d tests of %s failed once and passed on the serial retry: flaky.", len(flaky), name)
        blame = retry_code != 0 and load > self.LOAD_PER_CPU_MAX and self.report.timeouts_only(retry_out)
        evidence = self._evidence(" ".join(first), out, " ".join(retry), retry_out, flaky, again, load)
        checks.save(name, f"$ {' '.join(first)}\n$ {' '.join(retry)}", "cwd .", evidence)
        if not blame:
            return checks.judge(name, retry_code, retry_out, file)
        self.logger.warning(
            "%d tests of %s ran out of time twice under a load of %.2f for each processor: the environment's fault.",
            len(again),
            name,
            load,
        )
        verdict = "\n".join(
            [
                retry_out,
                f"{len(again)} tests ran out of time twice, the second time alone, under a load of {load:.2f} for each "
                f"processor, above {self.LOAD_PER_CPU_MAX:.2f}.",
                "The machine was overloaded, not the code.",
                "Run the checks again on a quieter machine, and never weaken a test for it.",
            ]
        )
        return checks.judge(name, retry_code, verdict, file, blame_environment=True)
