from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import ClassVar, List, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_devops.models.runs.agent_read import AgentRead
from erp_devops.models.runs.agent_write import AgentWrite
from erp_devops.models.runs.exceptions import (
    SEAgentRunInvalidCostUsd,
    SEAgentRunInvalidCustomerRef,
    SEAgentRunInvalidEndedAt,
    SEAgentRunInvalidInputTokens,
    SEAgentRunInvalidOutputTokens,
    SEAgentRunInvalidReads,
    SEAgentRunInvalidRepository,
    SEAgentRunInvalidRequest,
    SEAgentRunInvalidRunId,
    SEAgentRunInvalidStartedAt,
    SEAgentRunInvalidTurns,
    SEAgentRunInvalidWorkflow,
    SEAgentRunInvalidWrites,
)


class AgentRun(BaseModel):
    """The record of one agent run, metered and audited (E-F25-10, BR-F25-11, UC-F25-17).

    Attributes:
        run_id (str): The identifier of the run.
        repository (str): The repository the run worked on, as owner/name.
        request (int): The number of the request the run served.
        workflow (str): The workflow the run followed.
        customer_ref (Optional[str]): The customer the run served, as a reference.
        started_at (datetime): When the run started.
        ended_at (datetime): When the run ended.
        turns (int): How many turns the agent took.
        input_tokens (int): The input tokens the run used.
        output_tokens (int): The output tokens the run used.
        cost_usd (Decimal): What the run cost, in US dollars.
        reads (List[AgentRead]): What the run read.
        writes (List[AgentWrite]): What the run wrote.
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

    Notes:
        References only are kept, never content.
        No field holds a customer's text, a file's text or a message, so that the record holds no customer data.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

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

    run_id: str = Field(description="The identifier of the run.")
    repository: str = Field(description="The repository the run worked on, as owner/name.")
    request: int = Field(description="The number of the request the run served.")
    workflow: str = Field(description="The workflow the run followed.")
    customer_ref: Optional[str] = Field(
        default=None, description="The customer the run served, as a reference, never a name."
    )
    started_at: datetime = Field(description="When the run started.")
    ended_at: datetime = Field(description="When the run ended.")
    turns: int = Field(description="How many turns the agent took.")
    input_tokens: int = Field(description="The input tokens the run used.")
    output_tokens: int = Field(description="The output tokens the run used.")
    cost_usd: Decimal = Field(description="What the run cost, in US dollars.")
    reads: List[AgentRead] = Field(default_factory=list, description="What the run read, as references.")
    writes: List[AgentWrite] = Field(default_factory=list, description="What the run wrote, as references.")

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
            SEAgentRunInvalidRunId: When it is not a run identifier without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.RUN_ID_MAX
            or re.fullmatch(cls.RUN_ID_PATTERN, value.strip()) is None
        ):
            raise SEAgentRunInvalidRunId(
                f"Invalid run_id: {value!r}. "  # noqa: E501
                f"Must be a run identifier without space of at most {cls.RUN_ID_MAX} characters."
            )
        return value.strip()

    @field_validator("repository", mode="before")
    def validate_repository(cls, value: JsonValue) -> JsonValue:
        """Validate ``repository``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEAgentRunInvalidRepository: When it is not an owner and a name joined by a slash.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.REPOSITORY_MAX
            or re.fullmatch(cls.REPOSITORY_PATTERN, value.strip()) is None
        ):
            raise SEAgentRunInvalidRepository(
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
            SEAgentRunInvalidRequest: When it is not a whole number of at least ``REQUEST_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEAgentRunInvalidRequest(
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
            SEAgentRunInvalidWorkflow: When it is not a workflow name without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.WORKFLOW_MAX
            or re.fullmatch(cls.WORKFLOW_PATTERN, value.strip()) is None
        ):
            raise SEAgentRunInvalidWorkflow(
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
            SEAgentRunInvalidCustomerRef: When it is not a reference without space.
        """
        if value is None:
            return None
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.CUSTOMER_REF_MAX
            or re.fullmatch(cls.CUSTOMER_REF_PATTERN, value.strip()) is None
        ):
            raise SEAgentRunInvalidCustomerRef(
                f"Invalid customer_ref: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.CUSTOMER_REF_MAX} characters."
            )
        return value.strip()

    @field_validator("started_at", mode="before")
    def validate_started_at(cls, value: JsonValue) -> object:
        """Validate ``started_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            object: The moment, as a ``datetime`` with its time zone.

        Raises:
            SEAgentRunInvalidStartedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: object = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEAgentRunInvalidStartedAt(
                    f"Invalid started_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEAgentRunInvalidStartedAt(
                f"Invalid started_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment

    @field_validator("ended_at", mode="before")
    def validate_ended_at(cls, value: JsonValue) -> object:
        """Validate ``ended_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            object: The moment, as a ``datetime`` with its time zone.

        Raises:
            SEAgentRunInvalidEndedAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: object = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEAgentRunInvalidEndedAt(
                    f"Invalid ended_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEAgentRunInvalidEndedAt(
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
            SEAgentRunInvalidTurns: When it is not a whole number of at least ``TURNS_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TURNS_MIN:
            raise SEAgentRunInvalidTurns(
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
            SEAgentRunInvalidInputTokens: When it is not a whole number of at least ``INPUT_TOKENS_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.INPUT_TOKENS_MIN:
            raise SEAgentRunInvalidInputTokens(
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
            SEAgentRunInvalidOutputTokens: When it is not a whole number of at least ``OUTPUT_TOKENS_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.OUTPUT_TOKENS_MIN:
            raise SEAgentRunInvalidOutputTokens(
                f"Invalid output_tokens: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.OUTPUT_TOKENS_MIN}."
            )
        return value

    @field_validator("cost_usd", mode="before")
    def validate_cost_usd(cls, value: JsonValue) -> object:
        """Validate ``cost_usd``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            object: The cost, as a ``Decimal``.

        Raises:
            SEAgentRunInvalidCostUsd: When it is not a finite number of at least ``COST_USD_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEAgentRunInvalidCostUsd(
                f"Invalid cost_usd: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.COST_USD_MIN}."
            )
        try:
            cost = Decimal(str(value).strip())
        except InvalidOperation as error:
            raise SEAgentRunInvalidCostUsd(
                f"Invalid cost_usd: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.COST_USD_MIN}."
            ) from error
        if not cost.is_finite() or cost < cls.COST_USD_MIN:
            raise SEAgentRunInvalidCostUsd(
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
            SEAgentRunInvalidReads: When it is not a list.
        """
        if value is None:
            return []
        if not isinstance(value, list):
            raise SEAgentRunInvalidReads(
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
            SEAgentRunInvalidWrites: When it is not a list.
        """
        if value is None:
            return []
        if not isinstance(value, list):
            raise SEAgentRunInvalidWrites(
                f"Invalid writes: {value!r}. "  # noqa: E501
                "Must be a list."
            )
        return value

    ####################
    # Model validators #
    ####################

    @model_validator(mode="after")
    def validate_ended_after_started(self) -> AgentRun:
        """Check that the run did not end before it started.

        Returns:
            AgentRun: The model, unchanged.

        Raises:
            SEAgentRunInvalidEndedAt: When ``ended_at`` is before ``started_at``.
        """
        if self.ended_at < self.started_at:
            raise SEAgentRunInvalidEndedAt(
                f"Invalid ended_at: {self.ended_at!r}. "  # noqa: E501
                f"Must not be before started_at: {self.started_at!r}."
            )
        return self
