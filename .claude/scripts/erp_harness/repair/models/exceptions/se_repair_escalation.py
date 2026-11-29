from __future__ import annotations

# Standard library imports
from typing import Dict


class SERepairEscalation(Exception):
    """Raised when a command sends the work to the maintainer, with the blocker already written.

    Attributes:
        blocker (Dict[str, object]): The blocker written for the maintainer.
    """

    def __init__(self, blocker: Dict[str, object]) -> None:
        """Keep the blocker that was written for the maintainer.

        Args:
            blocker (Dict[str, object]): The blocker.
        """
        super().__init__(str(blocker["reason"]))
        self.blocker = blocker
