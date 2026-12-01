from __future__ import annotations

# Standard library imports
import fcntl
import os
import time
from contextlib import contextmanager
from datetime import UTC, datetime
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Iterator, Optional, TextIO

# First-party imports
from erp_harness.checks.check_repository import CheckRepository


class E2eLock:
    """The machine-wide lock of the end-to-end step: one ``compose up``, Playwright and ``compose down`` at a time.

    Attributes:
        LOCK_FOLDER (str): The folder of the harness's locks, in the state folder of git's common directory.
        LOCK_FILE (str): The lock of the end-to-end step.
        POLL_S (float): How long the waiting checks sleep between two tries.
        WAIT_LOG_S (float): How often the waiting checks say again that they wait.
        repository (CheckRepository): Finds git's common directory.
        path (Optional[Path]): The lock file, when given; else it is found from the checkout.
        poll_s (float): How long the waiting checks sleep between two tries.
        logger (Logger): Logger instance.

    Notes:
        - **Two end-to-end steps at once overload the machine** (T1.40, 2026-12-01): two tickets' checks each started
          the stack of ``compose.e2e.yaml`` and Playwright, the load reached about 90 on 22 cores with under 3 GiB of
          memory free, and 33 of 282 Playwright tests failed on timeouts only, tests that passed in 2 to 6 seconds in
          the other theme. The fixers then started weakening the tests (TKT-6, TKT-16).
        - The lock is ``<git common dir>/erp/locks/e2e.lock``: every checkout, worktree and clean tree of the
          repository shares git's common directory, so two tickets' checks on one machine find the same file.
        - **It never deadlocks**: ``fcntl.flock`` belongs to the open file, so the kernel releases it when the process
          that holds it ends, killed or not. The holder writes its process, ticket and start time in the file, which
          the waiting checks log every ``WAIT_LOG_S``.
        - Outside a repository there is no other checkout to share the machine with: the step runs without the lock,
          with a warning (TKT-24).
    """

    LOCK_FOLDER: ClassVar[str] = "locks"
    LOCK_FILE: ClassVar[str] = "e2e.lock"
    POLL_S: ClassVar[float] = 5.0
    WAIT_LOG_S: ClassVar[float] = 60.0

    def __init__(
        self,
        repository: Optional[CheckRepository] = None,
        path: Optional[Path] = None,
        poll_s: Optional[float] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the lock.

        Args:
            repository (Optional[CheckRepository]): Finds git's common directory. Defaults to a new one.
            path (Optional[Path]): The lock file. Defaults to the one of the checkout the step runs for.
            poll_s (Optional[float]): How long to sleep between two tries. Defaults to ``POLL_S``.
            logger (Optional[Logger]): Logger instance.
        """
        self.repository = repository if repository else CheckRepository()
        self.path = path
        self.poll_s = poll_s if poll_s is not None else self.POLL_S
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _try(self, handle: TextIO) -> bool:
        """Try once to take the lock, without waiting.

        Args:
            handle (TextIO): The open lock file.

        Returns:
            bool: True when this process now holds the lock.
        """
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return False
        return True

    def _holder(self, path: Path) -> str:
        """Return who holds the lock, as its holder wrote it in the file.

        Args:
            path (Path): The lock file.

        Returns:
            str: The holder's process, ticket and start time, or ``unknown``.
        """
        try:
            text = path.read_text(encoding="utf-8").strip()
        except OSError:
            return "unknown"
        return text if text else "unknown"

    def _acquire(self, handle: TextIO, path: Path, ticket: str) -> float:
        """Take the lock, waiting for its holder as long as it takes, and say who holds it while waiting.

        Args:
            handle (TextIO): The open lock file.
            path (Path): The lock file.
            ticket (str): The ticket whose checks wait.

        Returns:
            float: How many seconds the checks waited.
        """
        started = time.monotonic()
        next_log_s = 0.0
        while not self._try(handle):
            waited = time.monotonic() - started
            if waited >= next_log_s:
                self.logger.warning(
                    "%s waits %.0f s for the end-to-end lock %s, held by %s.", ticket, waited, path, self._holder(path)
                )
                next_log_s = waited + self.WAIT_LOG_S
            time.sleep(self.poll_s)
        waited = time.monotonic() - started
        handle.seek(0)
        handle.truncate()
        handle.write(f"pid {os.getpid()}, ticket {ticket}, since {datetime.now(UTC).isoformat()}\n")
        handle.flush()
        self.logger.info("%s took the end-to-end lock %s after %.0f s.", ticket, path, waited)
        return waited

    ############################
    # Publicly Exposed Methods #
    ############################

    def lock_path(self, root: Path) -> Optional[Path]:
        """Return the lock file shared by every checkout and worktree of the repository a checkout belongs to.

        Args:
            root (Path): The checkout.

        Returns:
            Optional[Path]: ``<git common dir>/erp/locks/e2e.lock``, or None outside a repository.
        """
        if self.path is not None:
            return self.path
        common = self.repository.common_dir(root)
        if common is None:
            return None
        return common / self.repository.STATE_FOLDER / self.LOCK_FOLDER / self.LOCK_FILE

    @contextmanager
    def held(self, root: Path, ticket: str) -> Iterator[float]:
        """Hold the lock for the end-to-end step of a ticket, and release it whatever happens.

        Args:
            root (Path): The checkout the checks run for.
            ticket (str): The ticket whose checks run the step.

        Yields:
            float: How many seconds the checks waited for the lock.
        """
        path = self.lock_path(root)
        if path is None:
            self.logger.warning("No git common directory for %s: the end-to-end step runs without its lock.", root)
            yield 0.0
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a+", encoding="utf-8") as handle:
            waited = self._acquire(handle, path, ticket)
            try:
                yield waited
            finally:
                handle.seek(0)
                handle.truncate()
                handle.flush()
                fcntl.flock(handle, fcntl.LOCK_UN)
                self.logger.debug("%s released the end-to-end lock %s.", ticket, path)
