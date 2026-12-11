from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional, Type

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.agent.exceptions import (
    SEInvalidQualityTotalsException,
    SEQualityTotalsInvalidApprovalKnown,
    SEQualityTotalsInvalidApprovalYes,
    SEQualityTotalsInvalidCaseCount,
    SEQualityTotalsInvalidChecksCases,
    SEQualityTotalsInvalidChecksPassed,
    SEQualityTotalsInvalidChecksRun,
    SEQualityTotalsInvalidFirstKnown,
    SEQualityTotalsInvalidFirstYes,
    SEQualityTotalsInvalidKind,
    SEQualityTotalsInvalidRejectedKnown,
    SEQualityTotalsInvalidRejectedSum,
    SEQualityTotalsInvalidRevisionRuns,
    SEQualityTotalsInvalidRunCount,
    SEQualityTotalsInvalidShipKnown,
    SEQualityTotalsInvalidShipMedianH,
    SEQualityTotalsInvalidTriageKnown,
    SEQualityTotalsInvalidTriageMedianH,
)


class QualityTotals(FrozenErpModel):
    """The totals the database sums over the evaluation cases of one kind, or of the whole period (UC-F25-19).

    Attributes:
        COUNT_MIN (int): The smallest count.
        kind (Optional[str]): The kind of request, or ``None`` for the whole period.
        run_count (int): The count ``run_count``.
        case_count (int): The count ``case_count``.
        approval_known (int): The count ``approval_known``.
        approval_yes (int): The count ``approval_yes``.
        triage_known (int): The count ``triage_known``.
        ship_known (int): The count ``ship_known``.
        rejected_known (int): The count ``rejected_known``.
        rejected_sum (int): The count ``rejected_sum``.
        first_known (int): The count ``first_known``.
        first_yes (int): The count ``first_yes``.
        checks_cases (int): The count ``checks_cases``.
        checks_run (int): The count ``checks_run``.
        checks_passed (int): The count ``checks_passed``.
        revision_runs (int): The count ``revision_runs``.
        triage_median_h (Optional[float]): The median in hours, or ``None`` when unknown.
        ship_median_h (Optional[float]): The median in hours, or ``None`` when unknown.

    Notes:
        The database sums and takes the medians, so that no row is read to compute the quality figures (D593).
    """

    COUNT_MIN: ClassVar[int] = 0

    kind: Optional[str] = Field(default=None, description="The kind of request, or null for the whole period.")
    run_count: int = Field(default=0, description="The count ``run_count``.")
    case_count: int = Field(default=0, description="The count ``case_count``.")
    approval_known: int = Field(default=0, description="The count ``approval_known``.")
    approval_yes: int = Field(default=0, description="The count ``approval_yes``.")
    triage_known: int = Field(default=0, description="The count ``triage_known``.")
    ship_known: int = Field(default=0, description="The count ``ship_known``.")
    rejected_known: int = Field(default=0, description="The count ``rejected_known``.")
    rejected_sum: int = Field(default=0, description="The count ``rejected_sum``.")
    first_known: int = Field(default=0, description="The count ``first_known``.")
    first_yes: int = Field(default=0, description="The count ``first_yes``.")
    checks_cases: int = Field(default=0, description="The count ``checks_cases``.")
    checks_run: int = Field(default=0, description="The count ``checks_run``.")
    checks_passed: int = Field(default=0, description="The count ``checks_passed``.")
    revision_runs: int = Field(default=0, description="The count ``revision_runs``.")
    triage_median_h: Optional[float] = Field(default=None, description="The median in hours, or null when unknown.")
    ship_median_h: Optional[float] = Field(default=None, description="The median in hours, or null when unknown.")

    ##############
    # Validators #
    ##############

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidKind: When it is not a non-empty text.
        """
        if value is None:
            return None
        if not isinstance(value, str) or not value.strip():
            raise SEQualityTotalsInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("run_count", mode="before")
    def validate_run_count(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_count``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidRunCount: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("run_count", value, SEQualityTotalsInvalidRunCount)

    @field_validator("case_count", mode="before")
    def validate_case_count(cls, value: JsonValue) -> JsonValue:
        """Validate ``case_count``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidCaseCount: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("case_count", value, SEQualityTotalsInvalidCaseCount)

    @field_validator("approval_known", mode="before")
    def validate_approval_known(cls, value: JsonValue) -> JsonValue:
        """Validate ``approval_known``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidApprovalKnown: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("approval_known", value, SEQualityTotalsInvalidApprovalKnown)

    @field_validator("approval_yes", mode="before")
    def validate_approval_yes(cls, value: JsonValue) -> JsonValue:
        """Validate ``approval_yes``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidApprovalYes: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("approval_yes", value, SEQualityTotalsInvalidApprovalYes)

    @field_validator("triage_known", mode="before")
    def validate_triage_known(cls, value: JsonValue) -> JsonValue:
        """Validate ``triage_known``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidTriageKnown: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("triage_known", value, SEQualityTotalsInvalidTriageKnown)

    @field_validator("ship_known", mode="before")
    def validate_ship_known(cls, value: JsonValue) -> JsonValue:
        """Validate ``ship_known``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidShipKnown: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("ship_known", value, SEQualityTotalsInvalidShipKnown)

    @field_validator("rejected_known", mode="before")
    def validate_rejected_known(cls, value: JsonValue) -> JsonValue:
        """Validate ``rejected_known``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidRejectedKnown: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("rejected_known", value, SEQualityTotalsInvalidRejectedKnown)

    @field_validator("rejected_sum", mode="before")
    def validate_rejected_sum(cls, value: JsonValue) -> JsonValue:
        """Validate ``rejected_sum``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidRejectedSum: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("rejected_sum", value, SEQualityTotalsInvalidRejectedSum)

    @field_validator("first_known", mode="before")
    def validate_first_known(cls, value: JsonValue) -> JsonValue:
        """Validate ``first_known``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidFirstKnown: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("first_known", value, SEQualityTotalsInvalidFirstKnown)

    @field_validator("first_yes", mode="before")
    def validate_first_yes(cls, value: JsonValue) -> JsonValue:
        """Validate ``first_yes``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidFirstYes: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("first_yes", value, SEQualityTotalsInvalidFirstYes)

    @field_validator("checks_cases", mode="before")
    def validate_checks_cases(cls, value: JsonValue) -> JsonValue:
        """Validate ``checks_cases``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidChecksCases: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("checks_cases", value, SEQualityTotalsInvalidChecksCases)

    @field_validator("checks_run", mode="before")
    def validate_checks_run(cls, value: JsonValue) -> JsonValue:
        """Validate ``checks_run``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidChecksRun: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("checks_run", value, SEQualityTotalsInvalidChecksRun)

    @field_validator("checks_passed", mode="before")
    def validate_checks_passed(cls, value: JsonValue) -> JsonValue:
        """Validate ``checks_passed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidChecksPassed: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("checks_passed", value, SEQualityTotalsInvalidChecksPassed)

    @field_validator("revision_runs", mode="before")
    def validate_revision_runs(cls, value: JsonValue) -> JsonValue:
        """Validate ``revision_runs``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEQualityTotalsInvalidRevisionRuns: When it is not an integer of ``COUNT_MIN`` or more.
        """
        return cls._count("revision_runs", value, SEQualityTotalsInvalidRevisionRuns)

    @field_validator("triage_median_h", mode="before")
    def validate_triage_median_h(cls, value: JsonValue) -> JsonValue:
        """Validate ``triage_median_h``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or ``None`` when there is none.

        Raises:
            SEQualityTotalsInvalidTriageMedianH: When it is not a number.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise SEQualityTotalsInvalidTriageMedianH(
                f"Invalid triage_median_h: {value!r}. "  # noqa: E501
                "Must be a number."
            )
        return value

    @field_validator("ship_median_h", mode="before")
    def validate_ship_median_h(cls, value: JsonValue) -> JsonValue:
        """Validate ``ship_median_h``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or ``None`` when there is none.

        Raises:
            SEQualityTotalsInvalidShipMedianH: When it is not a number.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise SEQualityTotalsInvalidShipMedianH(
                f"Invalid ship_median_h: {value!r}. "  # noqa: E501
                "Must be a number."
            )
        return value

    ############################
    # Internal Helpers Methods #
    ############################

    @classmethod
    def _count(cls, name: str, value: JsonValue, error: Type[SEInvalidQualityTotalsException]) -> JsonValue:
        """Check one count.

        Args:
            name (str): The name of the field.
            value (JsonValue): The raw input.
            error (Type[SEInvalidQualityTotalsException]): The exception of the field.

        Returns:
            JsonValue: The number, or the default of the field when ``None``.

        Raises:
            SEInvalidQualityTotalsException: The exception of the field, when the count is below ``COUNT_MIN``.
        """
        if value is None:
            return cls.model_fields[name].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.COUNT_MIN:
            raise error(
                f"Invalid {name}: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.COUNT_MIN} or more."
            )
        return value
