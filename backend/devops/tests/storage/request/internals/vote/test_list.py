from __future__ import annotations

from typing import ClassVar, Dict, List, get_type_hints

import pytest

from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_devops.storage.request.internals.vote.list import RequestVoteListOptions
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery


class TestRequestVoteListOptions:
    """The tests of the RequestVoteListOptions options of the vote repository.

    Attributes:
        EXPECTED (Dict[str, type]): The type of each option.
    """

    EXPECTED: ClassVar[Dict[str, type]] = {
        "record": RequestVoteRecord,
        "requests": List[int],
        "company": CompanyId,
        "listing": ListingQuery,
    }

    def test_every_option_is_optional(self) -> None:
        """Check that the options are not total, so that a call names only the ones it needs."""
        assert RequestVoteListOptions.__total__ is False
        assert RequestVoteListOptions.__required_keys__ == frozenset()

    def test_the_keys_are_the_ones_of_the_interface(self) -> None:
        """Check that the options hold exactly the keys of the interface."""
        assert set(RequestVoteListOptions.__annotations__) == set(self.EXPECTED)

    @pytest.mark.parametrize("key", sorted(EXPECTED))
    def test_each_key_has_its_type(self, key: str) -> None:
        """Check that each option is typed as the interface says.

        Args:
            key (str): The name of the option.
        """
        assert get_type_hints(RequestVoteListOptions)[key] == self.EXPECTED[key]

    def test_the_record_option_is_the_vote_record_enum(self) -> None:
        """Check that the ``record`` option is typed by ``RequestVoteRecord``."""
        assert get_type_hints(RequestVoteListOptions)["record"] is RequestVoteRecord
