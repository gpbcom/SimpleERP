from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict, List, Type

import pytest

from erp_devops.storage.request.internals import enums
from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord, RequestVoteRecord


class TestEnums:
    """The tests of the enums of the request folder's ``internals``.

    Attributes:
        MEMBERS (Dict[str, Dict[str, str]]): The member names and values expected, by enum name.
    """

    MEMBERS: Dict[str, Dict[str, str]] = {
        "RequestRecord": {
            "COUNTS": "counts",
            "FEATURE_FILING": "feature-filing",
            "REPORTED": "reported",
            "REPORTER": "reporter",
            "TICKET_FILING": "ticket-filing",
            "WAITING": "waiting",
        },
        "RequestStatusRecord": {
            "COMMENT": "comment",
            "COMPANY_COUNTS": "company-counts",
            "COMPANY_ITEM": "company-item",
            "DECLINED": "declined",
            "DECLINED_COUNT": "declined-count",
            "NOTICE": "notice",
            "NOTICE_COUNT": "notice-count",
            "OFFER_CHOICE": "offer-choice",
            "OFFER_NOTICE": "offer-notice",
            "PLANNED": "planned",
            "RATING": "rating",
            "WEBHOOK": "webhook",
        },
        "RequestVoteRecord": {
            "COUNT": "count",
            "DATED_COUNT": "dated-count",
            "LINE": "line",
            "LINE_COUNTS": "line-counts",
            "TALLY": "tally",
        },
    }

    def test_the_enums_live_in_a_file_named_enums_py(self) -> None:
        """Check that the three enums are defined in one file named ``enums.py``."""
        assert Path(enums.__file__).name == "enums.py"
        assert {RequestRecord.__module__, RequestStatusRecord.__module__, RequestVoteRecord.__module__} == {
            enums.__name__
        }

    @pytest.mark.parametrize("enum", [RequestRecord, RequestStatusRecord, RequestVoteRecord])
    def test_each_enum_is_a_string_enum(self, enum: Type[StrEnum]) -> None:
        """Check that each enum is a ``StrEnum``.

        Args:
            enum (Type[StrEnum]): The enum under test.
        """
        assert issubclass(enum, StrEnum)

    @pytest.mark.parametrize("enum", [RequestRecord, RequestStatusRecord, RequestVoteRecord])
    def test_the_members_and_their_kebab_case_values_are_the_ones_pinned(self, enum: Type[StrEnum]) -> None:
        """Check that each enum has exactly the pinned members, with their kebab-case values.

        Args:
            enum (Type[StrEnum]): The enum under test.
        """
        assert {member.name: member.value for member in enum} == self.MEMBERS[enum.__name__]

    @pytest.mark.parametrize("enum", [RequestRecord, RequestStatusRecord, RequestVoteRecord])
    def test_the_members_are_sorted_by_name(self, enum: Type[StrEnum]) -> None:
        """Check that the members of each enum are declared sorted by name.

        Args:
            enum (Type[StrEnum]): The enum under test.
        """
        names: List[str] = [member.name for member in enum]

        assert names == sorted(names)

    @pytest.mark.parametrize("enum", [RequestRecord, RequestStatusRecord, RequestVoteRecord])
    def test_each_value_round_trips(self, enum: Type[StrEnum]) -> None:
        """Check that each value gives back its member.

        Args:
            enum (Type[StrEnum]): The enum under test.
        """
        for member in enum:
            assert enum(member.value) is member
            assert str(member) == member.value

    @pytest.mark.parametrize("enum", [RequestRecord, RequestStatusRecord, RequestVoteRecord])
    def test_an_unknown_value_is_refused(self, enum: Type[StrEnum]) -> None:
        """Check that a value that is no member is refused.

        Args:
            enum (Type[StrEnum]): The enum under test.
        """
        with pytest.raises(ValueError, match="nothing-like-it"):
            enum("nothing-like-it")
