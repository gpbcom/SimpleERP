from __future__ import annotations

from importlib import import_module
from typing import Dict, List, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError


class TestQualityTotals:
    """The tests of ``QualityTotals``, which are imported by name.

    Attributes:
        COUNTS (Tuple[str, ...]): The names of the count fields.
        MEDIANS (Tuple[str, ...]): The names of the median fields.
    """

    COUNTS = (
        "run_count",
        "case_count",
        "approval_known",
        "approval_yes",
        "triage_known",
        "ship_known",
        "rejected_known",
        "rejected_sum",
        "first_known",
        "first_yes",
        "checks_cases",
        "checks_run",
        "checks_passed",
        "revision_runs",
    )
    MEDIANS = ("triage_median_h", "ship_median_h")

    def model(self) -> Type[BaseModel]:
        """Import the model under test.

        Returns:
            The ``QualityTotals`` class.
        """
        model: Type[BaseModel] = import_module("erp_models.records.agent.quality_totals").QualityTotals
        return model

    def error(self, name: str) -> Type[Exception]:
        """Import one exception of the agent records.

        Args:
            name (str): The name of the field.

        Returns:
            The exception class of that name.
        """
        error: Type[Exception] = getattr(import_module("erp_models.records.agent.exceptions"), name)
        return error

    def exception_name(self, field: str) -> str:
        """Build the name of the exception of a field.

        Args:
            field (str): The name of the field.

        Returns:
            The name, as ``SEQualityTotalsInvalid`` followed by the field in title case.
        """
        return "SEQualityTotalsInvalid" + "".join(part.capitalize() for part in field.split("_"))

    def fields(self) -> List[str]:
        """List the fields the model is expected to have.

        Returns:
            The kind, the counts and the medians, in order.
        """
        return ["kind", *self.COUNTS, *self.MEDIANS]

    def test_the_fields_are_those_of_the_totals(self) -> None:
        """Check that the fields of the model are the kind, the counts and the medians, in that order."""
        assert list(self.model().model_fields) == self.fields()

    def test_defaults(self) -> None:
        """Check that the kind and the medians are ``None`` by default and every count is zero."""
        totals = self.model()()
        assert totals.kind is None
        assert totals.triage_median_h is None
        assert totals.ship_median_h is None
        for name in self.COUNTS:
            assert getattr(totals, name) == 0

    def test_full_valid_construction(self) -> None:
        """Check that every field is kept when all of them are given valid values."""
        values: Dict[str, JsonValue] = {name: index + 1 for index, name in enumerate(self.COUNTS)}
        values["kind"] = "bugfix"
        values["triage_median_h"] = 1.5
        values["ship_median_h"] = 26.25
        totals = self.model().model_validate(values)
        assert totals.model_dump() == values

    @pytest.mark.parametrize("name", ["kind", *COUNTS, *MEDIANS])
    def test_none_becomes_the_default(self, name: str) -> None:
        """Check that giving ``None`` for a field gives its default.

        Args:
            name (str): The name of the field.
        """
        values: Dict[str, JsonValue] = {name: None}
        assert getattr(self.model().model_validate(values), name) == getattr(self.model()(), name)

    def test_a_kind_is_stripped(self) -> None:
        """Check that the spaces and line break around the kind are removed."""
        assert self.model().model_validate({"kind": "  bugfix \n"}).kind == "bugfix"

    @pytest.mark.parametrize("name", COUNTS)
    @pytest.mark.parametrize("value", [-1, True, "3", 1.5, [1]])
    def test_a_count_that_is_not_a_whole_number_from_zero_is_refused(self, name: str, value: JsonValue) -> None:
        """Check that a negative number, a boolean, a text, a fraction or a list is refused for a count.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(self.error(self.exception_name(name))) as raised:
            self.model().model_validate(values)
        assert isinstance(raised.value, self.error("SEInvalidQualityTotalsException"))

    @pytest.mark.parametrize("name", MEDIANS)
    @pytest.mark.parametrize("value", [True, "3.5", [1.5]])
    def test_a_median_that_is_not_a_number_is_refused(self, name: str, value: JsonValue) -> None:
        """Check that a boolean, a text or a list is refused for a median, with the exception of its field.

        Args:
            name (str): The name of the field.
            value (JsonValue): The bad value.
        """
        values: Dict[str, JsonValue] = {name: value}
        with pytest.raises(self.error(self.exception_name(name))) as raised:
            self.model().model_validate(values)
        assert isinstance(raised.value, self.error("SEInvalidQualityTotalsException"))

    @pytest.mark.parametrize("value", ["", "   ", 5, True, ["a"]])
    def test_a_kind_that_is_not_a_text_is_refused(self, value: JsonValue) -> None:
        """Check that a blank text, a number, a boolean or a list is refused for the kind.

        Args:
            value (JsonValue): The bad value.
        """
        values: Dict[str, JsonValue] = {"kind": value}
        with pytest.raises(self.error("SEQualityTotalsInvalidKind")) as raised:
            self.model().model_validate(values)
        assert isinstance(raised.value, self.error("SEInvalidQualityTotalsException"))

    @pytest.mark.parametrize("name", ["kind", *COUNTS, *MEDIANS])
    def test_every_field_exception_shares_the_model_base(self, name: str) -> None:
        """Check that the exception of each field is a subclass of the model base exception.

        Args:
            name (str): The name of the field.
        """
        assert issubclass(self.error(self.exception_name(name)), self.error("SEInvalidQualityTotalsException"))

    def test_the_model_is_frozen(self) -> None:
        """Check that assigning a count of the frozen model raises a validation error."""
        totals = self.model()()
        with pytest.raises(ValidationError):
            totals.run_count = 3

    def test_rejects_unknown_keys(self) -> None:
        """Check that an unknown key is refused."""
        with pytest.raises(ValidationError):
            self.model().model_validate({"unknown": 1})

    def test_round_trip(self) -> None:
        """Check that the totals are rebuilt equal from their dictionary and from their JSON."""
        totals = self.model().model_validate({"kind": "bugfix", "run_count": 4, "triage_median_h": 2.5})
        assert self.model().model_validate(totals.model_dump()) == totals
        assert self.model().model_validate_json(totals.model_dump_json()) == totals
