from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional


class BaseRunnable:
    """The common parent of ``Runnable`` and ``AsyncRunnable``, which holds their logger.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - It is the closed service's own base (D388, D578), never the AGPL shared one.
        - It exists so that the two runnable kinds, which share the names ``initialize``, ``run``, ``close`` and
          ``execute``, share a base class (D576).
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the runnable.

        Args:
            logger (Optional[Logger]): Logger to use, or one named after this module when it is ``None``.
        """
        self.logger = logger if logger else getLogger(__name__)
