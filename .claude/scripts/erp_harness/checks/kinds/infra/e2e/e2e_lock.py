from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.checks.check_repository import CheckRepository
from erp_harness.checks.load.slot_lock import SlotLock


class E2eLock(SlotLock):
    """The machine-wide lock of the end-to-end step: one ``compose up``, Playwright and ``compose down`` at a time.

    Attributes:
        LOCK_FILE (str): The lock of the end-to-end step, the one slot of this lock.
        WHAT (str): What the lock is called in the messages.
        POLL_S (float): How long the waiting checks sleep between two tries.
        path (Optional[Path]): The lock file, when given; else it is found from the checkout.
        logger (Logger): Logger instance.

    Notes:
        - **Two end-to-end steps at once overload the machine** (T1.40, 2026-12-01): two tickets' checks each started
          the stack of ``compose.e2e.yaml`` and Playwright, the load reached about 90 on 22 cores with under 3 GiB of
          memory free, and 33 of 282 Playwright tests failed on timeouts only, tests that passed in 2 to 6 seconds in
          the other theme. The fixers then started weakening the tests (TKT-6, TKT-16).
        - The lock is ``<git common dir>/erp/locks/e2e.lock``, a ``SlotLock`` of one slot. It is taken inside the
          heavy-work slot of the whole ``checks.py`` run (``HeavySlots``), always after it: two ``checks.py`` runs may
          hold the two heavy slots at once, but only one of them runs the end-to-end step at a time.
    """

    LOCK_FILE: ClassVar[str] = "e2e.lock"
    WHAT: ClassVar[str] = "end-to-end lock"
    POLL_S: ClassVar[float] = 5.0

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
        super().__init__(repository, path.parent if path else None, poll_s, logger if logger else getLogger(__name__))
        self.path = path

    ############################
    # Internal Helpers Methods #
    ############################

    def _slot_names(self) -> List[str]:
        """Return the name of the one slot: the lock file.

        Returns:
            List[str]: ``e2e.lock``, or the name of the file given.
        """
        return [self.path.name if self.path is not None else self.LOCK_FILE]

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
        paths = self.slot_paths(root)
        self.logger.debug("The e2e lock of %s is at %s.", root, paths[0] if paths else None)
        return paths[0] if paths else None
