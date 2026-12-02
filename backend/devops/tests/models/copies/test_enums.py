from __future__ import annotations

from enum import StrEnum

import pytest

from erp_devops.models.copies.enums import CopyState, CopyTool, ReadOutcome


class TestEnums:
    def test_copy_state_is_a_string_enum(self) -> None:
        assert issubclass(CopyState, StrEnum)

    def test_copy_state_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in CopyState} == {
            "REFRESHING": "refreshing",
            "READY": "ready",
            "HELD_FOR_PERSON": "held_for_person",
            "FAILED": "failed",
        }

    @pytest.mark.parametrize("name", ["REFRESHING", "READY", "HELD_FOR_PERSON", "FAILED"])
    def test_a_copy_state_value_finds_its_member(self, name: str) -> None:
        assert CopyState(name.lower()) is CopyState[name]
        assert CopyState[name] == name.lower()

    @pytest.mark.parametrize("value", ["Ready", "", "unknown"])
    def test_an_unknown_copy_state_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            CopyState(value)

    def test_copy_tool_is_a_string_enum(self) -> None:
        assert issubclass(CopyTool, StrEnum)

    def test_copy_tool_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in CopyTool} == {
            "COPY_STATUS": "copy_status",
            "COPY_LOGS": "copy_logs",
            "COPY_EVENTS": "copy_events",
            "COPY_METRICS": "copy_metrics",
            "COPY_BROWSE": "copy_browse",
        }

    @pytest.mark.parametrize("name", ["COPY_STATUS", "COPY_LOGS", "COPY_EVENTS", "COPY_METRICS", "COPY_BROWSE"])
    def test_a_copy_tool_value_finds_its_member(self, name: str) -> None:
        assert CopyTool(name.lower()) is CopyTool[name]
        assert CopyTool[name] == name.lower()

    @pytest.mark.parametrize("value", ["Copy_status", "", "copy_write"])
    def test_an_unknown_copy_tool_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            CopyTool(value)

    def test_read_outcome_is_a_string_enum(self) -> None:
        assert issubclass(ReadOutcome, StrEnum)

    def test_read_outcome_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in ReadOutcome} == {"SERVED": "served", "REFUSED": "refused"}

    @pytest.mark.parametrize("name", ["SERVED", "REFUSED"])
    def test_a_read_outcome_value_finds_its_member(self, name: str) -> None:
        assert ReadOutcome(name.lower()) is ReadOutcome[name]
        assert ReadOutcome[name] == name.lower()

    @pytest.mark.parametrize("value", ["Served", "", "denied"])
    def test_an_unknown_read_outcome_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            ReadOutcome(value)
