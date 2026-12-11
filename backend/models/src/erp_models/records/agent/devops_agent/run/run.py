from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import ClassVar, List, Optional, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import WorkKind
from erp_models.records.agent.devops_agent.run.exceptions import (
    SEDevOpsAgentRunInvalidApprovedFirstTime,
    SEDevOpsAgentRunInvalidCandidatesRejected,
    SEDevOpsAgentRunInvalidCostUsd,
    SEDevOpsAgentRunInvalidCustomerRef,
    SEDevOpsAgentRunInvalidEndedAt,
    SEDevOpsAgentRunInvalidFirstCandidatePassed,
    SEDevOpsAgentRunInvalidInputTokens,
    SEDevOpsAgentRunInvalidOutputTokens,
    SEDevOpsAgentRunInvalidReads,
    SEDevOpsAgentRunInvalidReleasedAt,
    SEDevOpsAgentRunInvalidRepository,
    SEDevOpsAgentRunInvalidRequest,
    SEDevOpsAgentRunInvalidRequestedAt,
    SEDevOpsAgentRunInvalidRevision,
    SEDevOpsAgentRunInvalidRunId,
    SEDevOpsAgentRunInvalidSpecChecksPassed,
    SEDevOpsAgentRunInvalidSpecChecksRun,
    SEDevOpsAgentRunInvalidStartedAt,
    SEDevOpsAgentRunInvalidTurns,
    SEDevOpsAgentRunInvalidUserTicketAt,
    SEDevOpsAgentRunInvalidWorkflow,
    SEDevOpsAgentRunInvalidWorkKind,
    SEDevOpsAgentRunInvalidWrites,
)
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite


class DevOpsAgentRun(FrozenErpModel):
    """The record of one agent run, metered and audited (E-F25-10, BR-F25-11, UC-F25-17).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, the record is frozen and its JSON schema is the
            serialization one, also when the record is a request body.
        run_id (RecordId): The identifier of the run.
        repository (str): The repository the run worked on, as owner/name.
        request (int): The number of the request the run served.
        workflow (str): The workflow the run followed.
        customer_ref (Optional[RecordId]): The customer the run served, as a reference.
        started_at (datetime): When the run started.
        ended_at (datetime): When the run ended.
        turns (int): How many turns the agent took.
        input_tokens (int): The input tokens the run used.
        output_tokens (int): The output tokens the run used.
        cost_usd (Decimal): What the run cost, in US dollars.
        reads (List[DevOpsAgentRead]): What the run read.
        writes (List[DevOpsAgentWrite]): What the run wrote.
        requested_at (Optional[datetime]): When the request was created.
        user_ticket_at (Optional[datetime]): When the USER ticket was created.
        released_at (Optional[datetime]): When the work was released.
        approved_first_time (Optional[bool]): Whether the first draft pull request was approved.
        first_candidate_passed (Optional[bool]): Whether the first candidate passed its checks.
        revision (Optional[bool]): Whether this is a revision run.
        candidates_rejected (int): How many candidate commits were rejected before the draft pull request.
        spec_checks_run (int): How many specification checks ran (BR-F25-16).
        spec_checks_passed (int): How many specification checks passed (BR-F25-16).
        work_kind (Optional[WorkKind]): The kind of work the request asked for.
        RUN_ID_MAX (int): The longest run identifier.
        RUN_ID_PATTERN (str): The shape of a run identifier.
        REPOSITORY_MAX (int): The longest repository.
        REPOSITORY_PATTERN (str): The shape of a repository, owner/name.
        REQUEST_MIN (int): The lowest request number.
        WORKFLOW_MAX (int): The longest workflow name.
        WORKFLOW_PATTERN (str): The shape of a workflow name.
        CUSTOMER_REF_MAX (int): The longest customer reference.
        CUSTOMER_REF_PATTERN (str): The shape of a customer reference.
        TURNS_MIN (int): The fewest turns.
        INPUT_TOKENS_MIN (int): The fewest input tokens.
        OUTPUT_TOKENS_MIN (int): The fewest output tokens.
        COST_USD_MIN (Decimal): The lowest cost.
        CANDIDATES_REJECTED_MIN (int): The fewest rejected candidates.
        SPEC_CHECKS_RUN_MIN (int): The fewest specification checks run.
        SPEC_CHECKS_PASSED_MIN (int): The fewest specification checks passed.

    Notes:
        References only are kept, never content.
        No field holds a customer's text, a file's text or a message, so that the record holds no customer data.
    """

    model_config = ConfigDict(extra="forbid", frozen=True, json_schema_mode_override="serialization")

    RUN_ID_MAX: ClassVar[int] = 128
    RUN_ID_PATTERN: ClassVar[str] = r"[A-Za-z0-9._:-]+"
    REPOSITORY_MAX: ClassVar[int] = 256
    REPOSITORY_PATTERN: ClassVar[str] = r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"
    REQUEST_MIN: ClassVar[int] = 1
    WORKFLOW_MAX: ClassVar[int] = 128
    WORKFLOW_PATTERN: ClassVar[str] = r"\S+"
    CUSTOMER_REF_MAX: ClassVar[int] = 128
    CUSTOMER_REF_PATTERN: ClassVar[str] = r"\S+"
    TURNS_MIN: ClassVar[int] = 0
    INPUT_TOKENS_MIN: ClassVar[int] = 0
    OUTPUT_TOKENS_MIN: ClassVar[int] = 0
    COST_USD_MIN: ClassVar[Decimal] = Decimal("0")
    CANDIDATES_REJECTED_MIN: ClassVar[int] = 0
    SPEC_CHECKS_RUN_MIN: ClassVar[int] = 0
    SPEC_CHECKS_PASSED_MIN: ClassVar[int] = 0

    run_id: RecordId = Field(description="The identifier of the run.")
    repository: str = Field(description="The repository the run worked on, as owner/name.")
    request: int = Field(description="The number of the request the run served.")
    workflow: str = Field(description="The workflow the run followed.")
    customer_ref: Optional[RecordId] = Field(
        default=None, description="The customer the run served, as a reference, never a name."
    )
    started_at: datetime = Field(description="When the run started.")
    ended_at: datetime = Field(description="When the run ended.")
    turns: int = Field(description="How many turns the agent took.")
    input_tokens: int = Field(description="The input tokens the run used.")
    output_tokens: int = Field(description="The output tokens the run used.")
    cost_usd: Decimal = Field(description="What the run cost, in US dollars.")
    reads: List[DevOpsAgentRead] = Field(default_factory=list, description="What the run read, as references.")
    writes: List[DevOpsAgentWrite] = Field(default_factory=list, description="What the run wrote, as references.")
    requested_at: Optional[datetime] = Field(default=None, description="When the request was created.")
    user_ticket_at: Optional[datetime] = Field(default=None, description="When the USER ticket was created.")
    released_at: Optional[datetime] = Field(default=None, description="When the work was released.")
    approved_first_time: Optional[bool] = Field(
        default=None, description="Whether the first draft pull request was approved."
    )
    first_candidate_passed: Optional[bool] = Field(
        default=None, description="Whether the first candidate passed its checks."
    )
    revision: Optional[bool] = Field(default=None, description="Whether this is a revision run.")
    candidates_rejected: int = Field(
        default=0, description="How many candidate commits were rejected before the draft pull request."
    )
    spec_checks_run: int = Field(default=0, description="How many specification checks ran (BR-F25-16).")
    spec_checks_passed: int = Field(default=0, description="How many specification checks passed (BR-F25-16).")
    work_kind: Optional[WorkKind] = Field(default=None, description="The kind of work the request asked for.")

    ##############
    # Validators #
    ##############

    @field_validator("run_id", mode="before")
    def validate_run_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEDevOpsAgentRunInvalidRunId: When it is not a run identifier without space.
        """
        text = RecordId.text_of(value)
        if (
            not isinstance(text, str)
            or len(text.strip()) > cls.RUN_ID_MAX
            or re.fullmatch(cls.RUN_ID_PATTERN, text.strip()) is None
        ):
            raise SEDevOpsAgentRunInvalidRunId(
                f"Invalid run_id: {value!r}. "  # noqa: E501
                f"Must be a run identifier without space of at most {cls.RUN_ID_MAX} characters."
            )
        return text.strip()

    @field_validator("repository", mode="before")
    def validate_repository(cls, value: JsonValue) -> JsonValue:
        """Validate ``repository``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEDevOpsAgentRunInvalidRepository: When it is not an owner and a name joined by a slash.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.REPOSITORY_MAX
            or re.fullmatch(cls.REPOSITORY_PATTERN, value.strip()) is None
        ):
            raise SEDevOpsAgentRunInvalidRepository(
                f"Invalid repository: {value!r}. "  # noqa: E501
                f"Must be an owner and a name joined by a slash of at most {cls.REPOSITORY_MAX} characters."
            )
        return value.strip()

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEDevOpsAgentRunInvalidRequest: When it is not a whole number of at least ``REQUEST_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEDevOpsAgentRunInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.REQUEST_MIN}."
            )
        return value

    @field_validator("workflow", mode="before")
    def validate_workflow(cls, value: JsonValue) -> JsonValue:
        """Validate ``workflow``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEDevOpsAgentRunInvalidWorkflow: When it is not a workflow name without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.WORKFLOW_MAX
            or re.fullmatch(cls.WORKFLOW_PATTERN, value.strip()) is None
        ):
            raise SEDevOpsAgentRunInvalidWorkflow(
                f"Invalid workflow: {value!r}. "  # noqa: E501
                f"Must be a workflow name without space of at most {cls.WORKFLOW_MAX} characters."
            )
        return value.strip()

    @field_validator("customer_ref", mode="before")
    def validate_customer_ref(cls, value: JsonValue) -> JsonValue:
        """Validate ``customer_ref``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped reference, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidCustomerRef: When it is not a reference without space.
        """
        text = RecordId.text_of(value)
        if value is None:
            return None
        if (
            not isinstance(text, str)
            or len(text.strip()) > cls.CUSTOMER_REF_MAX
            or re.fullmatch(cls.CUSTOMER_REF_PATTERN, text.strip()) is None
        ):
            raise SEDevOpsAgentRunInvalidCustomerRef(
                f"Invalid customer_ref: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.CUSTOMER_REF_MAX} characters."
            )
        return text.strip()

    @field_validator("started_at", mode="before")
    def validate_started_at(cls, value: JsonValue) -> datetime:
        """Validate ``started_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            datetime: The moment, as a ``datetime`` with its time zone.

        Raises:
            SEDevOpsAgentRunInvalidStartedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEDevOpsAgentRunInvalidStartedAt(
                    f"Invalid started_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEDevOpsAgentRunInvalidStartedAt(
                f"Invalid started_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("ended_at", mode="before")
    def validate_ended_at(cls, value: JsonValue) -> datetime:
        """Validate ``ended_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            datetime: The moment, as a ``datetime`` with its time zone.

        Raises:
            SEDevOpsAgentRunInvalidEndedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEDevOpsAgentRunInvalidEndedAt(
                    f"Invalid ended_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEDevOpsAgentRunInvalidEndedAt(
                f"Invalid ended_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("turns", mode="before")
    def validate_turns(cls, value: JsonValue) -> JsonValue:
        """Validate ``turns``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEDevOpsAgentRunInvalidTurns: When it is not a whole number of at least ``TURNS_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TURNS_MIN:
            raise SEDevOpsAgentRunInvalidTurns(
                f"Invalid turns: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.TURNS_MIN}."
            )
        return value

    @field_validator("input_tokens", mode="before")
    def validate_input_tokens(cls, value: JsonValue) -> JsonValue:
        """Validate ``input_tokens``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEDevOpsAgentRunInvalidInputTokens: When it is not a whole number of at least ``INPUT_TOKENS_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.INPUT_TOKENS_MIN:
            raise SEDevOpsAgentRunInvalidInputTokens(
                f"Invalid input_tokens: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.INPUT_TOKENS_MIN}."
            )
        return value

    @field_validator("output_tokens", mode="before")
    def validate_output_tokens(cls, value: JsonValue) -> JsonValue:
        """Validate ``output_tokens``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEDevOpsAgentRunInvalidOutputTokens: When it is not a whole number of at least ``OUTPUT_TOKENS_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.OUTPUT_TOKENS_MIN:
            raise SEDevOpsAgentRunInvalidOutputTokens(
                f"Invalid output_tokens: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.OUTPUT_TOKENS_MIN}."
            )
        return value

    @field_validator("cost_usd", mode="before")
    def validate_cost_usd(cls, value: JsonValue) -> Decimal:
        """Validate ``cost_usd``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The cost, as a ``Decimal``.

        Raises:
            SEDevOpsAgentRunInvalidCostUsd: When it is not a finite number of at least ``COST_USD_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEDevOpsAgentRunInvalidCostUsd(
                f"Invalid cost_usd: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.COST_USD_MIN}."
            )
        try:
            cost = Decimal(str(value).strip())
        except InvalidOperation as error:
            raise SEDevOpsAgentRunInvalidCostUsd(
                f"Invalid cost_usd: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.COST_USD_MIN}."
            ) from error
        if not cost.is_finite() or cost < cls.COST_USD_MIN:
            raise SEDevOpsAgentRunInvalidCostUsd(
                f"Invalid cost_usd: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.COST_USD_MIN}."
            )
        return cost

    @field_validator("reads", mode="before")
    def validate_reads(cls, value: JsonValue) -> JsonValue:
        """Validate ``reads``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The list, or an empty one when none is given.

        Raises:
            SEDevOpsAgentRunInvalidReads: When it is not a list.
        """
        if value is None:
            return []
        if not isinstance(value, list):
            raise SEDevOpsAgentRunInvalidReads(
                f"Invalid reads: {value!r}. "  # noqa: E501
                "Must be a list."
            )
        return value

    @field_validator("writes", mode="before")
    def validate_writes(cls, value: JsonValue) -> JsonValue:
        """Validate ``writes``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The list, or an empty one when none is given.

        Raises:
            SEDevOpsAgentRunInvalidWrites: When it is not a list.
        """
        if value is None:
            return []
        if not isinstance(value, list):
            raise SEDevOpsAgentRunInvalidWrites(
                f"Invalid writes: {value!r}. "  # noqa: E501
                "Must be a list."
            )
        return value

    @field_validator("requested_at", mode="before")
    def validate_requested_at(cls, value: JsonValue) -> Optional[datetime]:
        """Validate ``requested_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Optional[datetime]: The moment, as a ``datetime`` with its time zone, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidRequestedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        if value is None:
            return None
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEDevOpsAgentRunInvalidRequestedAt(
                    f"Invalid requested_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEDevOpsAgentRunInvalidRequestedAt(
                f"Invalid requested_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("user_ticket_at", mode="before")
    def validate_user_ticket_at(cls, value: JsonValue) -> Optional[datetime]:
        """Validate ``user_ticket_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Optional[datetime]: The moment, as a ``datetime`` with its time zone, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidUserTicketAt: When it is not a moment in ISO 8601 with a time zone.
        """
        if value is None:
            return None
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEDevOpsAgentRunInvalidUserTicketAt(
                    f"Invalid user_ticket_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEDevOpsAgentRunInvalidUserTicketAt(
                f"Invalid user_ticket_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("released_at", mode="before")
    def validate_released_at(cls, value: JsonValue) -> Optional[datetime]:
        """Validate ``released_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Optional[datetime]: The moment, as a ``datetime`` with its time zone, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidReleasedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        if value is None:
            return None
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEDevOpsAgentRunInvalidReleasedAt(
                    f"Invalid released_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEDevOpsAgentRunInvalidReleasedAt(
                f"Invalid released_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("approved_first_time", mode="before")
    def validate_approved_first_time(cls, value: JsonValue) -> JsonValue:
        """Validate ``approved_first_time``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, unchanged, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidApprovedFirstTime: When it is not a boolean.
        """
        if value is None:
            return None
        if not isinstance(value, bool):
            raise SEDevOpsAgentRunInvalidApprovedFirstTime(
                f"Invalid approved_first_time: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value

    @field_validator("first_candidate_passed", mode="before")
    def validate_first_candidate_passed(cls, value: JsonValue) -> JsonValue:
        """Validate ``first_candidate_passed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, unchanged, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidFirstCandidatePassed: When it is not a boolean.
        """
        if value is None:
            return None
        if not isinstance(value, bool):
            raise SEDevOpsAgentRunInvalidFirstCandidatePassed(
                f"Invalid first_candidate_passed: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value

    @field_validator("revision", mode="before")
    def validate_revision(cls, value: JsonValue) -> JsonValue:
        """Validate ``revision``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, unchanged, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidRevision: When it is not a boolean.
        """
        if value is None:
            return None
        if not isinstance(value, bool):
            raise SEDevOpsAgentRunInvalidRevision(
                f"Invalid revision: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value

    @field_validator("candidates_rejected", mode="before")
    def validate_candidates_rejected(cls, value: JsonValue) -> JsonValue:
        """Validate ``candidates_rejected``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged, or ``CANDIDATES_REJECTED_MIN`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidCandidatesRejected: When it is not a whole number of at least
                ``CANDIDATES_REJECTED_MIN``.
        """
        if value is None:
            return cls.CANDIDATES_REJECTED_MIN
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.CANDIDATES_REJECTED_MIN:
            raise SEDevOpsAgentRunInvalidCandidatesRejected(
                f"Invalid candidates_rejected: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.CANDIDATES_REJECTED_MIN}."
            )
        return value

    @field_validator("spec_checks_run", mode="before")
    def validate_spec_checks_run(cls, value: JsonValue) -> JsonValue:
        """Validate ``spec_checks_run``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged, or ``SPEC_CHECKS_RUN_MIN`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidSpecChecksRun: When it is not a whole number of at least ``SPEC_CHECKS_RUN_MIN``.
        """
        if value is None:
            return cls.SPEC_CHECKS_RUN_MIN
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.SPEC_CHECKS_RUN_MIN:
            raise SEDevOpsAgentRunInvalidSpecChecksRun(
                f"Invalid spec_checks_run: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.SPEC_CHECKS_RUN_MIN}."
            )
        return value

    @field_validator("spec_checks_passed", mode="before")
    def validate_spec_checks_passed(cls, value: JsonValue) -> JsonValue:
        """Validate ``spec_checks_passed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged, or ``SPEC_CHECKS_PASSED_MIN`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidSpecChecksPassed: When it is not a whole number of at least
                ``SPEC_CHECKS_PASSED_MIN``.
        """
        if value is None:
            return cls.SPEC_CHECKS_PASSED_MIN
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.SPEC_CHECKS_PASSED_MIN:
            raise SEDevOpsAgentRunInvalidSpecChecksPassed(
                f"Invalid spec_checks_passed: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.SPEC_CHECKS_PASSED_MIN}."
            )
        return value

    @field_validator("work_kind", mode="before")
    def validate_work_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``work_kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The kind, or ``None`` when none is given.

        Raises:
            SEDevOpsAgentRunInvalidWorkKind: When it is not a ``WorkKind`` value.
        """
        if value is None:
            return None
        if isinstance(value, WorkKind):
            return value
        if not isinstance(value, str) or value not in {kind.value for kind in WorkKind}:
            raise SEDevOpsAgentRunInvalidWorkKind(
                f"Invalid work_kind: {value!r}. "  # noqa: E501
                f"Must be one of {[kind.value for kind in WorkKind]}."
            )
        return value

    ####################
    # Model validators #
    ####################

    @model_validator(mode="after")
    def validate_ended_after_started(self) -> DevOpsAgentRun:
        """Check that the run did not end before it started.

        Returns:
            DevOpsAgentRun: The model, unchanged.

        Raises:
            SEDevOpsAgentRunInvalidEndedAt: When ``ended_at`` is before ``started_at``.
        """
        if self.ended_at < self.started_at:
            raise SEDevOpsAgentRunInvalidEndedAt(
                f"Invalid ended_at: {self.ended_at!r}. "  # noqa: E501
                f"Must not be before started_at: {self.started_at!r}."
            )
        return self

    @model_validator(mode="after")
    def validate_quality_facts(self) -> DevOpsAgentRun:
        """Check the times against the request and the passed checks against the run ones.

        Returns:
            DevOpsAgentRun: The model, unchanged.

        Raises:
            SEDevOpsAgentRunInvalidUserTicketAt: When ``user_ticket_at`` is before ``requested_at``.
            SEDevOpsAgentRunInvalidReleasedAt: When ``released_at`` is before ``requested_at``.
            SEDevOpsAgentRunInvalidSpecChecksPassed: When ``spec_checks_passed`` is above ``spec_checks_run``.
        """
        requested = self.requested_at
        if requested is not None and self.user_ticket_at is not None and self.user_ticket_at < requested:
            raise SEDevOpsAgentRunInvalidUserTicketAt(
                f"Invalid user_ticket_at: {self.user_ticket_at!r}. "  # noqa: E501
                f"Must not be before requested_at: {requested!r}."
            )
        if requested is not None and self.released_at is not None and self.released_at < requested:
            raise SEDevOpsAgentRunInvalidReleasedAt(
                f"Invalid released_at: {self.released_at!r}. "  # noqa: E501
                f"Must not be before requested_at: {requested!r}."
            )
        if self.spec_checks_passed > self.spec_checks_run:
            raise SEDevOpsAgentRunInvalidSpecChecksPassed(
                f"Invalid spec_checks_passed: {self.spec_checks_passed!r}. "  # noqa: E501
                f"Must not be above spec_checks_run: {self.spec_checks_run!r}."
            )
        return self
