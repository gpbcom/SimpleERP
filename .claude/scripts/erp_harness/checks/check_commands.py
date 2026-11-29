from __future__ import annotations

# Standard library imports
import os
import shutil
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple


class CheckCommands:
    """The commands the checks of a ticket run, and the tools they look for on the ``PATH``.

    Attributes:
        TIMEOUT_S (int): How long one command may run.
        NOT_FOUND_CODE (int): The exit code of a command that is not installed.
        TIMED_OUT_CODE (int): The exit code of a command that ran past ``TIMEOUT_S``.
        logger (Logger): Logger instance.

    Notes:
        Every command and every look-up of a tool goes through this class, so that a test can stand in for both.
    """

    TIMEOUT_S: ClassVar[int] = 900
    NOT_FOUND_CODE: ClassVar[int] = 127
    TIMED_OUT_CODE: ClassVar[int] = 124

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the runner.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self, command: List[str], cwd: Path, env: Optional[Dict[str, str]] = None) -> Tuple[int, str]:
        """Run one command and return its exit code with its stdout and stderr, never raising for a missing tool.

        Args:
            command (List[str]): The command and its arguments.
            cwd (Path): The folder it runs in.
            env (Optional[Dict[str, str]]): Variables added to the environment, or None for the environment as it is.

        Returns:
            Tuple[int, str]: The exit code, 127 for a command not found and 124 after ``TIMEOUT_S``, and the output.
        """
        try:
            result = subprocess.run(
                command,
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=self.TIMEOUT_S,
                check=False,
                env={**os.environ, **env} if env else None,
            )
        except FileNotFoundError as error:
            self.logger.debug("%s is not installed.", error.filename)
            return self.NOT_FOUND_CODE, f"command not found: {error.filename}"
        except subprocess.TimeoutExpired:
            self.logger.debug("%s timed out.", command[0] if command else "")
            return self.TIMED_OUT_CODE, f"timed out after {self.TIMEOUT_S} s"
        return result.returncode, (result.stdout + result.stderr).strip()

    def which(self, name: str) -> Optional[str]:
        """Return the path of a tool on the ``PATH``.

        Args:
            name (str): The tool.

        Returns:
            Optional[str]: Its path, or None when it is not installed.
        """
        return shutil.which(name)
