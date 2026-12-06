from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.agent.devops_agent_right.devops_agent_right import DevOpsAgentRight
from erp_models.records.agent.devops_agent_right.exceptions import (
    SEDevOpsAgentRightInvalidChangedAt,
    SEDevOpsAgentRightInvalidChangedBy,
    SEDevOpsAgentRightInvalidGranted,
    SEDevOpsAgentRightInvalidPermission,
    SEDevOpsAgentRightInvalidRepository,
    SEInvalidDevOpsAgentRightException,
)
from erp_models.records.platform.audit_entry.enums import ActorRole
from erp_models.schema.requests.agent.right_change.enums import AgentPermission


class TestDevOpsAgentRight:
    CHANGED_AT = datetime(2026, 11, 12, 13, 0, tzinfo=UTC)

    def a_right(self, **overrides: JsonValue) -> DevOpsAgentRight:
        values: Dict[str, JsonValue] = {
            "repository": "gpbcom/SimpleERP",
            "permission": "issues",
            "granted": True,
            "changed_by": "maintainer",
            "changed_at": "2026-11-12T13:00:00+00:00",
        }
        values.update(overrides)
        return DevOpsAgentRight(**values)

    def test_defaults(self) -> None:
        with pytest.raises(SEInvalidDevOpsAgentRightException):
            DevOpsAgentRight()

    def test_full_valid_construction(self) -> None:
        right = self.a_right(permission="contents", granted=False, changed_by="hosting-engineer")
        assert right.repository == "gpbcom/SimpleERP"
        assert right.permission == AgentPermission.CONTENTS
        assert right.granted is False
        assert right.changed_by == ActorRole.HOSTING_ENGINEER
        assert right.changed_at == self.CHANGED_AT

    @pytest.mark.parametrize("name", ["repository", "permission", "granted", "changed_by", "changed_at"])
    def test_none_is_refused_because_every_field_is_required(self, name: str) -> None:
        with pytest.raises(SEInvalidDevOpsAgentRightException):
            self.a_right(**{name: None})

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("repository", "SimpleERP", SEDevOpsAgentRightInvalidRepository),
            ("repository", "a/b/c", SEDevOpsAgentRightInvalidRepository),
            ("repository", "", SEDevOpsAgentRightInvalidRepository),
            ("repository", 5, SEDevOpsAgentRightInvalidRepository),
            ("permission", "write", SEDevOpsAgentRightInvalidPermission),
            ("permission", "", SEDevOpsAgentRightInvalidPermission),
            ("permission", 1, SEDevOpsAgentRightInvalidPermission),
            ("granted", 0, SEDevOpsAgentRightInvalidGranted),
            ("granted", 1, SEDevOpsAgentRightInvalidGranted),
            ("granted", "true", SEDevOpsAgentRightInvalidGranted),
            ("granted", "", SEDevOpsAgentRightInvalidGranted),
            ("changed_by", "agent", SEDevOpsAgentRightInvalidChangedBy),
            ("changed_by", "admin", SEDevOpsAgentRightInvalidChangedBy),
            ("changed_by", 1, SEDevOpsAgentRightInvalidChangedBy),
            ("changed_at", "yesterday", SEDevOpsAgentRightInvalidChangedAt),
            ("changed_at", "", SEDevOpsAgentRightInvalidChangedAt),
            ("changed_at", 5, SEDevOpsAgentRightInvalidChangedAt),
            ("changed_at", "2026-11-12T13:00:00", SEDevOpsAgentRightInvalidChangedAt),
            ("changed_at", datetime(2026, 11, 12, 13, 0), SEDevOpsAgentRightInvalidChangedAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            self.a_right(**{name: value})
        assert isinstance(raised.value, SEInvalidDevOpsAgentRightException)

    @pytest.mark.parametrize("name", ["repository", "permission", "granted", "changed_by", "changed_at"])
    def test_a_missing_field_is_refused(self, name: str) -> None:
        values: Dict[str, JsonValue] = {
            "repository": "gpbcom/SimpleERP",
            "permission": "issues",
            "granted": True,
            "changed_by": "maintainer",
            "changed_at": "2026-11-12T13:00:00+00:00",
        }
        del values[name]
        with pytest.raises(SEInvalidDevOpsAgentRightException):
            DevOpsAgentRight(**values)

    @pytest.mark.parametrize("granted", [True, False])
    def test_a_real_boolean_is_accepted(self, granted: bool) -> None:
        assert self.a_right(granted=granted).granted is granted

    def test_a_datetime_in_another_offset_is_kept_aware(self) -> None:
        right = self.a_right(changed_at="2026-11-12T14:00:00+01:00")
        assert right.changed_at == self.CHANGED_AT
        assert right.changed_at.utcoffset() is not None

    @pytest.mark.parametrize(
        "error",
        [
            SEDevOpsAgentRightInvalidRepository,
            SEDevOpsAgentRightInvalidPermission,
            SEDevOpsAgentRightInvalidGranted,
            SEDevOpsAgentRightInvalidChangedBy,
            SEDevOpsAgentRightInvalidChangedAt,
        ],
    )
    def test_each_field_exception_is_an_agent_right_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidDevOpsAgentRightException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            DevOpsAgentRight.model_validate(
                {
                    "repository": "a/b",
                    "permission": "issues",
                    "granted": True,
                    "changed_by": "maintainer",
                    "changed_at": "2026-11-12T13:00:00+00:00",
                    "unknown": 1,
                }
            )

    def test_round_trip(self) -> None:
        right = self.a_right(granted=False)
        assert DevOpsAgentRight.model_validate(right.model_dump()) == right
        assert DevOpsAgentRight.model_validate_json(right.model_dump_json()) == right

    def test_an_agent_right_cannot_be_changed(self) -> None:
        right = self.a_right()
        with pytest.raises(ValidationError):
            right.granted = False
