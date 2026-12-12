from __future__ import annotations

from typing import Callable

from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.webhook.webhook import RequestWebhook


class TestRequestNoticesAndWebhooks:
    """The tests of the notices and webhooks that ``RequestStatusRepository`` stores.

    Attributes:
        COMPANY (CompanyId): The company whose notices are read.
    """

    COMPANY = CompanyId(value="company-secret-1")

    async def test_a_new_notice_is_returned_as_given(
        self, repository: RequestStatusRepository, a_notice: Callable[..., RequestNotice]
    ) -> None:
        """Check that a created notice is returned as given.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
        """
        assert await repository.create(a_notice()) == a_notice()

    async def test_notices_are_filtered_by_company_and_channel_newest_first(
        self, repository: RequestStatusRepository, a_notice: Callable[..., RequestNotice]
    ) -> None:
        """Check that the notices of a company and a channel are listed newest first and counted, others left out.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
        """
        await repository.create(a_notice(minute=0))
        await repository.create(a_notice(minute=3))
        await repository.create(a_notice(company="company-other", minute=4))
        await repository.create(a_notice(channel=NoticeChannel.EMAIL, minute=5))
        await repository.create(a_notice(minute=1))

        notices = await repository.list(
            record=RequestStatusRecord.NOTICE, company=self.COMPANY, channel=NoticeChannel.APP, offset=0, limit=50
        )

        assert [notice.created_at.minute for notice in notices] == [3, 1, 0]
        assert (
            await repository.read(
                record=RequestStatusRecord.NOTICE_COUNT, company=self.COMPANY, channel=NoticeChannel.APP
            )
            == 3
        )

    async def test_notices_are_paged(
        self, repository: RequestStatusRepository, a_notice: Callable[..., RequestNotice]
    ) -> None:
        """Check that notices are listed page by page while the count stays whole.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
        """
        await repository.create([a_notice(minute=minute) for minute in range(5)])

        first = await repository.list(
            record=RequestStatusRecord.NOTICE, company=self.COMPANY, channel=NoticeChannel.APP, offset=0, limit=2
        )
        last = await repository.list(
            record=RequestStatusRecord.NOTICE, company=self.COMPANY, channel=NoticeChannel.APP, offset=4, limit=2
        )

        assert [notice.created_at.minute for notice in first] == [4, 3]
        assert [notice.created_at.minute for notice in last] == [0]
        assert (
            await repository.read(
                record=RequestStatusRecord.NOTICE_COUNT, company=self.COMPANY, channel=NoticeChannel.APP
            )
            == 5
        )

    async def test_many_notices_are_returned_as_given_in_one_call(
        self, repository: RequestStatusRepository, a_notice: Callable[..., RequestNotice]
    ) -> None:
        """Check that creating several notices at once returns them as given.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
        """
        notices = [a_notice(minute=0), a_notice(channel=NoticeChannel.EMAIL, minute=1)]

        assert await repository.create(notices) == notices

    async def test_a_company_without_notice_gets_an_empty_list_and_a_count_of_zero(
        self, repository: RequestStatusRepository
    ) -> None:
        """Check that a company without a notice on a channel gets an empty list and a count of zero.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        assert (
            await repository.list(
                record=RequestStatusRecord.NOTICE, company=self.COMPANY, channel=NoticeChannel.EMAIL, offset=0, limit=50
            )
            == []
        )
        assert (
            await repository.read(
                record=RequestStatusRecord.NOTICE_COUNT, company=self.COMPANY, channel=NoticeChannel.EMAIL
            )
            == 0
        )

    async def test_the_offer_of_a_request_is_the_newest_notice_of_the_app_with_that_kind(
        self, repository: RequestStatusRepository, a_notice: Callable[..., RequestNotice]
    ) -> None:
        """Check that the offer of a request is its newest app notice of the offer kind.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
        """
        await repository.create(a_notice(kind=NoticeKind.FACTORY_OFFER, minute=0, text="Older offer."))
        newest = await repository.create(a_notice(kind=NoticeKind.FACTORY_OFFER, minute=2, text="Newer offer."))
        await repository.create(a_notice(kind=NoticeKind.FACTORY_OFFER, channel=NoticeChannel.EMAIL, minute=3))
        await repository.create(a_notice(minute=4))

        assert await repository.read(record=RequestStatusRecord.OFFER_NOTICE, request=7, company=self.COMPANY) == newest

    async def test_a_request_without_offer_reads_as_none(self, repository: RequestStatusRepository) -> None:
        """Check that a request without an offer reads as ``None``.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        assert await repository.read(record=RequestStatusRecord.OFFER_NOTICE, request=7, company=self.COMPANY) is None

    async def test_a_new_webhook_is_returned_as_given(
        self, repository: RequestStatusRepository, a_webhook: Callable[..., RequestWebhook]
    ) -> None:
        """Check that a created webhook is returned as given.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_webhook (Callable[..., RequestWebhook]): The builder of request webhooks.
        """
        assert await repository.create(a_webhook()) == a_webhook()

    async def test_many_webhooks_are_returned_as_given_in_one_call(
        self, repository: RequestStatusRepository, a_webhook: Callable[..., RequestWebhook]
    ) -> None:
        """Check that creating several webhooks at once returns them as given.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_webhook (Callable[..., RequestWebhook]): The builder of request webhooks.
        """
        webhooks = [a_webhook(minute=0), a_webhook(company="company-other", minute=1)]

        assert await repository.create(webhooks) == webhooks

    async def test_webhooks_of_a_request_are_listed_oldest_first(
        self, repository: RequestStatusRepository, a_webhook: Callable[..., RequestWebhook]
    ) -> None:
        """Check that the webhooks of a request are listed oldest first, those of other requests left out.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_webhook (Callable[..., RequestWebhook]): The builder of request webhooks.
        """
        await repository.create(a_webhook(minute=2))
        await repository.create(a_webhook(request=8, minute=1))
        await repository.create(a_webhook(company="company-other", minute=0))

        webhooks = await repository.list(record=RequestStatusRecord.WEBHOOK, request=7)

        assert [webhook.occurred_at.minute for webhook in webhooks] == [0, 2]

    async def test_a_request_without_webhook_gets_an_empty_list(self, repository: RequestStatusRepository) -> None:
        """Check that a request without a webhook lists none.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        assert await repository.list(record=RequestStatusRecord.WEBHOOK, request=7) == []
