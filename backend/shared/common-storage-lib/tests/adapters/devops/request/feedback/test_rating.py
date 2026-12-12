from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.feedback.rating import RequestRatingAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.feedback.rating import RequestRatingTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.rating import RequestRating


class TestRequestRatingAdapter:
    """Check the round trips of ``RequestRatingAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> RequestRatingAdapter:
        """Build the adapter under test.

        Returns:
            RequestRatingAdapter: The adapter, with the keys its model lacks.
        """
        return RequestRatingAdapter()

    def full_model(self) -> RequestRating:
        """Build a model with every optional field set.

        Returns:
            RequestRating: The model.
        """
        return RequestRating(request=7, company=CompanyId(value="C-12"), rating=5, rated_at=self.AT)

    def bare_model(self) -> RequestRating:
        """Build a model with its optional fields empty.

        Returns:
            RequestRating: The model.
        """
        return RequestRating(request=1, company=CompanyId(value="C-1"), rating=1, rated_at=self.LATER)

    def test_the_table_is_the_request_rating_table(self) -> None:
        """Check that the adapter reads and writes the table of the request rating."""
        assert self.adapter().table is RequestRatingTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [RequestRatingTable]
        row = rows[0]
        assert row.ticket_number == model.request
        assert row.company_id == model.company.value
        assert row.rating == model.rating
        assert row.rated_at == model.rated_at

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
