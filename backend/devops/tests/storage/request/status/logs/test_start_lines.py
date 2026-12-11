from __future__ import annotations

import logging
from typing import Callable

import pytest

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
        "operation",
        [
            "create",
            "read",
            "read_for_update",
            "update",
            "delete",
            "list",
            "list_planned",
            "list_declined",
            "read_declined_count",
            "list_company_items",
            "read_company_counts",
            "create_notice",
            "create_notices",
            "list_notices",
            "read_notice_count",
            "read_offer_notice",
            "create_webhook",
            "create_webhooks",
            "list_webhooks",
            "create_comment",
            "list_comments",
            "create_rating",
            "read_rating",
            "create_offer_choice",
            "read_offer_choice",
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
    ) -> None:
        """Check that each public method of the repository writes an ``INFO`` start line, even when it is refused.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
            a_webhook (Callable[..., RequestWebhook]): The builder of request webhooks.
            a_comment (Callable[..., RequestComment]): The builder of request comments.
            a_rating (Callable[..., RequestRating]): The builder of request ratings.
            an_offer_choice (Callable[..., RequestOfferChoice]): The builder of request offer choices.
            reader (LogReader): The reader of the captured logs.
            operation (str): The operation called.
        """
        company = CompanyId(value="company-secret-1")
        query = ListingQuery(company=company)
        reader.caplog.clear()

        match operation:
            case "create":
                await repository.create(a_status())
            case "read":
                await repository.read(7)
            case "read_for_update":
                async with repository.database.transaction():
                    await repository.read_for_update(7)
            case "update":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.update(7, NoPayload())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.delete(7)
            case "list":
                await repository.list(7)
            case "list_planned":
                await repository.list_planned("1.0.0", 0, 10)
            case "list_declined":
                await repository.list_declined(0, 10)
            case "read_declined_count":
                await repository.read_declined_count()
            case "list_company_items":
                await repository.list_company_items(query)
            case "read_company_counts":
                await repository.read_company_counts(query)
            case "create_notice":
                await repository.create_notice(a_notice())
            case "create_notices":
                await repository.create_notices([a_notice()])
            case "list_notices":
                await repository.list_notices(company, NoticeChannel.APP, 0, 10)
            case "read_notice_count":
                await repository.read_notice_count(company, NoticeChannel.APP)
            case "read_offer_notice":
                await repository.read_offer_notice(7, company)
            case "create_webhook":
                await repository.create_webhook(a_webhook())
            case "create_webhooks":
                await repository.create_webhooks([a_webhook()])
            case "list_webhooks":
                await repository.list_webhooks(7)
            case "create_comment":
                await repository.create_comment(a_comment())
            case "list_comments":
                await repository.list_comments(7, company)
            case "create_rating":
                await repository.create_rating(a_rating())
            case "read_rating":
                await repository.read_rating(7, company)
            case "create_offer_choice":
                await repository.create_offer_choice(an_offer_choice())
            case "read_offer_choice":
                await repository.read_offer_choice(7, company)

        assert reader.starts(self.MODULE, operation)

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
        await repository.create_notice(a_notice())
        await repository.create_comment(a_comment())
        await repository.list_notices(company, NoticeChannel.APP, 0, 50)
        await repository.list_comments(7, company)
        await repository.list_company_items(ListingQuery(company=company))

        everything = reader.everything()
        for private in ("company-secret-1", "reporter-secret-1", "reason-secret-1", "Any news?"):
            assert private not in everything
