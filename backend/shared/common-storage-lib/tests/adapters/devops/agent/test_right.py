from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.agent.right import AgentRightAdapter
from common_storage_lib.tables.devops.agent.right import AgentRightTable
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission


class TestAgentRightAdapter:
    """Check the round trips of ``AgentRightAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> AgentRightAdapter:
        """Build the adapter under test.

        Returns:
            AgentRightAdapter: The adapter, with the keys its model lacks.
        """
        return AgentRightAdapter()

    def full_model(self) -> DevOpsAgentRight:
        """Build a model with every optional field set.

        Returns:
            DevOpsAgentRight: The model.
        """
        return DevOpsAgentRight(
            repository="owner/name",
            permission=AgentPermission.MASKED_COPY_READ,
            granted=True,
            changed_by=ActorRole.HOSTING_ENGINEER,
            changed_at=self.AT,
        )

    def bare_model(self) -> DevOpsAgentRight:
        """Build a model with its optional fields empty.

        Returns:
            DevOpsAgentRight: The model.
        """
        return DevOpsAgentRight(
            repository="owner/other",
            permission=AgentPermission.MERGE,
            granted=False,
            changed_by=ActorRole.MAINTAINER,
            changed_at=self.LATER,
        )

    def test_the_table_is_the_agent_right_table(self) -> None:
        """Check that the adapter reads and writes the table of the agent right."""
        assert self.adapter().table is AgentRightTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [AgentRightTable]
        row = rows[0]
        assert row.repository == model.repository
        assert row.permission == model.permission.value
        assert row.granted == model.granted
        assert row.changed_by == model.changed_by.value
        assert row.changed_at == model.changed_at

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
