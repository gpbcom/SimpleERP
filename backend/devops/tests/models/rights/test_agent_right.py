from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.rights.agent_right import AgentRight
from erp_devops.models.rights.enums import AgentPermission
from erp_devops.models.rights.exceptions import (
    SEAgentRightInvalidChangedAt,
    SEAgentRightInvalidChangedBy,
    SEAgentRightInvalidGranted,
    SEAgentRightInvalidPermission,
    SEAgentRightInvalidRepository,
    SEInvalidAgentRightException,
)


class TestAgentRight:
    CHANGED_AT = datetime(2026, 11, 12, 13, 0, tzinfo=UTC)

    def a_right(self, **overrides: JsonValue) -> AgentRight:
        values: Dict[str, JsonValue] = {
            "repository": "gpbcom/SimpleERP",
            "permission": "issues",
            "granted": True,
            "changed_by": "maintainer",
            "changed_at": "2026-11-12T13:00:00+00:00",
        }
        values.update(overrides)
        return AgentRight(**values)

    def test_defaults(self) -> None:
        with pytest.raises(SEInvalidAgentRightException):
            AgentRight()

    def test_full_valid_construction(self) -> None:
        right = self.a_right(permission="contents", granted=False, changed_by="hosting_engineer")
        assert right.repository == "gpbcom/SimpleERP"
        assert right.permission == AgentPermission.CONTENTS
        assert right.granted is False
        assert right.changed_by == ActorRole.HOSTING_ENGINEER
        assert right.changed_at == self.CHANGED_AT

    @pytest.mark.parametrize("name", ["repository", "permission", "granted", "changed_by", "changed_at"])
    def test_none_is_refused_because_every_field_is_required(self, name: str) -> None:
        with pytest.raises(SEInvalidAgentRightException):
            self.a_right(**{name: None})

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("repository", "SimpleERP", SEAgentRightInvalidRepository),
            ("repository", "a/b/c", SEAgentRightInvalidRepository),
            ("repository", "", SEAgentRightInvalidRepository),
            ("repository", 5, SEAgentRightInvalidRepository),
            ("permission", "write", SEAgentRightInvalidPermission),
            ("permission", "", SEAgentRightInvalidPermission),
            ("permission", 1, SEAgentRightInvalidPermission),
            ("granted", 0, SEAgentRightInvalidGranted),
            ("granted", 1, SEAgentRightInvalidGranted),
            ("granted", "true", SEAgentRightInvalidGranted),
            ("granted", "", SEAgentRightInvalidGranted),
            ("changed_by", "agent", SEAgentRightInvalidChangedBy),
            ("changed_by", "admin", SEAgentRightInvalidChangedBy),
            ("changed_by", 1, SEAgentRightInvalidChangedBy),
            ("changed_at", "yesterday", SEAgentRightInvalidChangedAt),
            ("changed_at", "", SEAgentRightInvalidChangedAt),
            ("changed_at", 5, SEAgentRightInvalidChangedAt),
            ("changed_at", "2026-11-12T13:00:00", SEAgentRightInvalidChangedAt),
            ("changed_at", datetime(2026, 11, 12, 13, 0), SEAgentRightInvalidChangedAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            self.a_right(**{name: value})
        assert isinstance(raised.value, SEInvalidAgentRightException)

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
        with pytest.raises(SEInvalidAgentRightException):
            AgentRight(**values)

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
            SEAgentRightInvalidRepository,
            SEAgentRightInvalidPermission,
            SEAgentRightInvalidGranted,
            SEAgentRightInvalidChangedBy,
            SEAgentRightInvalidChangedAt,
        ],
    )
    def test_each_field_exception_is_an_agent_right_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidAgentRightException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            AgentRight.model_validate(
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
        assert AgentRight.model_validate(right.model_dump()) == right
        assert AgentRight.model_validate_json(right.model_dump_json()) == right

    def test_an_agent_right_cannot_be_changed(self) -> None:
        right = self.a_right()
        with pytest.raises(ValidationError):
            right.granted = False
