from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.outbox.event import OutboxEventAdapter
from common_storage_lib.adapters.outbox.value import OutboxEventValueAdapter
from common_storage_lib.tables.outbox.event import OutboxEventTable
from common_storage_lib.tables.outbox.value import OutboxEventValueTable
from erp_models.events.envelope import EventEnvelope
from erp_models.ids.company_id import CompanyId


class TestOutboxEventValueAdapter:
    """The tests of the adapter of the payload of an event, one value row per leaf."""

    def test_the_adapter_serves_the_outbox_event_value_table(self) -> None:
        """Check that ``table`` is ``OutboxEventValueTable``."""
        assert OutboxEventValueAdapter().table is OutboxEventValueTable

    def test_an_empty_payload_is_one_empty_object_row_at_the_root(self) -> None:
        """Check that the payload ``{}`` gives one row, of kind ``empty-object``, at the path ``""``."""
        envelope = EventEnvelope(event_type="customer.created", company_id=CompanyId(value="C-1"), payload={})
        rows = OutboxEventValueAdapter().to_rows(envelope)
        assert all(isinstance(row, OutboxEventValueTable) for row in rows)
        assert [(row.event_id, row.path, str(row.kind)) for row in rows] == [
            (envelope.event_id.value, "", "empty-object")
        ]

    def test_it_gives_the_value_rows_of_the_payload_and_no_other_row(self) -> None:
        """Check the path and the kind of each row, with list indexes written ``[n]``."""
        envelope = EventEnvelope(
            event_type="customer.created",
            company_id=CompanyId(value="C-1"),
            payload={"lines": [{"sku": "A", "quantity": 2}], "tags": [], "note": None, "paid": True},
        )
        rows = OutboxEventValueAdapter().to_rows(envelope)
        assert sorted((row.path, str(row.kind)) for row in rows) == [
            ("/lines/[0]/quantity", "number"),
            ("/lines/[0]/sku", "text"),
            ("/note", "null"),
            ("/paid", "boolean"),
            ("/tags", "empty-list"),
        ]

    def test_the_event_has_only_its_payload_filled_from_the_event_row_and_the_values(self) -> None:
        """Check that the event built from its row and the value rows is the event."""
        envelope = EventEnvelope(
            event_type="customer.created", company_id=CompanyId(value="C-1"), payload={"a": [], "b": {}}
        )
        row = OutboxEventAdapter().to_rows(envelope)[0]
        adapter = OutboxEventValueAdapter()
        assert adapter.to_model([row, *adapter.to_rows(envelope)]) == envelope
        assert isinstance(row, OutboxEventTable)

    @pytest.mark.parametrize(
        "document",
        [{}, {"a": []}, {"a": {}}, {"a": None}, {"a": [[], {}, None]}, {"a": [1, {"b": "x", "c": [2.5, True]}]}],
    )
    def test_a_document_reads_back_equal_whatever_the_order_of_its_rows(self, document: Dict[str, JsonValue]) -> None:
        """Check that ``to_values`` then ``to_document`` gives the document back, for rows in the reverse order too.

        Args:
            document (Dict[str, JsonValue]): The payload of an event.
        """
        adapter = OutboxEventValueAdapter()
        parent = OutboxEventTable(event_id="evt-1")
        rows = adapter.to_values(parent, document)
        assert {row.event_id for row in rows} == {"evt-1"}
        assert adapter.to_document(rows) == document
        assert adapter.to_document(list(reversed(rows))) == document
