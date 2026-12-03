from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.devops_agent_rights.devops_agent_right import DevopsAgentRight
from erp_devops.models.devops_agent_rights.exceptions.devops_agent_right_exceptions import (
    SEDevopsAgentRightInvalidChangedAt,
    SEDevopsAgentRightInvalidChangedBy,
    SEDevopsAgentRightInvalidGranted,
    SEDevopsAgentRightInvalidPermission,
    SEDevopsAgentRightInvalidRepository,
    SEInvalidDevopsAgentRightException,
)
from erp_devops.models.rights.enums import AgentPermission


class TestDevopsAgentRight:
    CHANGED_AT = datetime(2026, 11, 12, 13, 0, tzinfo=UTC)

    def a_right(self, **overrides: JsonValue) -> DevopsAgentRight:
        values: Dict[str, JsonValue] = {
            "repository": "gpbcom/SimpleERP",
            "permission": "issues",
            "granted": True,
            "changed_by": "maintainer",
            "changed_at": "2026-11-12T13:00:00+00:00",
        }
        values.update(overrides)
        return DevopsAgentRight(**values)

    def test_defaults(self) -> None:
        with pytest.raises(SEInvalidDevopsAgentRightException):
            DevopsAgentRight()

    def test_full_valid_construction(self) -> None:
        right = self.a_right(permission="contents", granted=False, changed_by="hosting_engineer")
        assert right.repository == "gpbcom/SimpleERP"
        assert right.permission == AgentPermission.CONTENTS
        assert right.granted is False
        assert right.changed_by == ActorRole.HOSTING_ENGINEER
        assert right.changed_at == self.CHANGED_AT

    @pytest.mark.parametrize("name", ["repository", "permission", "granted", "changed_by", "changed_at"])
    def test_none_is_refused_because_every_field_is_required(self, name: str) -> None:
        with pytest.raises(SEInvalidDevopsAgentRightException):
            self.a_right(**{name: None})

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("repository", "SimpleERP", SEDevopsAgentRightInvalidRepository),
            ("repository", "a/b/c", SEDevopsAgentRightInvalidRepository),
            ("repository", "", SEDevopsAgentRightInvalidRepository),
            ("repository", 5, SEDevopsAgentRightInvalidRepository),
            ("permission", "write", SEDevopsAgentRightInvalidPermission),
            ("permission", "", SEDevopsAgentRightInvalidPermission),
            ("permission", 1, SEDevopsAgentRightInvalidPermission),
            ("granted", 0, SEDevopsAgentRightInvalidGranted),
            ("granted", 1, SEDevopsAgentRightInvalidGranted),
            ("granted", "true", SEDevopsAgentRightInvalidGranted),
            ("granted", "", SEDevopsAgentRightInvalidGranted),
            ("changed_by", "agent", SEDevopsAgentRightInvalidChangedBy),
            ("changed_by", "admin", SEDevopsAgentRightInvalidChangedBy),
            ("changed_by", 1, SEDevopsAgentRightInvalidChangedBy),
            ("changed_at", "yesterday", SEDevopsAgentRightInvalidChangedAt),
            ("changed_at", "", SEDevopsAgentRightInvalidChangedAt),
            ("changed_at", 5, SEDevopsAgentRightInvalidChangedAt),
            ("changed_at", "2026-11-12T13:00:00", SEDevopsAgentRightInvalidChangedAt),
            ("changed_at", datetime(2026, 11, 12, 13, 0), SEDevopsAgentRightInvalidChangedAt),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            self.a_right(**{name: value})
        assert isinstance(raised.value, SEInvalidDevopsAgentRightException)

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
        with pytest.raises(SEInvalidDevopsAgentRightException):
            DevopsAgentRight(**values)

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
            SEDevopsAgentRightInvalidRepository,
            SEDevopsAgentRightInvalidPermission,
            SEDevopsAgentRightInvalidGranted,
            SEDevopsAgentRightInvalidChangedBy,
            SEDevopsAgentRightInvalidChangedAt,
        ],
    )
    def test_each_field_exception_is_an_agent_right_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidDevopsAgentRightException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            DevopsAgentRight.model_validate(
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
        assert DevopsAgentRight.model_validate(right.model_dump()) == right
        assert DevopsAgentRight.model_validate_json(right.model_dump_json()) == right

    def test_an_agent_right_cannot_be_changed(self) -> None:
        right = self.a_right()
        with pytest.raises(ValidationError):
            right.granted = False
