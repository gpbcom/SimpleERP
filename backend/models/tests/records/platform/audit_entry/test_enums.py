from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import Dict, Type

import pytest

from erp_models.records.platform.audit_entry import enums
from erp_models.records.platform.audit_entry.enums import ActorRole, AuditDecision, AuditKind


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    @pytest.mark.parametrize("enum", [ActorRole, AuditDecision, AuditKind])
    def test_every_enum_is_a_string_enum(self, enum: Type[StrEnum]) -> None:
        assert issubclass(enum, StrEnum)

    @pytest.mark.parametrize(
        ("enum", "expected"),
        [
            (ActorRole, {"MAINTAINER": "maintainer", "HOSTING_ENGINEER": "hosting-engineer"}),
            (AuditDecision, {"ALLOWED": "allowed", "REFUSED": "refused"}),
            (
                AuditKind,
                {
                    "RUN_RECORDED": "run-recorded",
                    "READ": "read",
                    "WRITE": "write",
                    "RIGHT_CHANGED": "right-changed",
                    "RIGHT_REFUSED": "right-refused",
                },
            ),
        ],
    )
    def test_every_enum_has_exactly_its_members_and_values(self, enum: Type[StrEnum], expected: Dict[str, str]) -> None:
        assert {member.name: member.value for member in enum} == expected

    @pytest.mark.parametrize(
        ("enum", "name", "value"),
        [
            (ActorRole, "MAINTAINER", "maintainer"),
            (ActorRole, "HOSTING_ENGINEER", "hosting-engineer"),
            (AuditDecision, "ALLOWED", "allowed"),
            (AuditDecision, "REFUSED", "refused"),
            (AuditKind, "RUN_RECORDED", "run-recorded"),
            (AuditKind, "READ", "read"),
            (AuditKind, "WRITE", "write"),
            (AuditKind, "RIGHT_CHANGED", "right-changed"),
            (AuditKind, "RIGHT_REFUSED", "right-refused"),
        ],
    )
    def test_a_value_finds_its_member(self, enum: Type[StrEnum], name: str, value: str) -> None:
        assert enum(value) is enum[name]
        assert enum[name] == value

    @pytest.mark.parametrize(
        ("enum", "value"),
        [(ActorRole, "owner"), (AuditDecision, "denied"), (AuditKind, "delete"), (AuditKind, "Read")],
    )
    def test_an_unknown_value_is_refused(self, enum: Type[StrEnum], value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            enum(value)

    @pytest.mark.parametrize("enum", [ActorRole, AuditDecision, AuditKind])
    def test_the_values_are_unique(self, enum: Type[StrEnum]) -> None:
        values = [member.value for member in enum]
        assert len(values) == len(set(values))
