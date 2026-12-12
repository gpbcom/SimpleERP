from __future__ import annotations

# Standard library imports
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, Optional, Set, Tuple


class CheckHooks:
    """The check hooks (TKT-13) running now on this machine, each with the processes it started, read from ``/proc``.

    Attributes:
        HOOK_NAME (str): What the command line of a check hook holds: the ``SubagentStop`` hook ``check_touched.py``.
        PROC (Path): The folder of the live processes.
        proc (Path): The folder read, ``PROC`` unless a test gives another.
        logger (Logger): Logger instance.

    Notes:
        - **An agent's hook runs after its last row.** Claude Code writes the structured result, then runs the
          ``SubagentStop`` hook, which checks the worker's worktree for 5 to 6 minutes (``pytest`` of a service), and
          only then hands the result to the workflow (L-95).
        - A hook counts for a worktree when it, or a process it started (``ruff``, ``mypy``, ``pytest``), works in
          that worktree: the hook itself may wait for a heavy-work slot with no child yet, or run from another folder.
        - A process of another user, or one that ends while it is read, is left out. Without ``/proc`` no hook is
          found, and the report keeps its ⚠️.
    """

    HOOK_NAME: ClassVar[str] = "check_touched.py"
    PROC: ClassVar[Path] = Path("/proc")

    def __init__(self, proc: Optional[Path] = None, logger: Optional[Logger] = None) -> None:
        """Create the reader.

        Args:
            proc (Optional[Path]): The folder of the live processes. Defaults to ``PROC``.
            logger (Optional[Logger]): Logger instance.
        """
        self.proc = proc if proc else self.PROC
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _process(self, folder: Path) -> Optional[Tuple[int, str, str]]:
        """Return one live process: its parent, its command line and its working folder.

        Args:
            folder (Path): The process's folder of ``/proc``.

        Returns:
            Optional[Tuple[int, str, str]]: The parent's ID, the command line and the working folder, ``None`` for a
            process that cannot be read.

        Notes:
            - Runs for every event: its outcome is logged one level up by ``running``.
        """
        try:
            stat = (folder / "stat").read_text(encoding="utf-8", errors="replace")
            command = (folder / "cmdline").read_bytes().replace(b"\0", b" ").decode("utf-8", "replace")
            cwd = os.readlink(folder / "cwd")
        except OSError:
            return None
        fields = stat.rsplit(")", 1)[-1].split()
        return (int(fields[1]), command, cwd) if len(fields) > 1 and fields[1].isdigit() else None

    def _processes(self) -> Dict[int, Tuple[int, str, str]]:
        """Return every live process this user can read, by its ID.

        Returns:
            Dict[int, Tuple[int, str, str]]: Each process's parent, command line and working folder.
        """
        found: Dict[int, Tuple[int, str, str]] = {}
        try:
            folders = [folder for folder in self.proc.iterdir() if folder.name.isdigit()]
        except OSError:
            self.logger.warning("No %s to read: no check hook can be found.", self.proc)
            return found
        for folder in folders:
            process = self._process(folder)
            if process is not None:
                found[int(folder.name)] = process
        self.logger.debug("Read %d live processes.", len(found))
        return found

    ############################
    # Publicly Exposed Methods #
    ############################

    def running(self, worktree: str) -> bool:
        """Return whether a check hook works in a worktree: the hook itself, or a process it started.

        Args:
            worktree (str): The worktree of an agent, empty when it has none.

        Returns:
            bool: ``True`` when a live check hook, or one of its descendants, works in the worktree.
        """
        if not worktree:
            return False
        root = os.path.realpath(worktree)
        processes = self._processes()
        hooks = {pid for pid, (_, command, _) in processes.items() if self.HOOK_NAME in command}
        for pid, (_, _, cwd) in processes.items():
            if cwd != root and not cwd.startswith(f"{root}/"):
                continue
            seen: Set[int] = set()
            current: Optional[int] = pid
            while current is not None and current not in seen:
                if current in hooks:
                    self.logger.debug("The check hook %d works in %s.", current, root)
                    return True
                seen.add(current)
                current = processes[current][0] if current in processes else None
        self.logger.debug("No check hook works in %s.", root)
        return False
