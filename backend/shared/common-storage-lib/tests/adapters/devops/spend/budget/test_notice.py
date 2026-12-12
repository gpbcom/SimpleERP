from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.spend.budget.notice import BudgetNoticeAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.spend.budget.notice import BudgetNoticeTable
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice


class TestBudgetNoticeAdapter:
    """Check the round trips of ``BudgetNoticeAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> BudgetNoticeAdapter:
        """Build the adapter under test.

        Returns:
            BudgetNoticeAdapter: The adapter, with the keys its model lacks.
        """
        return BudgetNoticeAdapter()

    def full_model(self) -> BudgetNotice:
        """Build a model with every optional field set.

        Returns:
            BudgetNotice: The model.
        """
        return BudgetNotice(
            request=7,
            notice_kind=BudgetNoticeKind.WARNING,
            threshold_pct=80,
            spent_eur=Decimal("1200.00"),
            amount_eur=Decimal("1500.00"),
            raised_at=self.AT,
            recipients="maintainers",
        )

    def bare_model(self) -> BudgetNotice:
        """Build a model with its optional fields empty.

        Returns:
            BudgetNotice: The model.
        """
        return BudgetNotice(
            request=1,
            notice_kind=BudgetNoticeKind.REACHED,
            threshold_pct=100,
            spent_eur=Decimal("10.00"),
            amount_eur=Decimal("10.00"),
            raised_at=self.LATER,
        )

    def test_the_table_is_the_budget_notice_table(self) -> None:
        """Check that the adapter reads and writes the table of the budget notice."""
        assert self.adapter().table is BudgetNoticeTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [BudgetNoticeTable]
        row = rows[0]
        assert row.request_number == model.request
        assert row.kind == model.notice_kind.value
        assert row.threshold_pct == model.threshold_pct
        assert row.spent_eur == model.spent_eur
        assert row.amount_eur == model.amount_eur
        assert row.raised_at == model.raised_at
        assert row.recipients == model.recipients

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
