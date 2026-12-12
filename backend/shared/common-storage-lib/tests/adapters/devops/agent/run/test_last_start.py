from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.agent.run.last_start import AgentRunRequestAdapter
from common_storage_lib.tables.devops.agent.run.last_start import AgentRunRequestTable
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WorkKind, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite


class TestAgentRunRequestAdapter:
    """Check the round trips of ``AgentRunRequestAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> AgentRunRequestAdapter:
        """Build the adapter under test.

        Returns:
            AgentRunRequestAdapter: The adapter, with the keys its model lacks.
        """
        return AgentRunRequestAdapter()

    def full_model(self) -> DevOpsAgentRun:
        """Build a model with every optional field set.

        Returns:
            DevOpsAgentRun: The model.
        """
        return DevOpsAgentRun(
            run_id=RecordId(value="run-1"),
            repository="owner/name",
            request=7,
            workflow="implement",
            customer_ref=RecordId(value="cust-1"),
            started_at=self.AT,
            ended_at=self.LATER,
            turns=12,
            input_tokens=1000,
            output_tokens=500,
            cost_usd=Decimal("1.2345"),
            reads=[
                DevOpsAgentRead(
                    target=ReadTarget.MASKED_COPY, reference="copy-9", customer_ref=RecordId(value="cust-1")
                ),
                DevOpsAgentRead(target=ReadTarget.SPECS, reference="docs/specs"),
            ],
            writes=[
                DevOpsAgentWrite(kind=WriteKind.BRANCH, reference="feat/x"),
                DevOpsAgentWrite(kind=WriteKind.ISSUE, reference="#12"),
            ],
            requested_at=self.AT,
            user_ticket_at=self.AT,
            released_at=self.LATER,
            approved_first_time=True,
            first_candidate_passed=False,
            revision=False,
            candidates_rejected=2,
            spec_checks_run=5,
            spec_checks_passed=4,
            work_kind=WorkKind.FEATURE,
        )

    def bare_model(self) -> DevOpsAgentRun:
        """Build a model with its optional fields empty.

        Returns:
            DevOpsAgentRun: The model.
        """
        return DevOpsAgentRun(
            run_id=RecordId(value="run-2"),
            repository="owner/name",
            request=1,
            workflow="implement",
            started_at=self.AT,
            ended_at=self.AT,
            turns=0,
            input_tokens=0,
            output_tokens=0,
            cost_usd=Decimal("0"),
        )

    def test_the_table_is_the_agent_run_request_table(self) -> None:
        """Check that the adapter reads and writes the table of the agent run request."""
        assert self.adapter().table is AgentRunRequestTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [AgentRunRequestTable]
        row = rows[0]
        assert row.request_number == model.request
        assert row.last_started_at == model.started_at

    def test_a_run_without_optional_facts_gives_its_request_and_its_start(self) -> None:
        """Check that a run without optional facts gives its request number and its start as last start."""
        model = self.bare_model()

        row = self.adapter().to_rows(model)[0]

        assert row.request_number == model.request
        assert row.last_started_at == model.started_at

    def test_rows_of_another_table_are_refused(self) -> None:
        """Check that ``to_model`` refuses rows of another table."""
        with pytest.raises(SEAdapterRowsError):
            self.adapter().to_model([AuditEntryTable()])
