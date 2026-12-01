from __future__ import annotations

# Standard library imports
import fcntl
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_harness.checks.check_commands import CheckCommands


class ScriptedCommands(CheckCommands):
    """A stand-in for the commands of the end-to-end step: ``docker`` and ``pnpm`` are found and succeed, and each
    ``playwright test`` gives the next of ``playwright``'s exit codes and outputs.

    It records each command, and whether another open file held ``lock`` while it ran.
    """

    def __init__(self, playwright: List[Tuple[int, str]], lock: Optional[Path] = None) -> None:
        super().__init__()
        self.playwright = list(playwright)
        self.lock = lock
        self.commands: List[List[str]] = []
        self.held: List[bool] = []

    def locked(self) -> bool:
        if self.lock is None or not self.lock.is_file():
            return False
        with self.lock.open("a+", encoding="utf-8") as probe:
            try:
                fcntl.flock(probe, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return True
            fcntl.flock(probe, fcntl.LOCK_UN)
            return False

    def run(self, command: List[str], cwd: Path, env: Optional[Dict[str, str]] = None) -> Tuple[int, str]:
        self.commands.append(list(command))
        self.held.append(self.locked())
        if "playwright" in command and "test" in command:
            return self.playwright.pop(0) if self.playwright else (0, "")
        return 0, ""

    def which(self, name: str) -> Optional[str]:
        return f"/usr/bin/{name}" if name in ("docker", "pnpm") else None

    @property
    def playwright_tests(self) -> List[List[str]]:
        return [command for command in self.commands if "playwright" in command and "test" in command]
