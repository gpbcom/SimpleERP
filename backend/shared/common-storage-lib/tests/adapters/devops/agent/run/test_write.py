from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.agent.run.write import AgentRunWriteAdapter
from common_storage_lib.tables.devops.agent.run.write import AgentRunWriteTable
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import WriteKind
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite


class TestAgentRunWriteAdapter:
    """Check the round trips of ``AgentRunWriteAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> AgentRunWriteAdapter:
        """Build the adapter under test.

        Returns:
            AgentRunWriteAdapter: The adapter, with the keys its model lacks.
        """
        return AgentRunWriteAdapter(run_id=RecordId(value="run-1"), position=2)

    def full_model(self) -> DevOpsAgentWrite:
        """Build a model with every optional field set.

        Returns:
            DevOpsAgentWrite: The model.
        """
        return DevOpsAgentWrite(kind=WriteKind.PULL_REQUEST, reference="owner/name#12")

    def bare_model(self) -> DevOpsAgentWrite:
        """Build a model with its optional fields empty.

        Returns:
            DevOpsAgentWrite: The model.
        """
        return DevOpsAgentWrite(kind=WriteKind.BRANCH, reference="feat/x")

    def test_the_table_is_the_agent_run_write_table(self) -> None:
        """Check that the adapter reads and writes the table of the agent run write."""
        assert self.adapter().table is AgentRunWriteTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [AgentRunWriteTable]
        row = rows[0]
        assert row.run_id == "run-1"
        assert row.position == 2
        assert row.kind == model.kind.value
        assert row.reference == model.reference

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
            self.adapter().to_model([AuditEntryTable()])
