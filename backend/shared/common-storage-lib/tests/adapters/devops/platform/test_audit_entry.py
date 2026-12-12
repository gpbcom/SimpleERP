from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar
from uuid import UUID

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.platform.audit_entry import AuditEntryAdapter
from common_storage_lib.tables.devops.agent.right import AgentRightTable
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from erp_models.ids.record_id import RecordId
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind


class TestAuditEntryAdapter:
    """Check the round trips of ``AuditEntryAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> AuditEntryAdapter:
        """Build the adapter under test.

        Returns:
            AuditEntryAdapter: The adapter, with the keys its model lacks.
        """
        return AuditEntryAdapter()

    def full_model(self) -> AuditEntry:
        """Build a model with every optional field set.

        Returns:
            AuditEntry: The model.
        """
        return AuditEntry(
            entry_id=RecordId(value="0190a1b2c3d47e8f9a0b1c2d3e4f5a6b"),
            at=self.AT,
            kind=AuditKind.WRITE,
            decision=AuditDecision.REFUSED,
            repository="owner/name",
            request=7,
            run_id=RecordId(value="run-1"),
            subject="feat/x",
            actor=ActorRole.MAINTAINER,
        )

    def bare_model(self) -> AuditEntry:
        """Build a model with its optional fields empty.

        Returns:
            AuditEntry: The model.
        """
        return AuditEntry(
            entry_id=RecordId(value="0190a1b2c3d47e8f9a0b1c2d3e4f5a6c"),
            at=self.LATER,
            kind=AuditKind.RUN_RECORDED,
            run_id=RecordId(value="run-2"),
        )

    def test_the_table_is_the_audit_entry_table(self) -> None:
        """Check that the adapter reads and writes the table of the audit entry."""
        assert self.adapter().table is AuditEntryTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [AuditEntryTable]
        row = rows[0]
        assert row.entry_id == UUID(hex=model.entry_id.value)
        assert row.at == model.at
        assert row.kind == model.kind.value
        assert row.decision == model.decision.value
        assert row.repository == model.repository
        assert row.request_number == model.request
        assert row.run_id == model.run_id.value if model.run_id is not None else None
        assert row.subject == model.subject
        assert row.actor == model.actor.value if model.actor is not None else None

    def test_a_full_model_survives_a_round_trip(self) -> None:
        """Check that rows built from a full model give the same model back."""
        adapter = self.adapter()
        model = self.full_model()

        assert adapter.to_model(adapter.to_rows(model)) == model

    def test_a_model_with_its_optional_fields_empty_survives_a_round_trip(self) -> None:
        """Check that rows built from a model with empty optional fields give the same model back."""
        adapter = self.adapter()
        model = self.bare_model()

        assert adapter.to_model(adapter.to_rows(model)) == model

    def test_rows_of_another_table_are_refused(self) -> None:
        """Check that ``to_model`` refuses rows of another table."""
        with pytest.raises(SEAdapterRowsError):
            self.adapter().to_model([AgentRightTable()])
