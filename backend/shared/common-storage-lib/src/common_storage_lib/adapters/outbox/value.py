from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.document import DocumentAdapter
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.outbox.event import OutboxEventTable
from common_storage_lib.tables.outbox.value import OutboxEventValueTable
from erp_models.events.envelope import EventEnvelope
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.times.utc_timestamp import UtcTimestamp


class OutboxEventValueAdapter(DocumentAdapter[EventEnvelope, OutboxEventValueTable]):
    """The adapter of the payload of an event, one value row per leaf.

    Notes:
        - **A payload is never logged.**
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _row(self, parent: TableBase, path: str) -> OutboxEventValueTable:
        """Give a new value row with the event of the parent row and this path.

        Args:
            parent (TableBase): The event row.
            path (str): The path of the value.

        Returns:
            OutboxEventValueTable: The new row.

        Raises:
            SEAdapterRowsError: If the parent is not an event row.

        Notes:
            - Runs for every event: the outcome is logged by ``to_values``.
        """
        if not isinstance(parent, OutboxEventTable):
            self.logger.error("The parent of a value row is a %s, not an event row.", type(parent).__name__)
            raise SEAdapterRowsError("The parent of a value row is not an event row.")
        return OutboxEventValueTable(event_id=parent.event_id, path=path)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[OutboxEventValueTable]:
        """Give the table class of the value rows.

        Returns:
            Type[OutboxEventValueTable]: The table class.
        """
        return OutboxEventValueTable

    def to_rows(self, model: EventEnvelope) -> List[TableBase]:
        """Give the value rows of the payload of an event, and no other row.

        Args:
            model (EventEnvelope): The event.

        Returns:
            List[TableBase]: The value rows.
        """
        self.logger.info("Start giving the value rows of event %s.", model.event_id.value)
        parent = OutboxEventTable(event_id=model.event_id.value)
        rows: List[TableBase] = list(self.to_values(parent, model.payload))
        return rows

    def to_model(self, rows: List[TableBase]) -> EventEnvelope:
        """Build an event back from its event row and its value rows.

        Args:
            rows (List[TableBase]): The event row and the value rows of its payload.

        Returns:
            EventEnvelope: The event.

        Raises:
            SEAdapterRowsError: If there is no event row, more than one, or a row of another table.
        """
        self.logger.info("Start building an event from %d rows.", len(rows))
        events = [row for row in rows if isinstance(row, OutboxEventTable)]
        values = [row for row in rows if isinstance(row, OutboxEventValueTable)]
        if len(events) != 1 or len(events) + len(values) != len(rows):
            self.logger.error("Expected one event row and value rows, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one event row and value rows.")
        event = events[0]
        document = self.to_document(values)
        if not isinstance(document, dict):
            self.logger.error("The payload rows of event %s do not make an object.", event.event_id)
            raise SEAdapterRowsError("The payload rows do not make an object.")
        model = EventEnvelope(
            event_id=RecordId(value=event.event_id),
            event_type=event.event_type,
            company_id=CompanyId(value=event.company_id),
            occurred_at=UtcTimestamp(instant=event.occurred_at),
            payload=document,
        )
        self.logger.debug("Built event %s.", event.event_id)
        return model
