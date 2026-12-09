from __future__ import annotations

from typing import Dict, List

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.paging.list_page.list_page import ListPage
from erp_models.schema.responses.request.vote_page.exceptions import (
    SEInvalidRequestVotePageException,
    SERequestVotePageInvalidNewThisMonth,
)
from erp_models.schema.responses.request.vote_page.vote_page import RequestVotePage


class TestRequestVotePage:
    def rows(self) -> List[JsonValue]:
        return [
            {"request": 17, "state": "counted", "company": "acme", "date": "2026-12-06"},
            {"request": 18, "state": "withdrawn", "company": "acme", "date": "2026-12-01"},
        ]

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "items": self.rows(),
            "next_cursor": "bzI=",
            "total": 2,
            "facets": {"state": {"counted": 1}},
            "new_this_month": 1,
        }

    def test_the_page_is_a_list_page(self) -> None:
        assert issubclass(RequestVotePage, ListPage)

    def test_defaults(self) -> None:
        built = RequestVotePage.model_validate({})
        assert built.items == []
        assert built.next_cursor is None
        assert built.total == 0
        assert built.new_this_month == 0

    def test_full_valid_construction(self) -> None:
        built = RequestVotePage.model_validate(self.valid_fields())
        assert built.items == self.rows()
        assert built.total == 2
        assert built.new_this_month == 1

    def test_none_becomes_the_default(self) -> None:
        assert RequestVotePage.model_validate({"new_this_month": None}).new_this_month == 0

    @pytest.mark.parametrize("value", [-1, True, "3", 1.5, [1]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SERequestVotePageInvalidNewThisMonth):
            RequestVotePage.model_validate({"new_this_month": value})

    def test_every_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SERequestVotePageInvalidNewThisMonth, SEInvalidRequestVotePageException)
        assert issubclass(SEInvalidRequestVotePageException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            RequestVotePage.model_validate({"new_this_month": 1, "unknown": "x"})

    def test_round_trip(self) -> None:
        built = RequestVotePage.model_validate(self.valid_fields())
        assert RequestVotePage.model_validate(built.model_dump(mode="json")) == built
        assert RequestVotePage.model_validate_json(built.model_dump_json()) == built
