from __future__ import annotations

# Standard library imports
from decimal import Decimal, InvalidOperation
from typing import ClassVar, List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.records.spend.cost.run import RunCost
from erp_models.schema.responses.spend.cost.exceptions import (
    SERequestCostsInvalidKinds,
    SERequestCostsInvalidRequestId,
    SERequestCostsInvalidRuns,
    SERequestCostsInvalidTotalEur,
    SERequestCostsTotalMismatch,
)
from erp_models.schema.responses.spend.cost.kind import KindCost


class RequestCosts(BaseModel):
    """What one request cost, per kind of work and per run, as the cost endpoints answer it (UC-F25-18, D587).

    Attributes:
        REQUEST_ID_MIN (int): The lowest request number.
        TOTAL_EUR_MIN (Decimal): The lowest total.
        TOTAL_EUR_PLACES (int): The decimals of a total.
        request_id (int): The number of the request.
        total_eur (Decimal): What the request cost, in euros.
        kinds (List[KindCost]): The cost per kind of work.
        runs (List[RunCost]): The cost of each run.

    Notes:
        **The total must equal the sum of the costs of the runs**, so that the figures of one request agree.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_ID_MIN: ClassVar[int] = 1
    TOTAL_EUR_MIN: ClassVar[Decimal] = Decimal("0")
    TOTAL_EUR_PLACES: ClassVar[int] = 2

    request_id: int = Field(description="The request.")
    total_eur: Decimal = Field(description="What the request cost in total, in euros.")
    kinds: List[KindCost] = Field(default_factory=list, description="The cost of each kind of work.")
    runs: List[RunCost] = Field(default_factory=list, description="The cost of each run.")

    ##############
    # Validators #
    ##############

    @field_validator("request_id", mode="before")
    def validate_request_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``request_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The request number.

        Raises:
            SERequestCostsInvalidRequestId: When it is not an integer of ``REQUEST_ID_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_ID_MIN:
            raise SERequestCostsInvalidRequestId(
                f"Invalid request_id: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_ID_MIN} or more."
            )
        return value

    @field_validator("total_eur", mode="before")
    def validate_total_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``total_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The total, as a ``Decimal``.

        Raises:
            SERequestCostsInvalidTotalEur: When it is not a finite amount of ``TOTAL_EUR_MIN`` or more, with at
                most ``TOTAL_EUR_PLACES`` decimals.
        """
        message = (
            f"Invalid total_eur: {value!r}. "  # noqa: E501
            f"Must be a finite amount of {cls.TOTAL_EUR_MIN} or more with at most {cls.TOTAL_EUR_PLACES} decimals."
        )
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SERequestCostsInvalidTotalEur(message)
        try:
            total = Decimal(str(value).strip())
        except InvalidOperation as error:
            raise SERequestCostsInvalidTotalEur(message) from error
        if not total.is_finite() or total < cls.TOTAL_EUR_MIN or total != round(total, cls.TOTAL_EUR_PLACES):
            raise SERequestCostsInvalidTotalEur(message)
        return total

    @field_validator("kinds", mode="before")
    def validate_kinds(cls, value: JsonValue) -> JsonValue:
        """Validate ``kinds``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The lines, or the default for ``None``.

        Raises:
            SERequestCostsInvalidKinds: When it is not a list of kind costs or of mappings of one.
        """
        if value is None:
            return cls.model_fields["kinds"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(item, (KindCost, dict)) for item in value):
            raise SERequestCostsInvalidKinds(
                f"Invalid kinds: {value!r}. "  # noqa: E501
                "Must be a list of kind costs."
            )
        return value

    @field_validator("runs", mode="before")
    def validate_runs(cls, value: JsonValue) -> JsonValue:
        """Validate ``runs``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The lines, or the default for ``None``.

        Raises:
            SERequestCostsInvalidRuns: When it is not a list of run costs or of mappings of one.
        """
        if value is None:
            return cls.model_fields["runs"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(item, (RunCost, dict)) for item in value):
            raise SERequestCostsInvalidRuns(
                f"Invalid runs: {value!r}. "  # noqa: E501
                "Must be a list of run costs."
            )
        return value

    ####################
    # Model validators #
    ####################

    @model_validator(mode="after")
    def validate_total_matches_runs(self) -> RequestCosts:
        """Check that the total is the sum of the costs of the runs.

        Returns:
            RequestCosts: The model, unchanged.

        Raises:
            SERequestCostsTotalMismatch: When ``total_eur`` differs from the sum of the runs.
        """
        runs_eur = sum((run.cost_eur for run in self.runs), Decimal("0"))
        if runs_eur != self.total_eur:
            raise SERequestCostsTotalMismatch(
                f"Invalid total_eur: {self.total_eur!r}. "  # noqa: E501
                f"Must equal the sum of the costs of the runs: {runs_eur!r}."
            )
        return self
