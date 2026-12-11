from __future__ import annotations

from tests.api.v1.helpers import a_record
from tests.api.v1.record_filer import RecordFiler
from tests.api.v1.ticket_filing import TicketFiling


class RequestStatusSeeder:
    """Seed the submissions that the request statuses are tested on.

    Attributes:
        filer (RecordFiler): The filer of the records.
    """

    def __init__(self, tickets: TicketFiling) -> None:
        """Create the seeder with the filer of the given tickets.

        Args:
            tickets (TicketFiling): The fake filing of tickets.
        """
        self.filer = RecordFiler(tickets)

    async def __call__(self, submission_id: str, ticket: int, company: str = "Acme") -> None:
        """File one submission as one ticket.

        Args:
            submission_id (str): The identifier of the submission.
            ticket (int): The number of the ticket it is filed as.
            company (str): The company that made the submission.
        """
        await self.filer.create(a_record(submission_id, company=company, ticket=ticket))
