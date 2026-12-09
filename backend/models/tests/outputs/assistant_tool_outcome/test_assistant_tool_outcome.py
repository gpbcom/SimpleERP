from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.outputs.assistant_tool_outcome.assistant_tool_outcome import AssistantToolOutcome
from erp_models.outputs.assistant_tool_outcome.enums import ToolOutcomeStatus
from erp_models.outputs.assistant_tool_outcome.exceptions import (
    SEAssistantToolOutcomeInvalidContent,
    SEAssistantToolOutcomeInvalidHttpStatus,
    SEAssistantToolOutcomeInvalidMessage,
    SEAssistantToolOutcomeInvalidStatus,
    SEAssistantToolOutcomeInvalidTool,
)


class TestAssistantToolOutcome:
    def valid(self) -> Dict[str, JsonValue]:
        return {"tool": "get-request-status", "status": "refused", "message": "You cannot see this request."}

    def test_defaults(self) -> None:
        outcome = AssistantToolOutcome.model_validate(self.valid())
        assert outcome.status == ToolOutcomeStatus.REFUSED
        assert outcome.http_status is None
        assert outcome.content is None

    def test_full_valid_construction(self) -> None:
        outcome = AssistantToolOutcome(
            tool=" get-request-status ",
            status=ToolOutcomeStatus.SERVED,
            message=" Your request is in progress. ",
            http_status=200,
            content={"status": "in-progress", "steps": [1, 2]},
        )
        assert outcome.tool == "get-request-status"
        assert outcome.status == ToolOutcomeStatus.SERVED
        assert outcome.message == "Your request is in progress."
        assert outcome.http_status == 200
        assert outcome.content == {"status": "in-progress", "steps": [1, 2]}

    def test_none_becomes_the_default(self) -> None:
        outcome = AssistantToolOutcome.model_validate({**self.valid(), "http_status": None, "content": None})
        assert outcome.http_status is None
        assert outcome.content is None

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("tool", "", SEAssistantToolOutcomeInvalidTool),
            ("tool", "   ", SEAssistantToolOutcomeInvalidTool),
            ("tool", None, SEAssistantToolOutcomeInvalidTool),
            ("tool", 12, SEAssistantToolOutcomeInvalidTool),
            ("status", "unknown", SEAssistantToolOutcomeInvalidStatus),
            ("status", None, SEAssistantToolOutcomeInvalidStatus),
            ("status", 1, SEAssistantToolOutcomeInvalidStatus),
            ("message", "", SEAssistantToolOutcomeInvalidMessage),
            ("message", "   ", SEAssistantToolOutcomeInvalidMessage),
            ("message", None, SEAssistantToolOutcomeInvalidMessage),
            ("message", 12, SEAssistantToolOutcomeInvalidMessage),
            ("http_status", 99, SEAssistantToolOutcomeInvalidHttpStatus),
            ("http_status", 600, SEAssistantToolOutcomeInvalidHttpStatus),
            ("http_status", True, SEAssistantToolOutcomeInvalidHttpStatus),
            ("http_status", "404", SEAssistantToolOutcomeInvalidHttpStatus),
            ("http_status", 404.5, SEAssistantToolOutcomeInvalidHttpStatus),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error):
            AssistantToolOutcome.model_validate({**self.valid(), name: value})

    @pytest.mark.parametrize("http_status", [100, 599])
    def test_http_status_bounds_are_accepted(self, http_status: int) -> None:
        outcome = AssistantToolOutcome.model_validate({**self.valid(), "http_status": http_status})
        assert outcome.http_status == http_status

    def test_a_set_as_content_is_refused(self) -> None:
        with pytest.raises(SEAssistantToolOutcomeInvalidContent):
            AssistantToolOutcome.model_validate({**self.valid(), "content": {1, 2}})

    @pytest.mark.parametrize("http_status", [None, 100, 199, 300, 404, 500])
    def test_served_without_a_2xx_status_is_refused(self, http_status: int) -> None:
        with pytest.raises(SEAssistantToolOutcomeInvalidHttpStatus):
            AssistantToolOutcome.model_validate({**self.valid(), "status": "served", "http_status": http_status})

    @pytest.mark.parametrize("http_status", [200, 204, 299])
    def test_served_with_a_2xx_status_is_accepted(self, http_status: int) -> None:
        outcome = AssistantToolOutcome.model_validate({**self.valid(), "status": "served", "http_status": http_status})
        assert outcome.http_status == http_status

    def test_a_confirmation_needed_with_an_http_status_is_refused(self) -> None:
        with pytest.raises(SEAssistantToolOutcomeInvalidHttpStatus):
            AssistantToolOutcome.model_validate({**self.valid(), "status": "confirmation-needed", "http_status": 200})

    def test_a_confirmation_needed_without_an_http_status_is_accepted(self) -> None:
        outcome = AssistantToolOutcome.model_validate({**self.valid(), "status": "confirmation-needed"})
        assert outcome.status == ToolOutcomeStatus.CONFIRMATION_NEEDED

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            AssistantToolOutcome.model_validate({**self.valid(), "unknown": 1})

    def test_round_trip(self) -> None:
        outcome = AssistantToolOutcome(
            tool="get-request-status",
            status=ToolOutcomeStatus.SERVED,
            message="Your request is in progress.",
            http_status=200,
            content={"status": "in-progress"},
        )
        assert AssistantToolOutcome.model_validate(outcome.model_dump()) == outcome
        assert AssistantToolOutcome.model_validate(outcome.model_dump(mode="json")) == outcome
