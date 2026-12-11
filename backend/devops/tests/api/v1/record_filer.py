from __future__ import annotations

from erp_models.records.request.intake.record import IntakeRecord
from tests.api.v1.ticket_filing import TicketFiling


class RecordFiler:
    """Store the intake records of a test through the ``tickets`` fixture, as the former repository did."""

    def __init__(self, tickets: TicketFiling) -> None:
        """Keep the filing of the tickets that the records go through.

        Args:
            tickets (TicketFiling): The filing of the tickets of the test database.
        """
        self.tickets = tickets

    async def create(self, record: IntakeRecord) -> None:
        """Store one intake record by filing its ticket with the fields of its submission.

        Args:
            record (IntakeRecord): The record to store.
        """
        submission = record.submission
        await self.tickets.file(
            number=record.ticket_number,
            company=submission.request.company,
            reporter=submission.request.reporter,
            submission_id=submission.submission_id,
            route=record.route,
            kind=submission.request.kind,
            feature=record.feature_number,
            text=submission.request.text,
            examples=list(submission.examples),
            security=submission.security,
            advisory_id=record.advisory_id,
            filed=record.filed,
        )
