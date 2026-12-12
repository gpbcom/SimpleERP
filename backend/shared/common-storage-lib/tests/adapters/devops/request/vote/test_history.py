from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.vote.history import RequestVoteHistoryAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.vote.history import RequestVoteHistoryTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote


class TestRequestVoteHistoryAdapter:
    """Check the round trips of ``RequestVoteHistoryAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> RequestVoteHistoryAdapter:
        """Build the adapter under test.

        Returns:
            RequestVoteHistoryAdapter: The adapter, with the keys its model lacks.
        """
        return RequestVoteHistoryAdapter()

    def full_model(self) -> RequestVote:
        """Build a model with every optional field set.

        Returns:
            RequestVote: The model.
        """
        return RequestVote(request=7, company=CompanyId(value="C-12"), voted_at=self.AT, state=VoteState.WITHDRAWN)

    def bare_model(self) -> RequestVote:
        """Build a model with its optional fields empty.

        Returns:
            RequestVote: The model.
        """
        return RequestVote(request=1, company=CompanyId(value="C-1"), voted_at=self.LATER)

    def test_the_table_is_the_request_vote_history_table(self) -> None:
        """Check that the adapter reads and writes the table of the request vote history."""
        assert self.adapter().table is RequestVoteHistoryTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [RequestVoteHistoryTable]
        row = rows[0]
        assert row.ticket_number == model.request
        assert row.company_id == model.company.value
        assert row.state == model.state.value
        assert row.voted_at == model.voted_at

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
