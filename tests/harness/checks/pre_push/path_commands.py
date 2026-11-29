from __future__ import annotations

# Standard library imports
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_harness.checks.check_commands import CheckCommands


class PathCommands(CheckCommands):
    """The commands of the checks with one folder alone as their ``PATH``: that of the stand-in tools of a test."""

    def __init__(self, folder: Path) -> None:
        super().__init__()
        self.folder = folder

    def run(self, command: List[str], cwd: Path, env: Optional[Dict[str, str]] = None) -> Tuple[int, str]:
        return super().run(command, cwd, {**(env or {}), "PATH": str(self.folder)})

    def which(self, name: str) -> Optional[str]:
        return shutil.which(name, path=str(self.folder))
