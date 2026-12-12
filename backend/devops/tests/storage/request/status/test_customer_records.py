from __future__ import annotations

from typing import Callable

from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.rating import RequestRating


class TestCustomerRecords:
    """The tests of the comments, ratings and offer choices that ``RequestStatusRepository`` stores."""

    async def test_a_comment_is_stored_and_listed(
        self, repository: RequestStatusRepository, a_comment: Callable[..., RequestComment]
    ) -> None:
        """Check that a created comment is returned as given and is listed for its company and request.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_comment (Callable[..., RequestComment]): The builder of request comments.
        """
        comment = a_comment()

        created = await repository.create(comment)

        assert created == comment
        assert await repository.list(
            record=RequestStatusRecord.COMMENT, request=7, company=CompanyId(value="company-secret-1")
        ) == [comment]

    async def test_comments_are_listed_oldest_first(
        self, repository: RequestStatusRepository, a_comment: Callable[..., RequestComment]
    ) -> None:
        """Check that the comments are listed oldest first, whatever the order they were created in.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_comment (Callable[..., RequestComment]): The builder of request comments.
        """
        first = a_comment(minute=0, text="First.")
        second = a_comment(minute=1, text="Second.")
        await repository.create(second)
        await repository.create(first)

        assert await repository.list(
            record=RequestStatusRecord.COMMENT, request=7, company=CompanyId(value="company-secret-1")
        ) == [first, second]

    async def test_only_the_comments_of_that_company_on_that_request_are_listed(
        self, repository: RequestStatusRepository, a_comment: Callable[..., RequestComment]
    ) -> None:
        """Check that only the comments of the company on that request are listed.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_comment (Callable[..., RequestComment]): The builder of request comments.
        """
        mine = a_comment()
        await repository.create(mine)
        await repository.create(a_comment(company="company-secret-2"))
        await repository.create(a_comment(request=8))

        assert await repository.list(
            record=RequestStatusRecord.COMMENT, request=7, company=CompanyId(value="company-secret-1")
        ) == [mine]

    async def test_no_comment_gives_an_empty_list(self, repository: RequestStatusRepository) -> None:
        """Check that a request without a comment lists none.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        assert (
            await repository.list(
                record=RequestStatusRecord.COMMENT, request=7, company=CompanyId(value="company-secret-1")
            )
            == []
        )

    async def test_the_last_rating_of_a_company_is_the_one_read(
        self, repository: RequestStatusRepository, a_rating: Callable[..., RequestRating]
    ) -> None:
        """Check that the last rating of the company is read, and not another company's later one.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_rating (Callable[..., RequestRating]): The builder of request ratings.
        """
        await repository.create(a_rating(minute=0, rating=2))
        last = await repository.create(a_rating(minute=1, rating=5))
        await repository.create(a_rating(company="company-secret-2", minute=2, rating=1))

        assert (
            await repository.read(
                record=RequestStatusRecord.RATING, request=7, company=CompanyId(value="company-secret-1")
            )
            == last
        )

    async def test_no_rating_reads_as_none(self, repository: RequestStatusRepository) -> None:
        """Check that a request without a rating reads as ``None``.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        assert (
            await repository.read(
                record=RequestStatusRecord.RATING, request=7, company=CompanyId(value="company-secret-1")
            )
            is None
        )

    async def test_the_offer_choice_of_a_company_is_the_one_read(
        self, repository: RequestStatusRepository, an_offer_choice: Callable[..., RequestOfferChoice]
    ) -> None:
        """Check that the offer choice of the company is read, and not another company's.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            an_offer_choice (Callable[..., RequestOfferChoice]): The builder of request offer choices.
        """
        first = await repository.create(an_offer_choice(minute=0))
        await repository.create(an_offer_choice(company="company-secret-2", choice=OfferChoice.DECLINED))

        assert (
            await repository.read(
                record=RequestStatusRecord.OFFER_CHOICE, request=7, company=CompanyId(value="company-secret-1")
            )
            == first
        )

    async def test_no_offer_choice_reads_as_none(self, repository: RequestStatusRepository) -> None:
        """Check that a request without an offer choice reads as ``None``.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        assert (
            await repository.read(
                record=RequestStatusRecord.OFFER_CHOICE, request=7, company=CompanyId(value="company-secret-1")
            )
            is None
        )
