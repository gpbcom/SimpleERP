"""Two tickets' checks on one machine run their end-to-end steps one after the other, never at once (TKT-16).

On 2026-12-01 two end-to-end steps of T1.40 overlapped: the load reached about 90 on 22 cores, 33 of 282 Playwright
tests failed on timeouts only, and the fixers started weakening the tests. The step now runs under ``fcntl.flock`` on
``<git common dir>/erp/locks/e2e.lock``, which the kernel releases when its holder dies.
"""

from __future__ import annotations

# Standard library imports
import logging
import os
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import List

# Third-party imports
import pytest

# First-party imports
from erp_harness.checks.kinds.infra.e2e.e2e_lock import E2eLock
from tests.harness.checks.e2e_load.helpers import a_run, run_e2e
from tests.harness.checks.pre_push.helpers import git

HOLDER = (
    "import fcntl, sys, time\n"
    "handle = open(sys.argv[1], 'a+')\n"
    "fcntl.flock(handle, fcntl.LOCK_EX)\n"
    "print('held', flush=True)\n"
    "time.sleep(120)\n"
)


def hold(path: Path, events: List[str], entered: threading.Event) -> None:
    """Hold the lock at ``path`` for half a second as the checks of T9.01, recording when they enter and leave."""
    with E2eLock(path=path).held(path.parent, "T9.01"):
        events.append("first in")
        entered.set()
        time.sleep(0.5)
        events.append("first out")


class TestChecksE2eLock:
    def test_the_whole_end_to_end_step_runs_under_the_lock_and_releases_it(self, tmp_path: Path) -> None:
        lock = tmp_path / "locks" / "e2e.lock"
        _, runner = run_e2e(tmp_path, [a_run([], 3)], lock=lock)
        assert runner.commands[0][-4:] == ["up", "--build", "--detach", "--wait"]
        assert any(command[-3:] == ["down", "--volumes", "--remove-orphans"] for command in runner.commands)
        assert runner.held == [True] * len(runner.commands)
        assert runner.locked() is False

    def test_the_lock_is_one_file_in_git_s_common_directory_for_every_worktree(self, tmp_path: Path) -> None:
        main = tmp_path / "main"
        main.mkdir()
        git(main, "init", "-q", "-b", "develop")
        git(main, "commit", "-q", "--allow-empty", "-m", "start")
        git(main, "worktree", "add", "-q", str(tmp_path / "tree"), "-b", "feature/x")
        expected = (main / ".git" / "erp" / "locks" / "e2e.lock").resolve()
        found = E2eLock().lock_path(main)
        assert found is not None
        assert found.resolve() == expected
        tree = E2eLock().lock_path(tmp_path / "tree")
        assert tree is not None
        assert tree.resolve() == expected

    def test_a_second_step_waits_for_the_first_and_says_so(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        path = tmp_path / "e2e.lock"
        events: List[str] = []
        entered = threading.Event()

        thread = threading.Thread(target=hold, args=(path, events, entered))
        thread.start()
        assert entered.wait(5)
        with caplog.at_level(logging.WARNING), E2eLock(path=path, poll_s=0.05).held(tmp_path, "T9.02") as waited:
            events.append("second in")
        thread.join()
        assert events == ["first in", "first out", "second in"]
        assert waited > 0.2
        assert any("T9.02 waits" in record.getMessage() and "T9.01" in record.getMessage() for record in caplog.records)

    def test_the_lock_is_released_when_its_holder_is_killed(self, tmp_path: Path) -> None:
        path = tmp_path / "e2e.lock"
        holder = subprocess.Popen([sys.executable, "-c", HOLDER, str(path)], stdout=subprocess.PIPE, text=True)
        try:
            assert holder.stdout is not None
            assert holder.stdout.readline().strip() == "held"
            os.kill(holder.pid, signal.SIGKILL)
        finally:
            holder.wait(10)
            if holder.stdout is not None:
                holder.stdout.close()
        with E2eLock(path=path, poll_s=0.05).held(tmp_path, "T9.03") as waited:
            assert waited < 1.0

    def test_outside_a_repository_the_step_runs_without_the_lock(self, tmp_path: Path) -> None:
        assert E2eLock().lock_path(tmp_path) is None
        with E2eLock().held(tmp_path, "T9.04") as waited:
            assert waited == 0.0
