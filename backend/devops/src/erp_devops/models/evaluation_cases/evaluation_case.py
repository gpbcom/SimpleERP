from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_devops.models.audit.audit_entry import AuditEntry
from erp_devops.models.evaluation_cases.exceptions.evaluation_case_exceptions import (
    SEEvaluationCaseInvalidApprovedFirstTime,
    SEEvaluationCaseInvalidCandidateCommitsRejected,
    SEEvaluationCaseInvalidFirstCandidatePassed,
    SEEvaluationCaseInvalidKind,
    SEEvaluationCaseInvalidReleasedAt,
    SEEvaluationCaseInvalidRequestedAt,
    SEEvaluationCaseInvalidRequestId,
    SEEvaluationCaseInvalidRevisionRuns,
    SEEvaluationCaseInvalidSpecChecksPassed,
    SEEvaluationCaseInvalidSpecChecksRun,
    SEEvaluationCaseInvalidUserTicketAt,
)


class EvaluationCase(BaseModel):
    """One request followed from its arrival to its release, the raw input of the quality figures (UC-F25-19).

    Attributes:
        REQUEST_ID_MIN (int): The smallest request number.
        COUNT_MIN (int): The smallest count.
        request_id (int): The number of the request.
        kind (str): The kind of request.
        requested_at (datetime): When the request arrived, timezone-aware.
        user_ticket_at (Optional[datetime]): When its user ticket was created.
        released_at (Optional[datetime]): When it was released, or ``None`` while it is not.
        approved_first_time (Optional[bool]): Whether the person approved the first candidate.
        candidate_commits_rejected (Optional[int]): How many candidate commits were rejected.
        first_candidate_passed (Optional[bool]): Whether the first candidate passed verification.
        spec_checks_run (int): How many spec checks ran on its spec pull request (BR-F25-16).
        spec_checks_passed (int): How many of them passed.
        revision_runs (int): How many revision runs it took.

    Notes:
        - A date is accepted as a timezone-aware ``datetime`` or as ISO 8601 text with its offset.
        - **A user ticket or a release dated before the request, and more spec checks passed than run, are
          refused**, as they would distort the figures.
    """

    REQUEST_ID_MIN: ClassVar[int] = 1
    COUNT_MIN: ClassVar[int] = 0

    model_config = ConfigDict(extra="forbid", frozen=True)

    request_id: int = Field(description="The number of the request.")
    kind: str = Field(description="The kind of request.")
    requested_at: datetime = Field(description="When the request arrived, timezone-aware.")
    user_ticket_at: Optional[datetime] = Field(default=None, description="When its user ticket was created.")
    released_at: Optional[datetime] = Field(default=None, description="When it was released.")
    approved_first_time: Optional[bool] = Field(default=None, description="Whether the first candidate was approved.")
    candidate_commits_rejected: Optional[int] = Field(default=None, description="How many candidates were rejected.")
    first_candidate_passed: Optional[bool] = Field(default=None, description="Whether the first candidate passed.")
    spec_checks_run: int = Field(default=0, description="How many spec checks ran.")
    spec_checks_passed: int = Field(default=0, description="How many spec checks passed.")
    revision_runs: int = Field(default=0, description="How many revision runs it took.")

    ##############
    # Validators #
    ##############

    @field_validator("request_id", mode="before")
    def validate_request_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``request_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number.

        Raises:
            SEEvaluationCaseInvalidRequestId: When it is not an integer of ``REQUEST_ID_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_ID_MIN:
            raise SEEvaluationCaseInvalidRequestId(
                f"Invalid request_id: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_ID_MIN} or more."
            )
        return value

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped kind.

        Raises:
            SEEvaluationCaseInvalidKind: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEEvaluationCaseInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("requested_at", mode="before")
    def validate_requested_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``requested_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date.

        Raises:
            SEEvaluationCaseInvalidRequestedAt: When it is not a timezone-aware date.
        """
        parsed = AuditEntry.aware_date(value)
        if parsed is None:
            raise SEEvaluationCaseInvalidRequestedAt(
                f"Invalid requested_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("user_ticket_at", mode="before")
    def validate_user_ticket_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``user_ticket_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidUserTicketAt: When it is not a timezone-aware date.
        """
        if value is None:
            return cls.model_fields["user_ticket_at"].get_default(call_default_factory=True)
        parsed = AuditEntry.aware_date(value)
        if parsed is None:
            raise SEEvaluationCaseInvalidUserTicketAt(
                f"Invalid user_ticket_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("released_at", mode="before")
    def validate_released_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``released_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidReleasedAt: When it is not a timezone-aware date.
        """
        if value is None:
            return cls.model_fields["released_at"].get_default(call_default_factory=True)
        parsed = AuditEntry.aware_date(value)
        if parsed is None:
            raise SEEvaluationCaseInvalidReleasedAt(
                f"Invalid released_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("approved_first_time", mode="before")
    def validate_approved_first_time(cls, value: JsonValue) -> JsonValue:
        """Validate ``approved_first_time``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidApprovedFirstTime: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["approved_first_time"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEEvaluationCaseInvalidApprovedFirstTime(
                f"Invalid approved_first_time: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @field_validator("candidate_commits_rejected", mode="before")
    def validate_candidate_commits_rejected(cls, value: JsonValue) -> JsonValue:
        """Validate ``candidate_commits_rejected``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidCandidateCommitsRejected: When it is not an integer of ``COUNT_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["candidate_commits_rejected"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.COUNT_MIN:
            raise SEEvaluationCaseInvalidCandidateCommitsRejected(
                f"Invalid candidate_commits_rejected: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.COUNT_MIN} or more."
            )
        return value

    @field_validator("first_candidate_passed", mode="before")
    def validate_first_candidate_passed(cls, value: JsonValue) -> JsonValue:
        """Validate ``first_candidate_passed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidFirstCandidatePassed: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["first_candidate_passed"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEEvaluationCaseInvalidFirstCandidatePassed(
                f"Invalid first_candidate_passed: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @field_validator("spec_checks_run", mode="before")
    def validate_spec_checks_run(cls, value: JsonValue) -> JsonValue:
        """Validate ``spec_checks_run``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidSpecChecksRun: When it is not an integer of ``COUNT_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["spec_checks_run"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.COUNT_MIN:
            raise SEEvaluationCaseInvalidSpecChecksRun(
                f"Invalid spec_checks_run: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.COUNT_MIN} or more."
            )
        return value

    @field_validator("spec_checks_passed", mode="before")
    def validate_spec_checks_passed(cls, value: JsonValue) -> JsonValue:
        """Validate ``spec_checks_passed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidSpecChecksPassed: When it is not an integer of ``COUNT_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["spec_checks_passed"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.COUNT_MIN:
            raise SEEvaluationCaseInvalidSpecChecksPassed(
                f"Invalid spec_checks_passed: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.COUNT_MIN} or more."
            )
        return value

    @field_validator("revision_runs", mode="before")
    def validate_revision_runs(cls, value: JsonValue) -> JsonValue:
        """Validate ``revision_runs``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEEvaluationCaseInvalidRevisionRuns: When it is not an integer of ``COUNT_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["revision_runs"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.COUNT_MIN:
            raise SEEvaluationCaseInvalidRevisionRuns(
                f"Invalid revision_runs: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.COUNT_MIN} or more."
            )
        return value

    @model_validator(mode="after")
    def validate_order_and_checks(self) -> EvaluationCase:
        """Validate the fields that depend on each other.

        Returns:
            EvaluationCase: The case itself.

        Raises:
            SEEvaluationCaseInvalidUserTicketAt: When the user ticket is dated before the request.
            SEEvaluationCaseInvalidReleasedAt: When the release is dated before the request.
            SEEvaluationCaseInvalidSpecChecksPassed: When more spec checks passed than ran.
        """
        if self.user_ticket_at is not None and self.user_ticket_at < self.requested_at:
            raise SEEvaluationCaseInvalidUserTicketAt(
                f"Invalid user_ticket_at: {self.user_ticket_at!r}. "  # noqa: E501
                "Must not be before requested_at."
            )
        if self.released_at is not None and self.released_at < self.requested_at:
            raise SEEvaluationCaseInvalidReleasedAt(
                f"Invalid released_at: {self.released_at!r}. "  # noqa: E501
                "Must not be before requested_at."
            )
        if self.spec_checks_passed > self.spec_checks_run:
            raise SEEvaluationCaseInvalidSpecChecksPassed(
                f"Invalid spec_checks_passed: {self.spec_checks_passed!r}. "  # noqa: E501
                f"Must be at most spec_checks_run, {self.spec_checks_run}."
            )
        return self
