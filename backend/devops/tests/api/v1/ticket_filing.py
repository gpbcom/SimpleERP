from __future__ import annotations

from typing import Optional, Protocol


class TicketFiling(Protocol):
    """The ``tickets`` fixture of the tests: it adds a ticket and its submission with the owner user."""

    async def file(
        self,
        number: Optional[int],
        company: str,
        reporter: str,
        submission_id: str,
        route: str,
        kind: str,
        feature: Optional[int],
    ) -> None:
        """Add one ticket and its submission with the owner user.

        Args:
            number (Optional[int]): The number of the ticket.
            company (str): The company of the submission.
            reporter (str): The user who reported the ticket.
            submission_id (str): The identifier of the submission.
            route (str): The route of the submission.
            kind (str): The kind of the submission.
            feature (Optional[int]): The number of the feature the ticket is for.
        """
        ...
