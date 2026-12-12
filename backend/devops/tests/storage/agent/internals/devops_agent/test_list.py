from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import List, get_type_hints

from erp_devops.storage.agent.internals.devops_agent.list import AgentListOptions
from erp_devops.storage.agent.internals.enums import AgentRecord


class TestAgentListOptions:
    """The tests of the options of a list of the agent repository."""

    def test_the_options_are_a_typed_dict_that_needs_no_key(self) -> None:
        """Check that the options are a ``TypedDict`` with ``total=False``.

        Returns:
            None: Nothing.
        """
        assert AgentListOptions.__total__ is False
        assert AgentListOptions.__required_keys__ == frozenset()

    def test_the_options_have_exactly_the_keys_and_types_pinned(self) -> None:
        """Check that the keys and their types are exactly the pinned ones.

        Returns:
            None: Nothing.
        """
        expected = {
            "record": AgentRecord,
            "repository": str,
            "offset": int,
            "limit": int,
            "requests": List[int],
            "eur_per_usd": Decimal,
            "period_from": datetime,
            "period_to": datetime,
        }

        assert get_type_hints(AgentListOptions) == expected
