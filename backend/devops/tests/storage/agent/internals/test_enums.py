from __future__ import annotations

from enum import StrEnum
from importlib import import_module
from inspect import getsource

from erp_devops.storage.agent.internals.enums import AgentRecord


class TestEnums:
    """The tests of the enums of the agent storage internals."""

    def test_agent_record_has_its_members_with_kebab_case_values(self) -> None:
        """Check that ``AgentRecord`` has exactly its six members, with kebab-case values.

        Returns:
            None: Nothing.
        """
        assert issubclass(AgentRecord, StrEnum)
        assert {member.name: member.value for member in AgentRecord} == {
            "COST": "cost",
            "COST_TOTAL": "cost-total",
            "QUALITY_TOTALS": "quality-totals",
            "REQUEST_COUNT": "request-count",
            "REQUEST_NUMBER": "request-number",
            "RIGHT": "right",
        }

    def test_agent_record_is_unique(self) -> None:
        """Check that ``AgentRecord`` is decorated with ``@unique``, so a repeated value is refused.

        Returns:
            None: Nothing.
        """
        assert "@unique" in getsource(import_module(AgentRecord.__module__))
