from __future__ import annotations

from decimal import Decimal
from typing import Dict, get_type_hints

from erp_devops.storage.spend.internals.budget.read import BudgetReadOptions
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.records.spend.budget.enums import BudgetNoticeKind


class TestBudgetReadOptions:
    """The tests of the options of ``BudgetRepository.read``."""

    def test_the_options_are_not_total(self) -> None:
        """Check that no key is required.

        Returns:
            None: Nothing.
        """
        assert BudgetReadOptions.__total__ is False
        assert BudgetReadOptions.__required_keys__ == frozenset()

    def test_the_keys_and_their_types(self) -> None:
        """Check that the options hold the five keys, with their types.

        Returns:
            None: Nothing.
        """
        expected: Dict[str, type] = {
            "record": BudgetRecord,
            "request": int,
            "kind": BudgetNoticeKind,
            "threshold_pct": int,
            "amount_eur": Decimal,
        }

        assert get_type_hints(BudgetReadOptions) == expected
