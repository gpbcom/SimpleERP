from __future__ import annotations

from decimal import Decimal
from typing import get_type_hints

from erp_devops.storage.agent.internals.devops_agent.read import AgentReadOptions
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission


class TestAgentReadOptions:
    """The tests of the options of a read of the agent repository."""

    def test_the_options_are_a_typed_dict_that_needs_no_key(self) -> None:
        """Check that the options are a ``TypedDict`` with ``total=False``.

        Returns:
            None: Nothing.
        """
        assert AgentReadOptions.__total__ is False
        assert AgentReadOptions.__required_keys__ == frozenset()

    def test_the_options_have_exactly_the_keys_and_types_pinned(self) -> None:
        """Check that the keys and their types are exactly the pinned ones.

        Returns:
            None: Nothing.
        """
        expected = {
            "record": AgentRecord,
            "repository": str,
            "permission": AgentPermission,
            "request": int,
            "eur_per_usd": Decimal,
        }

        assert get_type_hints(AgentReadOptions) == expected
