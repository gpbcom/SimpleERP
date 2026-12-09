from __future__ import annotations

from enum import StrEnum
from typing import Dict, Type

import pytest

from erp_models.records.agent.devops_agent.run import enums
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WorkKind, WriteKind


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert enums.__file__.endswith("enums.py")

    @pytest.mark.parametrize("enum", [ReadTarget, WorkKind, WriteKind])
    def test_every_enum_is_a_string_enum(self, enum: Type[StrEnum]) -> None:
        assert issubclass(enum, StrEnum)

    @pytest.mark.parametrize(
        ("enum", "expected"),
        [
            (ReadTarget, {"REPOSITORY": "repository", "SPECS": "specs", "MASKED_COPY": "masked-copy"}),
            (WorkKind, {"BUG": "bug", "FEATURE": "feature"}),
            (
                WriteKind,
                {
                    "BRANCH": "branch",
                    "PULL_REQUEST": "pull-request",
                    "ISSUE": "issue",
                    "COMMENT": "comment",
                },
            ),
        ],
    )
    def test_every_enum_has_exactly_its_members_and_values(self, enum: Type[StrEnum], expected: Dict[str, str]) -> None:
        assert {member.name: member.value for member in enum} == expected

    def test_there_is_no_merge_kind(self) -> None:
        assert "merge" not in {member.value for member in WriteKind}

    @pytest.mark.parametrize(
        ("enum", "value"),
        [
            (ReadTarget, "repository"),
            (ReadTarget, "specs"),
            (ReadTarget, "masked-copy"),
            (WorkKind, "bug"),
            (WorkKind, "feature"),
            (WriteKind, "branch"),
            (WriteKind, "pull-request"),
            (WriteKind, "issue"),
            (WriteKind, "comment"),
        ],
    )
    def test_a_value_finds_its_member(self, enum: Type[StrEnum], value: str) -> None:
        assert enum(value) == value

    @pytest.mark.parametrize(
        ("enum", "value"),
        [
            (ReadTarget, "production"),
            (ReadTarget, "Repository"),
            (ReadTarget, ""),
            (WorkKind, "Bug"),
            (WorkKind, "triage"),
            (WorkKind, ""),
            (WriteKind, "merge"),
            (WriteKind, "push"),
            (WriteKind, ""),
        ],
    )
    def test_an_unknown_value_is_refused(self, enum: Type[StrEnum], value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            enum(value)

    @pytest.mark.parametrize("enum", [ReadTarget, WorkKind, WriteKind])
    def test_the_values_are_unique(self, enum: Type[StrEnum]) -> None:
        values = [member.value for member in enum]
        assert len(values) == len(set(values))
