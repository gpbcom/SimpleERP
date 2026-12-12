from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.agent.run.run import AgentRunAdapter
from common_storage_lib.tables.devops.agent.run.read import AgentRunReadTable
from common_storage_lib.tables.devops.agent.run.run import AgentRunTable
from common_storage_lib.tables.devops.agent.run.write import AgentRunWriteTable
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WorkKind, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite


class TestAgentRunAdapter:
    """Check the round trips of ``AgentRunAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> AgentRunAdapter:
        """Build the adapter under test.

        Returns:
            AgentRunAdapter: The adapter, with the keys its model lacks.
        """
        return AgentRunAdapter()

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

    def test_the_table_is_the_agent_run_table(self) -> None:
        """Check that the adapter reads and writes the table of the agent run."""
        assert self.adapter().table is AgentRunTable

    def test_to_rows_gives_the_run_row_then_its_reads_then_its_writes(self) -> None:
        """Check that the rows are the run, its reads and its writes, parents first."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [
            AgentRunTable,
            AgentRunReadTable,
            AgentRunReadTable,
            AgentRunWriteTable,
            AgentRunWriteTable,
        ]
        row = rows[0]
        assert row.run_id == model.run_id.value
        assert row.repository == model.repository
        assert row.request_number == model.request
        assert row.workflow == model.workflow
        assert row.customer_ref == model.customer_ref.value if model.customer_ref is not None else None
        assert row.started_at == model.started_at
        assert row.ended_at == model.ended_at
        assert row.turns == model.turns
        assert row.input_tokens == model.input_tokens
        assert row.output_tokens == model.output_tokens
        assert row.cost_usd == model.cost_usd
        assert row.requested_at == model.requested_at
        assert row.user_ticket_at == model.user_ticket_at
        assert row.released_at == model.released_at
        assert row.approved_first_time == model.approved_first_time
        assert row.first_candidate_passed == model.first_candidate_passed
        assert row.revision == model.revision
        assert row.candidates_rejected == model.candidates_rejected
        assert row.spec_checks_run == model.spec_checks_run
        assert row.spec_checks_passed == model.spec_checks_passed
        assert row.work_kind == model.work_kind.value if model.work_kind is not None else None
        assert [(row.run_id, row.position, row.target, row.reference, row.customer_ref) for row in rows[1:3]] == [
            ("run-1", 0, "masked-copy", "copy-9", "cust-1"),
            ("run-1", 1, "specs", "docs/specs", None),
        ]
        assert [(row.run_id, row.position, row.kind, row.reference) for row in rows[3:]] == [
            ("run-1", 0, "branch", "feat/x"),
            ("run-1", 1, "issue", "#12"),
        ]

    def test_a_run_without_reads_or_writes_gives_only_its_own_row(self) -> None:
        """Check that a run with no read and no write gives one row."""
        rows = self.adapter().to_rows(self.bare_model())

        assert [type(row) for row in rows] == [AgentRunTable]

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
