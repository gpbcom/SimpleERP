from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.ticket.history import UserTicketHistoryAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.ticket.history import UserTicketHistoryTable
from erp_models.records.request.enums import RequestState
from erp_models.records.request.status import RequestStatus


class TestUserTicketHistoryAdapter:
    """Check the round trips of ``UserTicketHistoryAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> UserTicketHistoryAdapter:
        """Build the adapter under test.

        Returns:
            UserTicketHistoryAdapter: The adapter, with the keys its model lacks.
        """
        return UserTicketHistoryAdapter()

    def full_model(self) -> RequestStatus:
        """Build a model with every optional field set.

        Returns:
            RequestStatus: The model.
        """
        return RequestStatus(
            request=7,
            status=RequestState.PLANNED,
            release="1.2.3",
            reason="It fits the roadmap.",
            title="Export the orders",
            changed_at=self.AT,
        )

    def bare_model(self) -> RequestStatus:
        """Build a model with its optional fields empty.

        Returns:
            RequestStatus: The model.
        """
        return RequestStatus(request=1, status=RequestState.RECEIVED, changed_at=self.LATER)

    def test_the_table_is_the_user_ticket_history_table(self) -> None:
        """Check that the adapter reads and writes the table of the user ticket history."""
        assert self.adapter().table is UserTicketHistoryTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [UserTicketHistoryTable]
        row = rows[0]
        assert row.ticket_number == model.request
        assert row.status == model.status.value
        assert row.release == model.release
        assert row.reason == model.reason
        assert row.title == model.title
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
