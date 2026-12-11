from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import ClassVar, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.exceptions import (
    SEBudgetNoticeInvalidAmountEur,
    SEBudgetNoticeInvalidNoticeKind,
    SEBudgetNoticeInvalidRaisedAt,
    SEBudgetNoticeInvalidRecipients,
    SEBudgetNoticeInvalidRequest,
    SEBudgetNoticeInvalidSpentEur,
    SEBudgetNoticeInvalidThresholdPct,
)


class BudgetNotice(FrozenErpModel):
    """A notice raised to the maintainers when a request nears or reaches its budget (D398, UC-F25-18, D587).

    Attributes:
        request (int): The number of the request.
        notice_kind (BudgetNoticeKind): A warning or a budget reached.
        threshold_pct (int): The threshold crossed, in percent.
        spent_eur (Decimal): What the request had cost, in euros.
        amount_eur (Decimal): The budget, in euros.
        raised_at (datetime): When the notice was raised.
        recipients (str): Who receives it, always the maintainers.
        REQUEST_MIN (int): The lowest request number.
        THRESHOLD_PCT_MIN (int): The lowest threshold.
        THRESHOLD_PCT_MAX (int): The highest threshold.
        SPENT_EUR_MIN (Decimal): The lowest spend.
        AMOUNT_EUR_MIN (Decimal): The lowest budget, one cent.
        RECIPIENTS_DEFAULT (str): The only recipients, the maintainers.

    Notes:
        - **The stored lines keep the keys ``request`` and ``notice_kind``**: ``model_dump`` writes the field names,
          and the API answers their serialisation aliases, ``request_id`` and ``kind`` (D587).
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1
    THRESHOLD_PCT_MIN: ClassVar[int] = 1
    THRESHOLD_PCT_MAX: ClassVar[int] = 100
    SPENT_EUR_MIN: ClassVar[Decimal] = Decimal("0")
    AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal("0.01")
    RECIPIENTS_DEFAULT: ClassVar[str] = "maintainers"

    request: int = Field(serialization_alias="request_id", description="The number of the request.")
    notice_kind: BudgetNoticeKind = Field(serialization_alias="kind", description="A warning or a budget reached.")
    threshold_pct: int = Field(description="The threshold crossed, in percent.")
    spent_eur: Decimal = Field(description="What the request had cost, in euros.")
    amount_eur: Decimal = Field(description="The budget, in euros.")
    raised_at: datetime = Field(description="When the notice was raised.")
    recipients: str = Field(default=RECIPIENTS_DEFAULT, description="Who receives the notice.")

    ##############
    # Validators #
    ##############

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEBudgetNoticeInvalidRequest: When it is not a whole number of at least ``REQUEST_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEBudgetNoticeInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.REQUEST_MIN}."
            )
        return value

    @field_validator("notice_kind", mode="before")
    def validate_notice_kind(cls, value: JsonValue) -> Union[BudgetNoticeKind, str]:
        """Validate ``notice_kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[BudgetNoticeKind, str]: The member or its value.

        Raises:
            SEBudgetNoticeInvalidNoticeKind: When it is not a ``BudgetNoticeKind``.
        """
        if isinstance(value, BudgetNoticeKind):
            return value
        if not isinstance(value, str) or value.strip() not in {member.value for member in BudgetNoticeKind}:
            raise SEBudgetNoticeInvalidNoticeKind(
                f"Invalid notice_kind: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in BudgetNoticeKind]}."
            )
        return value.strip()

    @field_validator("threshold_pct", mode="before")
    def validate_threshold_pct(cls, value: JsonValue) -> JsonValue:
        """Validate ``threshold_pct``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEBudgetNoticeInvalidThresholdPct: When it is not a whole number
                from ``THRESHOLD_PCT_MIN`` to ``THRESHOLD_PCT_MAX``.
        """
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not cls.THRESHOLD_PCT_MIN <= value <= cls.THRESHOLD_PCT_MAX
        ):
            raise SEBudgetNoticeInvalidThresholdPct(
                f"Invalid threshold_pct: {value!r}. "  # noqa: E501
                f"Must be a whole number from {cls.THRESHOLD_PCT_MIN} to {cls.THRESHOLD_PCT_MAX}."
            )
        return value

    @field_validator("spent_eur", mode="before")
    def validate_spent_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``spent_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The amount, as a ``Decimal``.

        Raises:
            SEBudgetNoticeInvalidSpentEur: When it is not a finite number of at least ``SPENT_EUR_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEBudgetNoticeInvalidSpentEur(
                f"Invalid spent_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.SPENT_EUR_MIN}."
            )
        try:
            amount = Decimal(str(value).strip())
            if not amount.is_finite() or amount < cls.SPENT_EUR_MIN:
                raise ValueError
        except (InvalidOperation, ValueError) as error:
            raise SEBudgetNoticeInvalidSpentEur(
                f"Invalid spent_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.SPENT_EUR_MIN}."
            ) from error
        return amount

    @field_validator("amount_eur", mode="before")
    def validate_amount_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``amount_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The amount, as a ``Decimal``.

        Raises:
            SEBudgetNoticeInvalidAmountEur: When it is not a finite number of at least ``AMOUNT_EUR_MIN``
                with at most two decimals.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEBudgetNoticeInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.AMOUNT_EUR_MIN} with at most two decimals."
            )
        try:
            amount = Decimal(str(value).strip())
            if not amount.is_finite() or amount < cls.AMOUNT_EUR_MIN:
                raise ValueError
            if amount != amount.quantize(Decimal("0.01")):
                raise ValueError
        except (InvalidOperation, ValueError) as error:
            raise SEBudgetNoticeInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.AMOUNT_EUR_MIN} with at most two decimals."
            ) from error
        return amount

    @field_validator("raised_at", mode="before")
    def validate_raised_at(cls, value: JsonValue) -> datetime:
        """Validate ``raised_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            datetime: The moment, as a ``datetime`` with its time zone.

        Raises:
            SEBudgetNoticeInvalidRaisedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEBudgetNoticeInvalidRaisedAt(
                    f"Invalid raised_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEBudgetNoticeInvalidRaisedAt(
                f"Invalid raised_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("recipients", mode="before")
    def validate_recipients(cls, value: JsonValue) -> JsonValue:
        """Validate ``recipients``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The recipients, or ``RECIPIENTS_DEFAULT`` when none is given.

        Raises:
            SEBudgetNoticeInvalidRecipients: When it is not ``RECIPIENTS_DEFAULT``.
        """
        if value is None:
            return cls.RECIPIENTS_DEFAULT
        if not isinstance(value, str) or value.strip() != cls.RECIPIENTS_DEFAULT:
            raise SEBudgetNoticeInvalidRecipients(
                f"Invalid recipients: {value!r}. "  # noqa: E501
                f"Must be {cls.RECIPIENTS_DEFAULT!r}."
            )
        return value.strip()
