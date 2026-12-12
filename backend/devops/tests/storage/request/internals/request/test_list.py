from __future__ import annotations

from typing import Dict, List, get_type_hints

from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.internals.request.list import RequestListOptions


class TestRequestListOptions:
    """The tests of the keys that ``RequestRepository.list`` takes as options.

    Attributes:
        KEYS (Dict[str, type]): The type of each key pinned.
    """

    KEYS: Dict[str, type] = {
        "record": RequestRecord,
        "request": int,
        "tickets": List[int],
        "features": List[int],
    }

    def test_the_options_are_not_total(self) -> None:
        """Check that no key is required, so that a call may give none of them."""
        assert RequestListOptions.__total__ is False
        assert RequestListOptions.__required_keys__ == frozenset()

    def test_the_keys_are_the_ones_pinned(self) -> None:
        """Check that the options hold exactly the pinned keys."""
        assert set(RequestListOptions.__optional_keys__) == set(self.KEYS)

    def test_the_keys_have_the_types_pinned(self) -> None:
        """Check that each key has its pinned type."""
        assert get_type_hints(RequestListOptions) == self.KEYS

    def test_a_dictionary_with_some_keys_is_accepted(self) -> None:
        """Check that a dictionary holding only the record is a valid set of options."""
        options: RequestListOptions = {"record": RequestRecord.WAITING}

        assert options == {"record": RequestRecord.WAITING}
