from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.outbox.value import OutboxEventValueAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.outbox.event import OutboxEventTable
from erp_models.events.envelope import EventEnvelope


class OutboxEventAdapter(TableAdapter[EventEnvelope, OutboxEventTable]):
    """The adapter of the events of the outbox, with the value rows of their payload.

    Attributes:
        values (OutboxEventValueAdapter): The adapter of the payload.

    Notes:
        - **A payload is never logged.**
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter and the adapter of the payload.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.values = OutboxEventValueAdapter()

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[OutboxEventTable]:
        """Give the table class of the event row.

        Returns:
            Type[OutboxEventTable]: The table class.
        """
        return OutboxEventTable

    def to_rows(self, model: EventEnvelope) -> List[TableBase]:
        """Give the event row, then the value rows of its payload.

        Args:
            model (EventEnvelope): The event.

        Returns:
            List[TableBase]: The rows, the event first.

        Notes:
            - The row has no sequence and no publication date: the database and the relay give them.
        """
        self.logger.info("Start giving the rows of event %s.", model.event_id.value)
        event = OutboxEventTable(
            event_id=model.event_id.value,
            event_type=model.event_type,
            company_id=model.company_id.value,
            occurred_at=model.occurred_at.instant,
        )
        rows: List[TableBase] = [event, *self.values.to_rows(model)]
        return rows

    def to_model(self, rows: List[TableBase]) -> EventEnvelope:
        """Build an event back from its event row and the value rows of its payload.

        Args:
            rows (List[TableBase]): The rows.

        Returns:
            EventEnvelope: The event.

        Raises:
            SEAdapterRowsError: If the event row is missing or a row belongs to another table.
        """
        self.logger.info("Start building an event from %d rows.", len(rows))
        return self.values.to_model(rows)
