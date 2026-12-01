from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List, Optional, Tuple

# First-party imports
from erp_harness.checks.kinds.infra.e2e.e2e_lock import E2eLock
from erp_harness.checks.kinds.infra.e2e.playwright_runs import PlaywrightRuns
from erp_harness.checks.kinds.infra.e2e_checks import E2eChecks
from erp_harness.checks.ticket_checks import TicketChecks
from tests.harness.checks.e2e_load.fixed_load import FixedLoad
from tests.harness.checks.e2e_load.scripted_commands import ScriptedCommands

COMPOSE = """services:
  backoffice:
    image: ${ERP_IMAGE_PREFIX}-backoffice:${ERP_IMAGE_TAG}
    ports:
      - "${ERP_BACKOFFICE_PORT:-8080}:8080"
"""
APP = "frontend/backoffice"
SCREEN = f"{APP}/src/App.vue"
SPEC_A = f"{APP}/e2e/lists/triages.e2e.ts"
SPEC_B = f"{APP}/e2e/intake/report-a-bug.e2e.ts"
TEST_A = "[light] › e2e/lists/triages.e2e.ts:76:3 › S-F25-L11 Triages › Filtered shows the chip"
TEST_B = "[dark] › e2e/intake/report-a-bug.e2e.ts:103:3 › S-F25-01 Report a bug › empty: the form shows"
TIMEOUT = 'Tearing down "accessibility" exceeded the test timeout of 30000ms.'
ASSERTION = "Error: expect(locator).toHaveText(expected) failed"
TICKET = "T9.07"
CHECK = f"playwright {APP}"


def a_repository(tmp_path: Path) -> Path:
    root = tmp_path / "root"
    for name in (f"{APP}/Dockerfile", SCREEN, f"{APP}/e2e/playwright.config.ts", SPEC_A, SPEC_B):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text("x\n", encoding="utf-8")
    (root / "compose.e2e.yaml").write_text(COMPOSE, encoding="utf-8")
    return root


def a_run(failures: List[Tuple[str, str]], passed: int) -> Tuple[int, str]:
    """Return the exit code and the output of ``playwright test`` with its list reporter, for ``failures``, each a test
    title with its error, and ``passed`` tests that passed."""
    lines = [f"Running {len(failures) + passed} tests using 4 workers", ""]
    for number, (title, error) in enumerate(failures, start=1):
        lines += [f"  {number}) {title} ", "", f"    {error}", "", "    Error Context: test-results/x/error-context.md"]
    if failures:
        lines += [f"  {len(failures)} failed", *[f"    {title} " for title, _ in failures]]
    if passed:
        lines.append(f"  {passed} passed (1.0m)")
    return (1 if failures else 0), "\n".join(lines)


def run_e2e(
    tmp_path: Path, playwright: List[Tuple[int, str]], load: float = 0.2, lock: Optional[Path] = None
) -> Tuple[TicketChecks, ScriptedCommands]:
    """Run the end-to-end checks of a change to a screen, with ``playwright``'s runs and a machine at ``load``."""
    root = a_repository(tmp_path)
    path = lock if lock else tmp_path / "locks" / "e2e.lock"
    runner = ScriptedCommands(playwright, path)
    checks = TicketChecks(TICKET, root, [SCREEN, SPEC_A, SPEC_B], runner, repository=root)
    runs = PlaywrightRuns(load=FixedLoad(load), retry_wait_s=0)
    E2eChecks(lock=E2eLock(path=path, poll_s=0.05), runs=runs).apply(checks, [SCREEN, SPEC_A, SPEC_B])
    return checks, runner


def evidence(checks: TicketChecks) -> str:
    return (checks.evidence / "playwright-frontend-backoffice.txt").read_text(encoding="utf-8")
