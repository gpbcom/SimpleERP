from __future__ import annotations

from pathlib import Path
from typing import Callable

import pytest

from erp_devops.storage.request.exceptions import (
    SERequestCommentRecordUnreadableError,
    SERequestOfferChoiceRecordUnreadableError,
    SERequestRatingRecordUnreadableError,
)
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.rating import RequestRating


class TestCustomerRecords:
    def test_paths_left_out_are_the_files_beside_the_statuses(
        self, statuses_path: Path, notices_path: Path, webhooks_path: Path
    ) -> None:
        repository = RequestStatusRepository(statuses_path, notices_path, webhooks_path)

        assert repository.comments_path == statuses_path.with_name("request-comments.jsonl")
        assert repository.ratings_path == statuses_path.with_name("request-ratings.jsonl")
        assert repository.offer_choices_path == statuses_path.with_name("request-offer-choices.jsonl")

    def test_the_default_file_names_are_the_class_constants(self) -> None:
        assert RequestStatusRepository.COMMENTS_FILE == "request-comments.jsonl"
        assert RequestStatusRepository.RATINGS_FILE == "request-ratings.jsonl"
        assert RequestStatusRepository.OFFER_CHOICES_FILE == "request-offer-choices.jsonl"

    def test_paths_given_are_kept(
        self,
        customer_repository: RequestStatusRepository,
        comments_path: Path,
        ratings_path: Path,
        offer_choices_path: Path,
    ) -> None:
        assert customer_repository.comments_path == comments_path
        assert customer_repository.ratings_path == ratings_path
        assert customer_repository.offer_choices_path == offer_choices_path

    async def test_a_comment_is_appended_and_listed(
        self, customer_repository: RequestStatusRepository, a_comment: Callable[..., RequestComment]
    ) -> None:
        comment = a_comment()

        created = await customer_repository.create_comment(comment)

        assert created == comment
        assert await customer_repository.list_comments(7, CompanyId(value="company-secret-1")) == [comment]

    async def test_comments_are_listed_oldest_first(
        self, customer_repository: RequestStatusRepository, a_comment: Callable[..., RequestComment]
    ) -> None:
        first = a_comment(minute=0, text="First.")
        second = a_comment(minute=1, text="Second.")
        await customer_repository.create_comment(first)
        await customer_repository.create_comment(second)

        assert await customer_repository.list_comments(7, CompanyId(value="company-secret-1")) == [first, second]

    async def test_only_the_comments_of_that_company_on_that_request_are_listed(
        self, customer_repository: RequestStatusRepository, a_comment: Callable[..., RequestComment]
    ) -> None:
        mine = a_comment()
        await customer_repository.create_comment(mine)
        await customer_repository.create_comment(a_comment(company="company-secret-2"))
        await customer_repository.create_comment(a_comment(request=8))

        assert await customer_repository.list_comments(7, CompanyId(value="company-secret-1")) == [mine]

    async def test_no_comment_gives_an_empty_list(self, customer_repository: RequestStatusRepository) -> None:
        assert await customer_repository.list_comments(7, CompanyId(value="company-secret-1")) == []

    async def test_the_last_rating_of_a_company_is_the_one_read(
        self, customer_repository: RequestStatusRepository, a_rating: Callable[..., RequestRating]
    ) -> None:
        await customer_repository.create_rating(a_rating(minute=0, rating=2))
        last = await customer_repository.create_rating(a_rating(minute=1, rating=5))
        await customer_repository.create_rating(a_rating(company="company-secret-2", minute=2, rating=1))

        assert await customer_repository.read_rating(7, CompanyId(value="company-secret-1")) == last

    async def test_no_rating_reads_as_none(self, customer_repository: RequestStatusRepository) -> None:
        assert await customer_repository.read_rating(7, CompanyId(value="company-secret-1")) is None

    async def test_the_first_offer_choice_of_a_company_is_the_one_read(
        self,
        customer_repository: RequestStatusRepository,
        an_offer_choice: Callable[..., RequestOfferChoice],
    ) -> None:
        first = await customer_repository.create_offer_choice(an_offer_choice(minute=0))
        await customer_repository.create_offer_choice(an_offer_choice(minute=1, choice=OfferChoice.DECLINED))
        await customer_repository.create_offer_choice(an_offer_choice(company="company-secret-2", minute=2))

        assert await customer_repository.read_offer_choice(7, CompanyId(value="company-secret-1")) == first

    async def test_no_offer_choice_reads_as_none(self, customer_repository: RequestStatusRepository) -> None:
        assert await customer_repository.read_offer_choice(7, CompanyId(value="company-secret-1")) is None

    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_damaged_comment_line_is_refused_with_its_cause(
        self, customer_repository: RequestStatusRepository, comments_path: Path, line: str
    ) -> None:
        comments_path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SERequestCommentRecordUnreadableError) as raised:
            await customer_repository.list_comments(7, CompanyId(value="company-secret-1"))

        assert raised.value.__cause__ is not None

    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_damaged_rating_line_is_refused_with_its_cause(
        self, customer_repository: RequestStatusRepository, ratings_path: Path, line: str
    ) -> None:
        ratings_path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SERequestRatingRecordUnreadableError) as raised:
            await customer_repository.read_rating(7, CompanyId(value="company-secret-1"))

        assert raised.value.__cause__ is not None

    @pytest.mark.parametrize("line", ["not json", "[]", '{"request": 7}'])
    async def test_a_damaged_offer_choice_line_is_refused_with_its_cause(
        self, customer_repository: RequestStatusRepository, offer_choices_path: Path, line: str
    ) -> None:
        offer_choices_path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SERequestOfferChoiceRecordUnreadableError) as raised:
            await customer_repository.read_offer_choice(7, CompanyId(value="company-secret-1"))

        assert raised.value.__cause__ is not None
