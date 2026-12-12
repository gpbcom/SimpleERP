from __future__ import annotations

import logging
from typing import Callable

import pytest

from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook
from tests.service.request.status.logs.log_reader import LogReader


class TestRequestStatusRepositoryLogs:
    """The tests of the log lines that ``RequestStatusRepository`` writes.

    Attributes:
        MODULE (str): The module whose logger writes the lines.
    """

    MODULE = "erp_devops.storage.request.status"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        """Build a reader of the logs captured at the ``DEBUG`` level.

        Args:
            caplog (pytest.LogCaptureFixture): The captured logs of the test.

        Returns:
            LogReader: The reader of the captured logs.
        """
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize(
        ("operation", "function"),
        [
            ("create", "create"),
            ("create-notice", "create"),
            ("create-notices", "create"),
            ("create-webhook", "create"),
            ("create-webhooks", "create"),
            ("create-comment", "create"),
            ("create-rating", "create"),
            ("create-offer-choice", "create"),
            ("read", "read"),
            ("read-for-update", "read"),
            ("read-declined-count", "read"),
            ("read-company-counts", "read"),
            ("read-notice-count", "read"),
            ("read-offer-notice", "read"),
            ("read-rating", "read"),
            ("read-offer-choice", "read"),
            ("update", "update"),
            ("delete", "delete"),
            ("list", "list"),
            ("list-planned", "list"),
            ("list-declined", "list"),
            ("list-company-items", "list"),
            ("list-notices", "list"),
            ("list-webhooks", "list"),
            ("list-comments", "list"),
        ],
    )
    async def test_every_public_method_starts_with_an_info_line(
        self,
        repository: RequestStatusRepository,
        a_status: Callable[..., RequestStatus],
        a_notice: Callable[..., RequestNotice],
        a_webhook: Callable[..., RequestWebhook],
        a_comment: Callable[..., RequestComment],
        a_rating: Callable[..., RequestRating],
        an_offer_choice: Callable[..., RequestOfferChoice],
        reader: LogReader,
        operation: str,
        function: str,
    ) -> None:
        """Check that each public method and option form writes an ``INFO`` start line first.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
            a_webhook (Callable[..., RequestWebhook]): The builder of request webhooks.
            a_comment (Callable[..., RequestComment]): The builder of request comments.
            a_rating (Callable[..., RequestRating]): The builder of request ratings.
            an_offer_choice (Callable[..., RequestOfferChoice]): The builder of request offer choices.
            reader (LogReader): The reader of the captured logs.
            operation (str): The form of the operation called.
            function (str): The public method that must log the start line.
        """
        company = CompanyId(value="company-secret-1")
        query = ListingQuery(company=company)
        record = RequestStatusRecord
        reader.caplog.clear()

        match operation:
            case "create":
                await repository.create(a_status())
            case "create-notice":
                await repository.create(a_notice())
            case "create-notices":
                await repository.create([a_notice()])
            case "create-webhook":
                await repository.create(a_webhook())
            case "create-webhooks":
                await repository.create([a_webhook()])
            case "create-comment":
                await repository.create(a_comment())
            case "create-rating":
                await repository.create(a_rating())
            case "create-offer-choice":
                await repository.create(an_offer_choice())
            case "read":
                await repository.read(7)
            case "read-for-update":
                async with repository.database.transaction():
                    await repository.read(7, for_update=True)
            case "read-declined-count":
                await repository.read(record=record.DECLINED_COUNT)
            case "read-company-counts":
                await repository.read(record=record.COMPANY_COUNTS, listing=query)
            case "read-notice-count":
                await repository.read(record=record.NOTICE_COUNT, company=company, channel=NoticeChannel.APP)
            case "read-offer-notice":
                await repository.read(record=record.OFFER_NOTICE, request=7, company=company)
            case "read-rating":
                await repository.read(record=record.RATING, request=7, company=company)
            case "read-offer-choice":
                await repository.read(record=record.OFFER_CHOICE, request=7, company=company)
            case "update":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.update(7, NoPayload())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.delete(7)
            case "list":
                await repository.list(7)
            case "list-planned":
                await repository.list(record=record.PLANNED, release="1.0.0", after=0, limit=10)
            case "list-declined":
                await repository.list(record=record.DECLINED, offset=0, limit=10)
            case "list-company-items":
                await repository.list(record=record.COMPANY_ITEM, listing=query)
            case "list-notices":
                await repository.list(
                    record=record.NOTICE, company=company, channel=NoticeChannel.APP, offset=0, limit=10
                )
            case "list-webhooks":
                await repository.list(record=record.WEBHOOK, request=7)
            case "list-comments":
                await repository.list(record=record.COMMENT, request=7, company=company)

        assert reader.starts(self.MODULE, function)

    async def test_no_message_holds_a_company_a_reporter_or_a_comment(
        self,
        repository: RequestStatusRepository,
        a_notice: Callable[..., RequestNotice],
        a_comment: Callable[..., RequestComment],
        reader: LogReader,
    ) -> None:
        """Check that no log message holds a company, a reporter, a reason or a comment.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
            a_comment (Callable[..., RequestComment]): The builder of request comments.
            reader (LogReader): The reader of the captured logs.
        """
        company = CompanyId(value="company-secret-1")
        await repository.create(a_notice())
        await repository.create(a_comment())
        await repository.list(
            record=RequestStatusRecord.NOTICE, company=company, channel=NoticeChannel.APP, offset=0, limit=50
        )
        await repository.list(record=RequestStatusRecord.COMMENT, request=7, company=company)
        await repository.list(record=RequestStatusRecord.COMPANY_ITEM, listing=ListingQuery(company=company))

        everything = reader.everything()
        for private in ("company-secret-1", "reporter-secret-1", "reason-secret-1", "Any news?"):
            assert private not in everything
