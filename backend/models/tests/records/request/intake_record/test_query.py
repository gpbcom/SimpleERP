from __future__ import annotations

# Standard library imports
from typing import Type

# Third-party imports
import pytest
from pydantic import JsonValue, ValidationError

# First-party imports
from erp_models.records.request.intake_record.exceptions import (
    SEIntakeRecordQueryInvalidRecentlyChangedFirst,
    SEInvalidIntakeRecordQueryException,
)
from erp_models.records.request.intake_record.query import IntakeRecordQuery


class TestIntakeRecordQuery:
    def test_defaults(self) -> None:
        assert IntakeRecordQuery().recently_changed_first is False

    def test_full_valid_construction(self) -> None:
        assert IntakeRecordQuery(recently_changed_first=True).recently_changed_first is True

    def test_none_becomes_the_default(self) -> None:
        assert IntakeRecordQuery.model_validate({"recently_changed_first": None}).recently_changed_first is False

    @pytest.mark.parametrize(
        ("value", "error"),
        [
            ("yes", SEIntakeRecordQueryInvalidRecentlyChangedFirst),
            (1, SEIntakeRecordQueryInvalidRecentlyChangedFirst),
            (0, SEIntakeRecordQueryInvalidRecentlyChangedFirst),
            ([True], SEIntakeRecordQueryInvalidRecentlyChangedFirst),
        ],
    )
    def test_rejects_bad_values(self, value: JsonValue, error: Type[Exception]) -> None:
        with pytest.raises(error) as raised:
            IntakeRecordQuery.model_validate({"recently_changed_first": value})
        assert isinstance(raised.value, SEInvalidIntakeRecordQueryException)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            IntakeRecordQuery.model_validate({"unknown": 1})

    def test_the_model_is_frozen(self) -> None:
        query = IntakeRecordQuery()
        with pytest.raises(ValidationError):
            query.recently_changed_first = True

    def test_round_trip(self) -> None:
        query = IntakeRecordQuery(recently_changed_first=True)
        assert IntakeRecordQuery.model_validate(query.model_dump()) == query
        assert IntakeRecordQuery.model_validate_json(query.model_dump_json()) == query
