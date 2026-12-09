from __future__ import annotations

from enum import StrEnum

import pytest

from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission, RightAction


class TestEnums:
    @pytest.mark.parametrize("enum", [AgentPermission, RightAction])
    def test_each_enum_is_a_string_enum(self, enum: type[StrEnum]) -> None:
        assert issubclass(enum, StrEnum)

    def test_agent_permission_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in AgentPermission} == {
            "CONTENTS": "contents",
            "ISSUES": "issues",
            "PULL_REQUESTS": "pull_requests",
            "MASKED_COPY_READ": "masked-copy-read",
            "MERGE": "merge",
            "DEPLOY": "deploy",
            "SET_READY": "set-ready",
            "REMOVE_APPROVAL_LABEL": "remove-approval-label",
        }

    def test_right_action_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in RightAction} == {"GRANT": "grant", "REVOKE": "revoke"}

    @pytest.mark.parametrize("member", [*AgentPermission, *RightAction])
    def test_a_value_finds_its_member(self, member: StrEnum) -> None:
        assert type(member)(member.value) is member

    @pytest.mark.parametrize(
        ("enum", "value"),
        [
            (AgentPermission, "write"),
            (AgentPermission, "Merge"),
            (AgentPermission, "pull-requests"),
            (AgentPermission, ""),
            (RightAction, "remove"),
            (RightAction, "Grant"),
            (RightAction, ""),
        ],
    )
    def test_an_unknown_value_is_refused(self, enum: type[StrEnum], value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            enum(value)

    @pytest.mark.parametrize("enum", [AgentPermission, RightAction])
    def test_the_values_are_unique(self, enum: type[StrEnum]) -> None:
        values = [member.value for member in enum]
        assert len(values) == len(set(values))
