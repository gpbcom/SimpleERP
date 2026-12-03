from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.devops_agent_runs.enums import WriteKind
from erp_devops.models.devops_agent_writes.devops_agent_write import DevopsAgentWrite
from erp_devops.models.devops_agent_writes.exceptions.devops_agent_write_exceptions import (
    SEDevopsAgentWriteInvalidKind,
    SEDevopsAgentWriteInvalidReference,
    SEInvalidDevopsAgentWriteException,
)


class TestDevopsAgentWrite:
    def a_write(self) -> Dict[str, JsonValue]:
        return {"kind": "pull_request", "reference": "gpbcom/SimpleERP#1006"}

    def test_defaults(self) -> None:
        write = DevopsAgentWrite.model_validate(self.a_write())
        assert write.kind is WriteKind.PULL_REQUEST
        assert write.reference == "gpbcom/SimpleERP#1006"

    @pytest.mark.parametrize("kind", list(WriteKind))
    def test_full_valid_construction(self, kind: WriteKind) -> None:
        write = DevopsAgentWrite(kind=kind, reference="agent/fix-12")
        assert write.kind is kind
        assert write.reference == "agent/fix-12"

    @pytest.mark.parametrize(
        ("field", "error"), [("kind", SEDevopsAgentWriteInvalidKind), ("reference", SEDevopsAgentWriteInvalidReference)]
    )
    def test_none_has_no_default_to_become_and_is_refused(self, field: str, error: Type[Exception]) -> None:
        fields = self.a_write()
        fields[field] = None
        with pytest.raises(error):
            DevopsAgentWrite.model_validate(fields)

    def test_a_reference_is_stripped(self) -> None:
        fields = self.a_write()
        fields["reference"] = " #1006 "
        assert DevopsAgentWrite.model_validate(fields).reference == "#1006"

    @pytest.mark.parametrize("field", ["kind", "reference"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.a_write()
        del fields[field]
        with pytest.raises(ValidationError):
            DevopsAgentWrite.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("kind", "", SEDevopsAgentWriteInvalidKind),
            ("kind", "merge", SEDevopsAgentWriteInvalidKind),
            ("kind", 4, SEDevopsAgentWriteInvalidKind),
            ("kind", True, SEDevopsAgentWriteInvalidKind),
            ("reference", "", SEDevopsAgentWriteInvalidReference),
            ("reference", "   ", SEDevopsAgentWriteInvalidReference),
            ("reference", "fix the login page", SEDevopsAgentWriteInvalidReference),
            ("reference", "a" * 513, SEDevopsAgentWriteInvalidReference),
            ("reference", 7, SEDevopsAgentWriteInvalidReference),
            ("reference", True, SEDevopsAgentWriteInvalidReference),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.a_write()
        fields[field] = value
        with pytest.raises(error):
            DevopsAgentWrite.model_validate(fields)

    def test_the_longest_reference_is_accepted(self) -> None:
        fields = self.a_write()
        fields["reference"] = "a" * 512
        assert len(DevopsAgentWrite.model_validate(fields).reference) == 512

    @pytest.mark.parametrize("error", [SEDevopsAgentWriteInvalidKind, SEDevopsAgentWriteInvalidReference])
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidDevopsAgentWriteException)

    @pytest.mark.parametrize("key", ["content", "body"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        fields = self.a_write()
        fields[key] = "the text that was written"
        with pytest.raises(ValidationError):
            DevopsAgentWrite.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        write = DevopsAgentWrite.model_validate(self.a_write())
        with pytest.raises(ValidationError):
            write.reference = "other"

    def test_round_trip(self) -> None:
        write = DevopsAgentWrite(kind=WriteKind.ISSUE, reference="#77")
        dumped = write.model_dump(mode="json")
        assert dumped == {"kind": "issue", "reference": "#77"}
        assert DevopsAgentWrite.model_validate(dumped) == write
        assert DevopsAgentWrite.model_validate_json(write.model_dump_json()) == write
