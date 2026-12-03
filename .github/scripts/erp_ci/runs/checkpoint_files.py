from __future__ import annotations

# Standard library imports
import subprocess
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_ci.runs.models.exceptions import SECheckpointRefused


class CheckpointFiles:
    """Keep the files a checkpoint is read from and written to outside the checkout.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the guard.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _toplevel(self) -> Optional[Path]:
        """Return the checkout the script runs in, if any.

        Returns:
            Optional[Path]: The top level of the git work tree, or None outside one.
        """
        try:
            done = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True)
        except (OSError, subprocess.CalledProcessError):
            self.logger.debug("There is no git work tree here.")
            return None
        return Path(done.stdout.strip()).resolve()

    ############################
    # Publicly Exposed Methods #
    ############################

    def outside(self, path: Path) -> Path:
        """Refuse a path inside the checkout.

        Args:
            path (Path): The file to read or write.

        Returns:
            Path: The resolved path.

        Raises:
            SECheckpointRefused: When the path is inside the checkout.
        """
        self.logger.debug("Checking that the path is outside the checkout.")
        resolved = path.resolve()
        top = self._toplevel()
        if top is not None and (resolved == top or top in resolved.parents):
            self.logger.error("The path is inside the checkout.")
            raise SECheckpointRefused(f"Invalid path: {str(path)!r}. Must be outside the checkout.")
        return resolved
