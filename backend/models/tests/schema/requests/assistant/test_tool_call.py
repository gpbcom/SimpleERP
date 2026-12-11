from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.schema.requests.assistant.exceptions import (
    SEAssistantToolCallInvalidArguments,
    SEAssistantToolCallInvalidCompany,
    SEAssistantToolCallInvalidConfirmed,
    SEAssistantToolCallInvalidRole,
    SEAssistantToolCallInvalidTool,
)
from erp_models.schema.requests.assistant.tool_call import AssistantToolCall


class TestAssistantToolCall:
    def test_defaults(self) -> None:
        call = AssistantToolCall(tool="get-request-status")
        assert call.arguments == {}
        assert call.role is None
        assert call.company is None
        assert call.confirmed is False

    def test_full_valid_construction(self) -> None:
        call = AssistantToolCall(
            tool=" get-request-status ",
            arguments={"request_id": "r-1", "limit": 3},
            role=" customer ",
            company=" acme ",
            confirmed=True,
        )
        assert call.tool == "get-request-status"
        assert call.arguments == {"request_id": "r-1", "limit": 3}
        assert call.role == "customer"
        assert call.company == CompanyId(value="acme")
        assert call.confirmed is True

    def test_none_becomes_the_default(self) -> None:
        call = AssistantToolCall.model_validate(
            {"tool": "get-request-status", "arguments": None, "role": None, "company": None, "confirmed": None}
        )
        assert call.arguments == {}
        assert call.role is None
        assert call.company is None
        assert call.confirmed is False

    @pytest.mark.parametrize("name", ["role", "company"])
    @pytest.mark.parametrize("value", ["", "   "])
    def test_a_blank_role_or_company_becomes_none(self, name: str, value: str) -> None:
        call = AssistantToolCall.model_validate({"tool": "get-request-status", name: value})
        assert getattr(call, name) is None

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("tool", "", SEAssistantToolCallInvalidTool),
            ("tool", "   ", SEAssistantToolCallInvalidTool),
            ("tool", None, SEAssistantToolCallInvalidTool),
            ("tool", 12, SEAssistantToolCallInvalidTool),
            ("tool", True, SEAssistantToolCallInvalidTool),
            ("arguments", "request_id", SEAssistantToolCallInvalidArguments),
            ("arguments", ["request_id"], SEAssistantToolCallInvalidArguments),
            ("arguments", 3, SEAssistantToolCallInvalidArguments),
            ("role", 12, SEAssistantToolCallInvalidRole),
            ("role", True, SEAssistantToolCallInvalidRole),
            ("role", ["customer"], SEAssistantToolCallInvalidRole),
            ("company", 12, SEAssistantToolCallInvalidCompany),
            ("company", True, SEAssistantToolCallInvalidCompany),
            ("company", {"id": "acme"}, SEAssistantToolCallInvalidCompany),
            ("confirmed", "yes", SEAssistantToolCallInvalidConfirmed),
            ("confirmed", 1, SEAssistantToolCallInvalidConfirmed),
            ("confirmed", ["true"], SEAssistantToolCallInvalidConfirmed),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        data: Dict[str, JsonValue] = {"tool": "get-request-status", name: value}
        with pytest.raises(error):
            AssistantToolCall.model_validate(data)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            AssistantToolCall.model_validate({"tool": "get-request-status", "unknown": 1})

    def test_round_trip(self) -> None:
        call = AssistantToolCall(
            tool="get-request-status", arguments={"request_id": "r-1"}, role="customer", company="acme", confirmed=True
        )
        assert AssistantToolCall.model_validate(call.model_dump()) == call
        assert AssistantToolCall.model_validate(call.model_dump(mode="json")) == call

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = AssistantToolCall.model_validate({**{"tool": "get-request-status"}, field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = AssistantToolCall.model_validate({**{"tool": "get-request-status"}, field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert AssistantToolCall.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("company", CompanyId, SEAssistantToolCallInvalidCompany),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            AssistantToolCall.model_validate(
                {**{"tool": "get-request-status"}, field: other(value=self.sample_ids()[field])}
            )

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("company", CompanyId),
        ],
    )
    def test_an_absent_optional_id_stays_none(self, field: str, kind: Type[OpaqueId]) -> None:
        built = AssistantToolCall.model_validate({**{"tool": "get-request-status"}, field: None})
        assert getattr(built, field) is None

    def sample_ids(self) -> Dict[str, str]:
        return {"company": "C-7"}
