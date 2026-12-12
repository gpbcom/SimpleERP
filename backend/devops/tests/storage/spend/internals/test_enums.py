from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.storage.spend.internals.enums import BudgetRecord


class TestEnums:
    """The tests of the enums of the spend storage internals."""

    def test_the_budget_record_is_a_string_enum(self) -> None:
        """Check that ``BudgetRecord`` is a ``StrEnum``.

        Returns:
            None: Nothing.
        """
        assert issubclass(BudgetRecord, StrEnum)

    def test_the_budget_record_members_and_their_values(self) -> None:
        """Check that ``BudgetRecord`` holds the three kinds of record, in kebab case.

        Returns:
            None: Nothing.
        """
        assert {member.name: member.value for member in BudgetRecord} == {
            "NOTICE": "notice",
            "NOTICE_COUNT": "notice-count",
            "REQUEST_NOTICE": "request-notice",
        }

    def test_the_budget_record_values_are_unique(self) -> None:
        """Check that no two members of ``BudgetRecord`` share a value.

        Returns:
            None: Nothing.
        """
        values = [member.value for member in BudgetRecord]

        assert len(values) == len(set(values))

    @pytest.mark.parametrize("value", ["notice", "notice-count", "request-notice"])
    def test_a_budget_record_is_found_by_its_value(self, value: str) -> None:
        """Check that each value gives back its member.

        Args:
            value (str): The value looked up.

        Returns:
            None: Nothing.
        """
        assert BudgetRecord(value).value == value

    def test_an_unknown_budget_record_is_refused(self) -> None:
        """Check that an unknown value raises ``ValueError``.

        Raises:
            ValueError: Expected from the lookup of ``delete``.
        """
        with pytest.raises(ValueError, match="delete"):
            BudgetRecord("delete")
