from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Dict, List, Optional

# First-party imports
from erp_devops.models.reach.reach import Reach


class TriagePrioritiser:
    """Give each USER ticket its priority from its reach.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - The order is lexicographic, on companies, then users, then votes, so that no weight between them is invented
          (TKT-8 assumption of the plan, BR-F25-14).
        - The lowest ticket number breaks a full tie, so that the same input always gives the same output.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the prioritiser.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]:
        """Rank tickets from the widest reach to the narrowest.

        Args:
            reaches (Dict[int, Reach]): The reach of each ticket, by ticket number.

        Returns:
            Dict[int, int]: The priority of each ticket, from 1 to the number of tickets, in rank order.
        """
        self.logger.debug("Ranking %d tickets.", len(reaches))
        ordered: List[int] = sorted(
            reaches,
            key=lambda number: (-reaches[number].companies, -reaches[number].users, -reaches[number].votes, number),
        )
        ranks = {number: position for position, number in enumerate(ordered, start=1)}
        self.logger.info("Ranked %d tickets.", len(ranks))
        return ranks
