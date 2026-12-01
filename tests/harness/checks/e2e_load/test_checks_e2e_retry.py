"""Playwright runs on bounded workers, retries its failed tests once serially, and a load-driven timeout is never a
code failure (TKT-6).

On 2026-12-01, under a load of about 90 on 22 cores, 33 of T1.40's 282 Playwright tests failed on timeouts only; the
verifier sent each failing test file to a fixer, and the fixers started editing the tests to get past the timeouts.
"""

from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.harness.checks.e2e_load.helpers import (
    APP,
    ASSERTION,
    CHECK,
    SPEC_A,
    SPEC_B,
    TEST_A,
    TEST_B,
    TIMEOUT,
    a_run,
    evidence,
    run_e2e,
)

COMMAND = ["pnpm", "--dir", APP, "exec", "playwright", "test", "--config", "e2e/playwright.config.ts"]


class TestChecksE2eRetry:
    def test_playwright_runs_on_four_workers_and_a_run_that_passes_is_not_retried(self, tmp_path: Path) -> None:
        checks, runner = run_e2e(tmp_path, [a_run([], 5)])
        assert runner.playwright_tests == [[*COMMAND, "--workers=4"]]
        assert CHECK in checks.passed
        assert checks.failures == []

    def test_the_retry_runs_only_the_failed_tests_one_at_a_time(self, tmp_path: Path) -> None:
        _, runner = run_e2e(tmp_path, [a_run([(TEST_A, TIMEOUT), (TEST_B, TIMEOUT)], 3), a_run([], 2)])
        assert runner.playwright_tests == [[*COMMAND, "--workers=4"], [*COMMAND, "--last-failed", "--workers=1"]]

    def test_a_test_that_passes_on_the_retry_is_flaky_and_not_a_failure(self, tmp_path: Path) -> None:
        checks, _ = run_e2e(tmp_path, [a_run([(TEST_A, TIMEOUT), (TEST_B, TIMEOUT)], 3), a_run([], 2)], load=4.0)
        assert checks.failures == []
        assert CHECK in checks.passed
        text = evidence(checks)
        assert "== Run 1, 4 workers ==" in text
        assert "--last-failed --workers=1" in text
        assert "Flaky, failed once and passed on the serial retry, not failures: 2" in text
        assert f"  - {TEST_A.strip()}" in text
        assert "Failed twice, the verdict: 0" in text

    def test_only_a_test_that_fails_twice_reaches_the_verdict_and_its_own_file(self, tmp_path: Path) -> None:
        checks, _ = run_e2e(
            tmp_path, [a_run([(TEST_A, TIMEOUT), (TEST_B, ASSERTION)], 3), a_run([(TEST_B, ASSERTION)], 1)]
        )
        assert [(f["check"], f["file"], f["environment"]) for f in checks.failures] == [(CHECK, SPEC_B, False)]
        assert SPEC_A not in str(checks.failures)
        text = evidence(checks)
        assert "Flaky, failed once and passed on the serial retry, not failures: 1" in text
        assert "Failed twice, the verdict: 1" in text

    def test_timeouts_the_retry_did_not_clear_on_an_overloaded_machine_are_the_environment(
        self, tmp_path: Path
    ) -> None:
        checks, _ = run_e2e(
            tmp_path, [a_run([(TEST_A, TIMEOUT), (TEST_B, TIMEOUT)], 3), a_run([(TEST_A, TIMEOUT)], 1)], load=4.0
        )
        assert [(f["file"], f["environment"]) for f in checks.failures] == [(f"{APP}/e2e", True)]
        assert "The machine was overloaded, not the code." in str(checks.failures[0]["detail"])

    @pytest.mark.parametrize(
        ("error", "load"),
        [
            (TIMEOUT, 0.5),
            ("Test timeout of 30000ms exceeded.", 0.9),
            (ASSERTION, 4.0),
            (f"{ASSERTION}\n\n    {TIMEOUT}", 4.0),
        ],
    )
    def test_a_timeout_on_a_quiet_machine_or_another_failure_is_the_code_s(
        self, tmp_path: Path, error: str, load: float
    ) -> None:
        checks, _ = run_e2e(tmp_path, [a_run([(TEST_A, error)], 3), a_run([(TEST_A, error)], 0)], load=load)
        assert [(f["file"], f["environment"]) for f in checks.failures] == [(SPEC_A, False)]

    def test_a_run_that_fails_without_a_failed_test_is_not_retried(self, tmp_path: Path) -> None:
        checks, runner = run_e2e(tmp_path, [(1, "Error: e2e/playwright.config.ts: cannot load the configuration")])
        assert len(runner.playwright_tests) == 1
        assert [f["check"] for f in checks.failures] == [CHECK]
