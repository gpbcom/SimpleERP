from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.spend.budget.budget import RequestBudgetAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.spend.budget.budget import RequestBudgetTable
from erp_models.records.spend.budget.request import RequestBudget


class TestRequestBudgetAdapter:
    """Check the round trips of ``RequestBudgetAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> RequestBudgetAdapter:
        """Build the adapter under test.

        Returns:
            RequestBudgetAdapter: The adapter, with the keys its model lacks.
        """
        return RequestBudgetAdapter()

    def full_model(self) -> RequestBudget:
        """Build a model with every optional field set.

        Returns:
            RequestBudget: The model.
        """
        return RequestBudget(request=7, amount_eur=Decimal("1500.50"), set_by="maintainer-1", set_at=self.AT)

    def bare_model(self) -> RequestBudget:
        """Build a model with its optional fields empty.

        Returns:
            RequestBudget: The model.
        """
        return RequestBudget(request=1, amount_eur=Decimal("0.01"), set_by="m", set_at=self.LATER)

    def test_the_table_is_the_request_budget_table(self) -> None:
        """Check that the adapter reads and writes the table of the request budget."""
        assert self.adapter().table is RequestBudgetTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [RequestBudgetTable]
        row = rows[0]
        assert row.request_number == model.request
        assert row.amount_eur == model.amount_eur
        assert row.set_by == model.set_by
        assert row.set_at == model.set_at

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
