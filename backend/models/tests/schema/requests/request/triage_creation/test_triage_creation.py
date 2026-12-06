from __future__ import annotations

# Standard library imports
from typing import Dict, Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.records.request.triage.enums import Severity
from erp_models.schema.requests.request.triage_creation.exceptions import (
    SEInvalidTriageCreationException,
    SETriageCreationInvalidPriority,
    SETriageCreationInvalidSeverity,
    SETriageCreationInvalidTicket,
)
from erp_models.schema.requests.request.triage_creation.triage_creation import TriageCreation


class TestTriageCreation:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"ticket": 313, "severity": "critical", "priority": 2}

    def test_defaults(self) -> None:
        creation = TriageCreation(ticket=313, priority=1)
        assert creation.severity == Severity.NORMAL

    def test_the_bounds_are_one(self) -> None:
        assert TriageCreation.TICKET_MIN == 1
        assert TriageCreation.PRIORITY_MIN == 1

    def test_full_valid_construction(self) -> None:
        creation = TriageCreation.model_validate(self.valid_fields())
        assert creation.ticket == 313
        assert creation.severity == Severity.CRITICAL
        assert creation.priority == 2

    def test_none_becomes_the_default(self) -> None:
        values = self.valid_fields()
        values["severity"] = None
        assert TriageCreation.model_validate(values).severity == Severity.NORMAL

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("ticket", None, SETriageCreationInvalidTicket),
            ("ticket", 0, SETriageCreationInvalidTicket),
            ("ticket", -3, SETriageCreationInvalidTicket),
            ("ticket", True, SETriageCreationInvalidTicket),
            ("ticket", "313", SETriageCreationInvalidTicket),
            ("ticket", 3.5, SETriageCreationInvalidTicket),
            ("severity", "urgent", SETriageCreationInvalidSeverity),
            ("severity", 3, SETriageCreationInvalidSeverity),
            ("severity", "", SETriageCreationInvalidSeverity),
            ("priority", None, SETriageCreationInvalidPriority),
            ("priority", 0, SETriageCreationInvalidPriority),
            ("priority", -1, SETriageCreationInvalidPriority),
            ("priority", True, SETriageCreationInvalidPriority),
            ("priority", "1", SETriageCreationInvalidPriority),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error) as raised:
            TriageCreation.model_validate(values)
        assert isinstance(raised.value, SEInvalidTriageCreationException)

    @pytest.mark.parametrize("name", ["ticket", "priority"])
    def test_a_missing_required_field_is_refused(self, name: str) -> None:
        values = self.valid_fields()
        del values[name]
        with pytest.raises((ValidationError, SEInvalidTriageCreationException)):
            TriageCreation.model_validate(values)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["unknown"] = 1
        with pytest.raises(ValidationError):
            TriageCreation.model_validate(values)

    def test_the_model_is_frozen(self) -> None:
        creation = TriageCreation.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            creation.priority = 5

    def test_round_trip(self) -> None:
        creation = TriageCreation.model_validate(self.valid_fields())
        assert TriageCreation.model_validate(creation.model_dump()) == creation
        assert TriageCreation.model_validate_json(creation.model_dump_json()) == creation
