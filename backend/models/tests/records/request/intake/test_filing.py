from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.intake.exceptions import (
    SEIntakeFilingInvalidFeature,
    SEIntakeFilingInvalidReporters,
    SEIntakeFilingInvalidTicket,
    SEInvalidIntakeFilingException,
)
from erp_models.records.request.intake.filing import IntakeFiling


class TestIntakeFiling:
    """The tests of ``IntakeFiling``."""

    def test_defaults(self) -> None:
        """Check that by default there is no ticket and no feature and zero reporters."""
        filing = IntakeFiling()
        assert filing.ticket is None
        assert filing.feature is None
        assert filing.reporters == 0

    def test_full_valid_construction(self) -> None:
        """Check that every field is kept when all of them are given valid values."""
        filing = IntakeFiling(ticket=12, feature=7, reporters=3)
        assert filing.ticket == 12
        assert filing.feature == 7
        assert filing.reporters == 3

    @pytest.mark.parametrize("name", ["ticket", "feature", "reporters"])
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(IntakeFiling.model_validate(values), name) == getattr(IntakeFiling(), name)

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("ticket", 0, SEIntakeFilingInvalidTicket),
            ("ticket", -1, SEIntakeFilingInvalidTicket),
            ("ticket", True, SEIntakeFilingInvalidTicket),
            ("ticket", "12", SEIntakeFilingInvalidTicket),
            ("ticket", 1.5, SEIntakeFilingInvalidTicket),
            ("feature", 0, SEIntakeFilingInvalidFeature),
            ("feature", -1, SEIntakeFilingInvalidFeature),
            ("feature", True, SEIntakeFilingInvalidFeature),
            ("feature", "7", SEIntakeFilingInvalidFeature),
            ("feature", 1.5, SEIntakeFilingInvalidFeature),
            ("reporters", -1, SEIntakeFilingInvalidReporters),
            ("reporters", True, SEIntakeFilingInvalidReporters),
            ("reporters", "3", SEIntakeFilingInvalidReporters),
            ("reporters", 1.5, SEIntakeFilingInvalidReporters),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        """Check that a bad value raises the exception of its field, which belongs to the family of the model.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
            error (Type[Exception]): The exception expected.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(error) as raised:
            IntakeFiling.model_validate(values)
        assert isinstance(raised.value, SEInvalidIntakeFilingException)

    @pytest.mark.parametrize(
        "error",
        [SEIntakeFilingInvalidFeature, SEIntakeFilingInvalidReporters, SEIntakeFilingInvalidTicket],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        """Check that each field exception is a subclass of the model base exception.

        Args:
            error (Type[Exception]): The exception expected.
        """
        assert issubclass(error, SEInvalidIntakeFilingException)

    def test_the_model_is_frozen(self) -> None:
        """Check that assigning the reporters of the frozen model raises a validation error."""
        filing = IntakeFiling()
        with pytest.raises(ValidationError):
            filing.reporters = 3  # type: ignore[misc]

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            IntakeFiling.model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        """Check that the filing is rebuilt equal from its dictionary and from its JSON."""
        filing = IntakeFiling(ticket=5, reporters=2)
        assert IntakeFiling.model_validate(filing.model_dump()) == filing
        assert IntakeFiling.model_validate_json(filing.model_dump_json()) == filing
