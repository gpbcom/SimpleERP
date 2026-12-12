from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.feedback.offer_choice import RequestOfferChoiceAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.feedback.offer_choice import RequestOfferChoiceTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice


class TestRequestOfferChoiceAdapter:
    """Check the round trips of ``RequestOfferChoiceAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> RequestOfferChoiceAdapter:
        """Build the adapter under test.

        Returns:
            RequestOfferChoiceAdapter: The adapter, with the keys its model lacks.
        """
        return RequestOfferChoiceAdapter()

    def full_model(self) -> RequestOfferChoice:
        """Build a model with every optional field set.

        Returns:
            RequestOfferChoice: The model.
        """
        return RequestOfferChoice(
            request=7, company=CompanyId(value="C-12"), choice=OfferChoice.ACCEPTED, chosen_at=self.AT
        )

    def bare_model(self) -> RequestOfferChoice:
        """Build a model with its optional fields empty.

        Returns:
            RequestOfferChoice: The model.
        """
        return RequestOfferChoice(
            request=1, company=CompanyId(value="C-1"), choice=OfferChoice.DECLINED, chosen_at=self.LATER
        )

    def test_the_table_is_the_request_offer_choice_table(self) -> None:
        """Check that the adapter reads and writes the table of the request offer choice."""
        assert self.adapter().table is RequestOfferChoiceTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [RequestOfferChoiceTable]
        row = rows[0]
        assert row.ticket_number == model.request
        assert row.company_id == model.company.value
        assert row.choice == model.choice.value
        assert row.chosen_at == model.chosen_at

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
