from __future__ import annotations

# Standard library imports
import subprocess
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple


class ProcessRunner:
    """Run a command line and report how it ended, without ever raising.

    Attributes:
        MISSING_CODE (int): The exit code reported when the command cannot be started.
        logger (Logger): Logger instance.
    """

    MISSING_CODE: ClassVar[int] = 127

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the runner.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def call(self, command: List[str]) -> Tuple[int, str, str]:
        """Run a command and return its exit code, output and error output.

        Args:
            command (List[str]): The command and its arguments.

        Returns:
            Tuple[int, str, str]: The exit code, stdout and stderr, with 127 when the command is missing.
        """
        self.logger.debug("Running %s.", " ".join(command[:2]))
        try:
            done = subprocess.run(command, capture_output=True, text=True, check=False)
        except OSError as error:
            self.logger.info("Cannot start %s: %s.", command[0], type(error).__name__)
            return self.MISSING_CODE, "", f"{command[0]}: {type(error).__name__}"
        return done.returncode, done.stdout, done.stderr
