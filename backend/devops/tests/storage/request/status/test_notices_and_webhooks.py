from __future__ import annotations

from typing import Callable

from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.webhook.webhook import RequestWebhook


class TestRequestNoticesAndWebhooks:
    async def test_a_new_notice_is_returned_as_given(
        self, repository: RequestStatusRepository, a_notice: Callable[..., RequestNotice]
    ) -> None:
        assert await repository.create_notice(a_notice()) == a_notice()

    async def test_notices_are_filtered_by_company_and_channel_newest_first(
        self, repository: RequestStatusRepository, a_notice: Callable[..., RequestNotice]
    ) -> None:
        await repository.create_notice(a_notice(minute=0))
        await repository.create_notice(a_notice(minute=3))
        await repository.create_notice(a_notice(company="company-other", minute=4))
        await repository.create_notice(a_notice(channel=NoticeChannel.EMAIL, minute=5))
        await repository.create_notice(a_notice(minute=1))

        notices = await repository.list_notices(CompanyId(value="company-secret-1"), NoticeChannel.APP)

        assert [notice.created_at.minute for notice in notices] == [3, 1, 0]

    async def test_a_company_without_notice_gets_an_empty_list(self, repository: RequestStatusRepository) -> None:
        assert await repository.list_notices(CompanyId(value="company-secret-1"), NoticeChannel.EMAIL) == []

    async def test_a_new_webhook_is_returned_as_given(
        self, repository: RequestStatusRepository, a_webhook: Callable[..., RequestWebhook]
    ) -> None:
        assert await repository.create_webhook(a_webhook()) == a_webhook()

    async def test_webhooks_of_a_request_are_listed_oldest_first(
        self, repository: RequestStatusRepository, a_webhook: Callable[..., RequestWebhook]
    ) -> None:
        await repository.create_webhook(a_webhook(minute=2))
        await repository.create_webhook(a_webhook(request=8, minute=1))
        await repository.create_webhook(a_webhook(company="company-other", minute=0))

        webhooks = await repository.list_webhooks(7)

        assert [webhook.occurred_at.minute for webhook in webhooks] == [0, 2]

    async def test_a_request_without_webhook_gets_an_empty_list(self, repository: RequestStatusRepository) -> None:
        assert await repository.list_webhooks(7) == []
