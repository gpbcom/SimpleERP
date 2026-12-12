from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.outbox.event import OutboxEventAdapter
from common_storage_lib.tables.outbox.event import OutboxEventTable
from common_storage_lib.tables.outbox.value import OutboxEventValueTable
from erp_models.events.envelope import EventEnvelope
from erp_models.ids.company_id import CompanyId


class TestOutboxEventAdapter:
    """The tests of the adapter of the events of the outbox, with the value rows of their payload."""

    @pytest.fixture
    def envelope(self) -> EventEnvelope:
        """Build an event whose payload holds an empty list, an empty object and a null.

        Returns:
            EventEnvelope: The event.
        """
        return EventEnvelope(
            event_type="customer.created",
            company_id=CompanyId(value="C-1"),
            payload={"name": "Acme", "tags": [], "meta": {}, "note": None, "lines": [{"sku": "A", "quantity": 2}]},
        )

    def test_the_adapter_serves_the_outbox_event_table(self) -> None:
        """Check that ``table`` is ``OutboxEventTable``."""
        assert OutboxEventAdapter().table is OutboxEventTable

    def test_the_first_row_is_the_event_without_a_sequence_nor_a_payload(self, envelope: EventEnvelope) -> None:
        """Check the columns of the event row, left for the database to number and for the relay to publish.

        Args:
            envelope (EventEnvelope): An event.
        """
        row = OutboxEventAdapter().to_rows(envelope)[0]
        assert isinstance(row, OutboxEventTable)
        assert (row.event_id, row.event_type, row.company_id) == (
            envelope.event_id.value,
            "customer.created",
            "C-1",
        )
        assert row.occurred_at == envelope.occurred_at.instant
        assert row.sequence is None
        assert row.published_at is None
        assert not hasattr(row, "payload")

    def test_the_rows_are_the_event_then_its_value_rows(self, envelope: EventEnvelope) -> None:
        """Check that the event row comes first and the value rows follow, with the id of the event.

        Args:
            envelope (EventEnvelope): An event.
        """
        rows = OutboxEventAdapter().to_rows(envelope)
        assert isinstance(rows[0], OutboxEventTable)
        values = rows[1:]
        assert all(isinstance(row, OutboxEventValueTable) for row in values)
        assert {row.event_id for row in values} == {envelope.event_id.value}
        assert sorted(str(row.kind) for row in values) == [
            "empty-list",
            "empty-object",
            "null",
            "number",
            "text",
            "text",
        ]

    def test_an_event_reads_back_equal_with_its_empty_list_empty_object_and_null(self, envelope: EventEnvelope) -> None:
        """Check that ``to_rows`` then ``to_model`` gives an equal event, its identifier and its date included.

        Args:
            envelope (EventEnvelope): An event.
        """
        adapter = OutboxEventAdapter()
        assert adapter.to_model(adapter.to_rows(envelope)) == envelope

    @pytest.mark.parametrize("payload", [{}, {"a": []}, {"a": {}}, {"a": None}, {"a": [[], {}, None]}])
    def test_a_payload_reads_back_equal(self, payload: Dict[str, JsonValue]) -> None:
        """Check the round trip of payloads made of the three kinds that a database cannot tell from a missing value.

        Args:
            payload (Dict[str, JsonValue]): The payload of an event.
        """
        adapter = OutboxEventAdapter()
        envelope = EventEnvelope(event_type="customer.created", company_id=CompanyId(value="C-1"), payload=payload)
        assert adapter.to_model(adapter.to_rows(envelope)) == envelope

    def test_rows_without_the_row_of_the_event_are_refused(self, envelope: EventEnvelope) -> None:
        """Check that no event is built from value rows alone, nor from no row.

        Args:
            envelope (EventEnvelope): An event.
        """
        adapter = OutboxEventAdapter()
        with pytest.raises(SEAdapterRowsError):
            adapter.to_model(adapter.to_rows(envelope)[1:])
        with pytest.raises(SEAdapterRowsError):
            adapter.to_model([])
