from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.catalogs.assistant.tool.enums import ToolEffect
from erp_models.catalogs.assistant.tool.exceptions import (
    SEAssistantToolInvalidEffect,
    SEAssistantToolInvalidMethod,
    SEAssistantToolInvalidName,
    SEAssistantToolInvalidPath,
    SEAssistantToolInvalidRoles,
    SEInvalidAssistantToolException,
)
from erp_models.catalogs.assistant.tool.tool import AssistantTool


class TestAssistantTool:
    def valid(self) -> Dict[str, JsonValue]:
        return {
            "name": "get-request-status",
            "method": "GET",
            "path": "/v1/request-statuses/{request_id}",
            "roles": ["devops-reader", "devops-admin"],
            "effect": "read",
        }

    @pytest.mark.parametrize("field", ["name", "method", "path", "roles", "effect"])
    def test_defaults(self, field: str) -> None:
        data = self.valid()
        del data[field]

        with pytest.raises(ValidationError):
            AssistantTool.model_validate(data)

    def test_full_valid_construction(self) -> None:
        tool = AssistantTool.model_validate(self.valid())

        assert tool.name == "get-request-status"
        assert tool.method == "GET"
        assert tool.path == "/v1/request-statuses/{request_id}"
        assert tool.roles == ("devops-reader", "devops-admin")
        assert tool.effect is ToolEffect.READ

    def test_the_operation_joins_the_method_and_the_path(self) -> None:
        assert AssistantTool.model_validate(self.valid()).operation == "GET /v1/request-statuses/{request_id}"

    def test_texts_are_stripped_and_the_method_is_upper_cased(self) -> None:
        data = {**self.valid(), "name": " get-status ", "method": " post ", "path": " /v1/a ", "roles": [" admin "]}

        tool = AssistantTool.model_validate(data)

        assert (tool.name, tool.method, tool.path, tool.roles) == ("get-status", "POST", "/v1/a", ("admin",))

    def test_an_effect_object_is_accepted(self) -> None:
        tool = AssistantTool.model_validate({**self.valid(), "effect": ToolEffect.WRITE})

        assert tool.effect is ToolEffect.WRITE

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("name", SEAssistantToolInvalidName),
            ("method", SEAssistantToolInvalidMethod),
            ("path", SEAssistantToolInvalidPath),
            ("roles", SEAssistantToolInvalidRoles),
            ("effect", SEAssistantToolInvalidEffect),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: type) -> None:
        with pytest.raises(error):
            AssistantTool.model_validate({**self.valid(), field: None})

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("name", "Get-Status", SEAssistantToolInvalidName),
            ("name", "get_status", SEAssistantToolInvalidName),
            ("name", "get--status", SEAssistantToolInvalidName),
            ("name", "1get", SEAssistantToolInvalidName),
            ("name", "", SEAssistantToolInvalidName),
            ("name", "  ", SEAssistantToolInvalidName),
            ("name", True, SEAssistantToolInvalidName),
            ("name", 3, SEAssistantToolInvalidName),
            ("method", "FETCH", SEAssistantToolInvalidMethod),
            ("method", "", SEAssistantToolInvalidMethod),
            ("method", True, SEAssistantToolInvalidMethod),
            ("method", 3, SEAssistantToolInvalidMethod),
            ("path", "/request-statuses", SEAssistantToolInvalidPath),
            ("path", "/v2/a", SEAssistantToolInvalidPath),
            ("path", "/v1/a b", SEAssistantToolInvalidPath),
            ("path", "", SEAssistantToolInvalidPath),
            ("path", True, SEAssistantToolInvalidPath),
            ("path", 3, SEAssistantToolInvalidPath),
            ("roles", [], SEAssistantToolInvalidRoles),
            ("roles", ["admin", "admin"], SEAssistantToolInvalidRoles),
            ("roles", ["Admin"], SEAssistantToolInvalidRoles),
            ("roles", ["admin_user"], SEAssistantToolInvalidRoles),
            ("roles", [""], SEAssistantToolInvalidRoles),
            ("roles", [True], SEAssistantToolInvalidRoles),
            ("roles", [3], SEAssistantToolInvalidRoles),
            ("roles", "admin", SEAssistantToolInvalidRoles),
            ("roles", True, SEAssistantToolInvalidRoles),
            ("effect", "delete", SEAssistantToolInvalidEffect),
            ("effect", "", SEAssistantToolInvalidEffect),
            ("effect", True, SEAssistantToolInvalidEffect),
            ("effect", 3, SEAssistantToolInvalidEffect),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: type) -> None:
        with pytest.raises(error):
            AssistantTool.model_validate({**self.valid(), field: value})

    @pytest.mark.parametrize(
        "error",
        [
            SEAssistantToolInvalidEffect,
            SEAssistantToolInvalidMethod,
            SEAssistantToolInvalidName,
            SEAssistantToolInvalidPath,
            SEAssistantToolInvalidRoles,
        ],
    )
    def test_the_exceptions_share_the_model_base(self, error: type) -> None:
        assert issubclass(error, SEInvalidAssistantToolException)
        assert not issubclass(error, ValueError)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            AssistantTool.model_validate({**self.valid(), "unknown": 1})

    def test_the_tool_is_frozen(self) -> None:
        tool = AssistantTool.model_validate(self.valid())

        with pytest.raises(ValidationError):
            tool.name = "other"

    def test_round_trip(self) -> None:
        tool = AssistantTool.model_validate(self.valid())

        assert AssistantTool.model_validate(tool.model_dump()) == tool
        assert AssistantTool.model_validate_json(tool.model_dump_json()) == tool
