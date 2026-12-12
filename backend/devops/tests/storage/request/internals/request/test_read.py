from __future__ import annotations

from typing import Dict, get_type_hints

from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.internals.request.read import RequestReadOptions
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery


class TestRequestReadOptions:
    """The tests of the keys that ``RequestRepository.read`` takes as options.

    Attributes:
        KEYS (Dict[str, type]): The type of each key pinned.
    """

    KEYS: Dict[str, type] = {
        "record": RequestRecord,
        "listing": ListingQuery,
        "request": int,
        "company": CompanyId,
    }

    def test_the_options_are_not_total(self) -> None:
        """Check that no key is required, so that a call may give none of them."""
        assert RequestReadOptions.__total__ is False
        assert RequestReadOptions.__required_keys__ == frozenset()

    def test_the_keys_are_the_ones_pinned(self) -> None:
        """Check that the options hold exactly the pinned keys."""
        assert set(RequestReadOptions.__optional_keys__) == set(self.KEYS)

    def test_the_keys_have_the_types_pinned(self) -> None:
        """Check that each key has its pinned type."""
        assert get_type_hints(RequestReadOptions) == self.KEYS

    def test_a_dictionary_with_some_keys_is_accepted(self) -> None:
        """Check that a dictionary holding only the record is a valid set of options."""
        options: RequestReadOptions = {"record": RequestRecord.WAITING}

        assert options == {"record": RequestRecord.WAITING}
