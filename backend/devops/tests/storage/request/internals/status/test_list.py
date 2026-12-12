from __future__ import annotations

from typing import ClassVar, Dict, get_type_hints

import pytest

from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.internals.status.list import RequestStatusListOptions
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.notice.enums import NoticeChannel


class TestRequestStatusListOptions:
    """The tests of ``RequestStatusListOptions``, the typed options of ``RequestStatusRepository.list``.

    Attributes:
        EXPECTED (Dict[str, type]): The type of each key the options hold.
    """

    EXPECTED: ClassVar[Dict[str, type]] = {
        "record": RequestStatusRecord,
        "release": str,
        "after": int,
        "offset": int,
        "limit": int,
        "listing": ListingQuery,
        "company": CompanyId,
        "channel": NoticeChannel,
        "request": int,
    }

    def test_the_options_are_not_total_so_every_key_is_optional(self) -> None:
        """Check that the options are a ``TypedDict`` that is not total, so that no key is required."""
        assert RequestStatusListOptions.__total__ is False
        assert RequestStatusListOptions.__required_keys__ == frozenset()

    def test_the_options_hold_exactly_the_expected_keys(self) -> None:
        """Check that the options hold exactly the expected keys, no more and no fewer."""
        assert set(get_type_hints(RequestStatusListOptions)) == set(self.EXPECTED)

    @pytest.mark.parametrize("key", sorted(EXPECTED))
    def test_each_key_has_its_type(self, key: str) -> None:
        """Check that each key of the options has the type the interface gives it.

        Args:
            key (str): The key of the options checked.
        """
        assert get_type_hints(RequestStatusListOptions)[key] is self.EXPECTED[key]

    def test_the_record_key_is_typed_by_the_enum_of_the_internals(self) -> None:
        """Check that ``record`` is typed by ``RequestStatusRecord``, whose values are kebab case."""
        assert get_type_hints(RequestStatusListOptions)["record"] is RequestStatusRecord
        assert all(value.islower() and "_" not in value for value in map(str, RequestStatusRecord))
