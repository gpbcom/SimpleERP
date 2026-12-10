from __future__ import annotations

import logging
from typing import Callable

import pytest

from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook
from tests.service.request.status.logs.log_reader import LogReader


class TestRequestStatusRepositoryLogs:
    MODULE = "erp_devops.storage.request.status"

    @pytest.fixture
    def reader(self, caplog: pytest.LogCaptureFixture) -> LogReader:
        caplog.set_level(logging.DEBUG)
        return LogReader(caplog)

    @pytest.mark.parametrize(
        "operation",
        [
            "create",
            "read",
            "update",
            "delete",
            "list",
            "list_latest",
            "create_notice",
            "list_notices",
            "create_webhook",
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
        customer_repository: RequestStatusRepository,
        a_status: Callable[..., RequestStatus],
        a_notice: Callable[..., RequestNotice],
        a_webhook: Callable[..., RequestWebhook],
        a_comment: Callable[..., RequestComment],
        a_rating: Callable[..., RequestRating],
        an_offer_choice: Callable[..., RequestOfferChoice],
        reader: LogReader,
        operation: str,
    ) -> None:
        repository = customer_repository
        company = CompanyId(value="company-secret-1")
        reader.caplog.clear()

        match operation:
            case "create":
                await repository.create(a_status())
            case "read":
                await repository.read(7)
            case "update":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.update(7, NoPayload())
            case "delete":
                with pytest.raises(SEOperationNotSupportedError):
                    await repository.delete(7)
            case "list":
                await repository.list(7)
            case "list_latest":
                await repository.list_latest()
            case "create_notice":
                await repository.create_notice(a_notice())
            case "list_notices":
                await repository.list_notices(company, NoticeChannel.APP)
            case "create_webhook":
                await repository.create_webhook(a_webhook())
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
        customer_repository: RequestStatusRepository,
        a_notice: Callable[..., RequestNotice],
        a_comment: Callable[..., RequestComment],
        reader: LogReader,
    ) -> None:
        company = CompanyId(value="company-secret-1")
        await customer_repository.create_notice(a_notice())
        await customer_repository.create_comment(a_comment())
        await customer_repository.list_notices(company, NoticeChannel.APP)
        await customer_repository.list_comments(7, company)

        everything = reader.everything()
        for private in ("company-secret-1", "reporter-secret-1", "reason-secret-1", "Any news?"):
            assert private not in everything
