from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import List

import pytest

from erp_models.records.request.webhook import enums
from erp_models.records.request.webhook.enums import WebhookEvent


class TestEnums:
    def test_the_module_is_one_file(self) -> None:
        assert Path(enums.__file__).name == "enums.py"

    def test_webhook_event_is_a_string_enum(self) -> None:
        assert issubclass(WebhookEvent, StrEnum)

    def test_webhook_event_has_exactly_its_members_and_values(self) -> None:
        assert {member.name: member.value for member in WebhookEvent} == {
            "REQUEST_STATUS_CHANGED": "request-status-changed",
        }

    def test_a_value_finds_its_member(self) -> None:
        assert WebhookEvent("request-status-changed") is WebhookEvent.REQUEST_STATUS_CHANGED
        assert WebhookEvent.REQUEST_STATUS_CHANGED == "request-status-changed"

    @pytest.mark.parametrize("value", ["request_status_changed", "status-changed", ""])
    def test_an_unknown_value_is_refused(self, value: str) -> None:
        with pytest.raises(ValueError, match="is not a valid"):
            WebhookEvent(value)

    def test_the_values_are_unique(self) -> None:
        values: List[str] = [member.value for member in WebhookEvent]
        assert len(values) == len(set(values))
