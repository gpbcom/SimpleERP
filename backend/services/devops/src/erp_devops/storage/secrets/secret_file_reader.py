from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_devops.storage.secrets.exceptions import SESecretUnreadableError


class SecretFileReader:
    """Read one secret from a file of the secrets folder.

    Attributes:
        secrets_dir (Path): The folder that holds one file per secret.
        logger (Logger): Logger instance.

    Notes:
        - **The value is never logged or quoted**: only the key and the type of the error are.
        - A key is a plain file name: it never holds a separator, so it cannot leave the folder.
    """

    def __init__(self, secrets_dir: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the reader.

        Args:
            secrets_dir (Path): The folder that holds one file per secret.
            logger (Optional[Logger]): Logger instance.
        """
        self.secrets_dir = secrets_dir
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _refuse(self, key: str, reason: str) -> SESecretUnreadableError:
        """Log a refusal and build the exception to raise.

        Args:
            key (str): The key that was asked.
            reason (str): The reason, never the value.

        Returns:
            SESecretUnreadableError: The exception to raise.
        """
        self.logger.error("Cannot read the secret %r: %s.", key, reason)
        return SESecretUnreadableError(f"Cannot read the secret {key!r}. {reason}.")

    ############################
    # Publicly Exposed Methods #
    ############################

    def read(self, key: str) -> str:
        """Read the secret stored under a key.

        Args:
            key (str): The name of the file, in the secrets folder.

        Returns:
            str: The content of the file without its surrounding whitespace.

        Raises:
            SESecretUnreadableError: If the key is not a plain file name, or the file is missing, unreadable or empty.
        """
        self.logger.debug("Reading the secret %r.", key)
        if not key or key in (".", "..") or Path(key).name != key or "\\" in key:
            raise self._refuse(key, "The key must be a plain file name")
        try:
            value = (self.secrets_dir / key).read_text(encoding="utf-8").strip()
        except (OSError, UnicodeDecodeError) as error:
            raise self._refuse(key, f"The file is unreadable ({type(error).__name__})") from error
        if not value:
            raise self._refuse(key, "The file is empty")
        self.logger.info("Read the secret %r.", key)
        return value
