from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.notice.notice import RequestNoticeAdapter
from common_storage_lib.tables.devops.platform.audit_entry import AuditEntryTable
from common_storage_lib.tables.devops.request.notice.notice import RequestNoticeTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice


class TestRequestNoticeAdapter:
    """Check the round trips of ``RequestNoticeAdapter``.

    Attributes:
        AT (ClassVar[datetime]): A fixed time.
        LATER (ClassVar[datetime]): A fixed time after ``AT``.
    """

    AT: ClassVar[datetime] = datetime(2026, 5, 4, 10, 30, tzinfo=UTC)
    LATER: ClassVar[datetime] = datetime(2026, 5, 6, 8, 15, tzinfo=UTC)

    def adapter(self) -> RequestNoticeAdapter:
        """Build the adapter under test.

        Returns:
            RequestNoticeAdapter: The adapter, with the keys its model lacks.
        """
        return RequestNoticeAdapter()

    def full_model(self) -> RequestNotice:
        """Build a model with every optional field set.

        Returns:
            RequestNotice: The model.
        """
        return RequestNotice(
            request=7,
            company=CompanyId(value="C-12"),
            reporter="alice",
            channel=NoticeChannel.APP,
            kind=NoticeKind.FACTORY_OFFER,
            status=RequestState.PLANNED,
            release="1.2.3",
            reason="It fits the roadmap.",
            text="We plan it.",
            ai_disclosed=False,
            factory_link="https://factory.example/offers/7",
            created_at=self.AT,
        )

    def bare_model(self) -> RequestNotice:
        """Build a model with its optional fields empty.

        Returns:
            RequestNotice: The model.
        """
        return RequestNotice(
            request=1,
            company=CompanyId(value="C-1"),
            channel=NoticeChannel.EMAIL,
            kind=NoticeKind.STATUS_CHANGED,
            status=RequestState.RECEIVED,
            text="We received it.",
            created_at=self.LATER,
        )

    def test_the_table_is_the_request_notice_table(self) -> None:
        """Check that the adapter reads and writes the table of the request notice."""
        assert self.adapter().table is RequestNoticeTable

    def test_to_rows_gives_the_columns_the_repository_writes(self) -> None:
        """Check that the row holds the column values the T1.53 repository writes."""
        model = self.full_model()

        rows = self.adapter().to_rows(model)

        assert [type(row) for row in rows] == [RequestNoticeTable]
        row = rows[0]
        assert row.ticket_number == model.request
        assert row.company_id == model.company.value
        assert row.reporter == model.reporter
        assert row.channel == model.channel.value
        assert row.kind == model.kind.value
        assert row.status == model.status.value
        assert row.release == model.release
        assert row.reason == model.reason
        assert row.text == model.text
        assert row.ai_disclosed == model.ai_disclosed
        assert row.factory_link == model.factory_link
        assert row.created_at == model.created_at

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
