from __future__ import annotations

from typing import Dict, get_type_hints

from erp_devops.storage.spend.internals.budget.list import BudgetListOptions
from erp_devops.storage.spend.internals.enums import BudgetRecord


class TestBudgetListOptions:
    """The tests of the options of ``BudgetRepository.list``."""

    def test_the_options_are_not_total(self) -> None:
        """Check that no key is required.

        Returns:
            None: Nothing.
        """
        assert BudgetListOptions.__total__ is False
        assert BudgetListOptions.__required_keys__ == frozenset()

    def test_the_keys_and_their_types(self) -> None:
        """Check that the options hold the four keys, with their types.

        Returns:
            None: Nothing.
        """
        expected: Dict[str, type] = {"record": BudgetRecord, "offset": int, "limit": int, "request": int}

        assert get_type_hints(BudgetListOptions) == expected
