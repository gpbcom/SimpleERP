from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.enums import ReadTarget
from erp_models.schema.requests.github.read.exceptions import (
    SEReadRequestInvalidReference,
    SEReadRequestInvalidRepository,
    SEReadRequestInvalidRequest,
    SEReadRequestInvalidRunCustomerRef,
    SEReadRequestInvalidRunId,
    SEReadRequestInvalidTarget,
    SEReadRequestInvalidTargetCustomerRef,
)


class ReadRequest(FrozenErpModel):
    """A request to read something, which the access guard decides and audits (E-F25-10, BR-F25-04, BR-F25-11).

    Attributes:
        run_id (RecordId): The identifier of the run that asks.
        repository (str): The repository the run works on, as owner/name.
        request (int): The number of the request the run serves.
        run_customer_ref (Optional[RecordId]): The customer the run serves.
        target (ReadTarget): What the run asks to read.
        reference (str): The reference of what is asked.
        target_customer_ref (Optional[RecordId]): The customer whose masked copy is asked.
        RUN_ID_MAX (int): The longest run identifier.
        RUN_ID_PATTERN (str): The shape of a run identifier.
        REPOSITORY_MAX (int): The longest repository.
        REPOSITORY_PATTERN (str): The shape of a repository, owner/name.
        REQUEST_MIN (int): The lowest request number.
        RUN_CUSTOMER_REF_MAX (int): The longest run customer reference.
        RUN_CUSTOMER_REF_PATTERN (str): The shape of a run customer reference.
        REFERENCE_MAX (int): The longest reference.
        REFERENCE_PATTERN (str): The shape of a reference.
        TARGET_CUSTOMER_REF_MAX (int): The longest target customer reference.
        TARGET_CUSTOMER_REF_PATTERN (str): The shape of a target customer reference.

    Notes:
        References only are kept, never content.
        No field holds a customer's text, a file's text or a message, so that the record holds no customer data.
        Whether the read is allowed is decided by the service, not by this model.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    RUN_ID_MAX: ClassVar[int] = 128
    RUN_ID_PATTERN: ClassVar[str] = r"[A-Za-z0-9._:-]+"
    REPOSITORY_MAX: ClassVar[int] = 256
    REPOSITORY_PATTERN: ClassVar[str] = r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"
    REQUEST_MIN: ClassVar[int] = 1
    RUN_CUSTOMER_REF_MAX: ClassVar[int] = 128
    RUN_CUSTOMER_REF_PATTERN: ClassVar[str] = r"\S+"
    REFERENCE_MAX: ClassVar[int] = 512
    REFERENCE_PATTERN: ClassVar[str] = r"\S+"
    TARGET_CUSTOMER_REF_MAX: ClassVar[int] = 128
    TARGET_CUSTOMER_REF_PATTERN: ClassVar[str] = r"\S+"

    run_id: RecordId = Field(description="The identifier of the run that asks.")
    repository: str = Field(description="The repository the run works on, as owner/name.")
    request: int = Field(description="The number of the request the run serves.")
    run_customer_ref: Optional[RecordId] = Field(
        default=None, description="The customer the run serves, as a reference."
    )
    target: ReadTarget = Field(description="What the run asks to read.")
    reference: str = Field(description="The reference of what is asked, never its content.")
    target_customer_ref: Optional[RecordId] = Field(
        default=None, description="The customer whose masked copy is asked, only for a masked copy."
    )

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
            SEReadRequestInvalidRunId: When it is not a run identifier without space.
        """
        text = RecordId.text_of(value)
        if (
            not isinstance(text, str)
            or len(text.strip()) > cls.RUN_ID_MAX
            or re.fullmatch(cls.RUN_ID_PATTERN, text.strip()) is None
        ):
            raise SEReadRequestInvalidRunId(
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
            SEReadRequestInvalidRepository: When it is not an owner and a name joined by a slash.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.REPOSITORY_MAX
            or re.fullmatch(cls.REPOSITORY_PATTERN, value.strip()) is None
        ):
            raise SEReadRequestInvalidRepository(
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
            SEReadRequestInvalidRequest: When it is not a whole number of at least ``REQUEST_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEReadRequestInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.REQUEST_MIN}."
            )
        return value

    @field_validator("run_customer_ref", mode="before")
    def validate_run_customer_ref(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_customer_ref``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped reference, or ``None`` when none is given.

        Raises:
            SEReadRequestInvalidRunCustomerRef: When it is not a reference without space.
        """
        text = RecordId.text_of(value)
        if value is None:
            return None
        if (
            not isinstance(text, str)
            or len(text.strip()) > cls.RUN_CUSTOMER_REF_MAX
            or re.fullmatch(cls.RUN_CUSTOMER_REF_PATTERN, text.strip()) is None
        ):
            raise SEReadRequestInvalidRunCustomerRef(
                f"Invalid run_customer_ref: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.RUN_CUSTOMER_REF_MAX} characters."
            )
        return text.strip()

    @field_validator("target", mode="before")
    def validate_target(cls, value: JsonValue) -> JsonValue:
        """Validate ``target``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``ReadTarget`` or its value.

        Raises:
            SEReadRequestInvalidTarget: When it is not a ``ReadTarget``.
        """
        if isinstance(value, ReadTarget):
            return value
        if not isinstance(value, str) or value not in {member.value for member in ReadTarget}:
            raise SEReadRequestInvalidTarget(
                f"Invalid target: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in ReadTarget)}."
            )
        return value

    @field_validator("reference", mode="before")
    def validate_reference(cls, value: JsonValue) -> JsonValue:
        """Validate ``reference``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEReadRequestInvalidReference: When it is not a reference without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.REFERENCE_MAX
            or re.fullmatch(cls.REFERENCE_PATTERN, value.strip()) is None
        ):
            raise SEReadRequestInvalidReference(
                f"Invalid reference: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.REFERENCE_MAX} characters."
            )
        return value.strip()

    @field_validator("target_customer_ref", mode="before")
    def validate_target_customer_ref(cls, value: JsonValue) -> JsonValue:
        """Validate ``target_customer_ref``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped reference, or ``None`` when none is given.

        Raises:
            SEReadRequestInvalidTargetCustomerRef: When it is not a reference without space.
        """
        text = RecordId.text_of(value)
        if value is None:
            return None
        if (
            not isinstance(text, str)
            or len(text.strip()) > cls.TARGET_CUSTOMER_REF_MAX
            or re.fullmatch(cls.TARGET_CUSTOMER_REF_PATTERN, text.strip()) is None
        ):
            raise SEReadRequestInvalidTargetCustomerRef(
                f"Invalid target_customer_ref: {value!r}. "  # noqa: E501
                f"Must be a reference without space of at most {cls.TARGET_CUSTOMER_REF_MAX} characters."
            )
        return text.strip()

    ####################
    # Model validators #
    ####################

    @model_validator(mode="after")
    def validate_target_customer_ref_matches_target(self) -> ReadRequest:
        """Check that a customer goes with a masked copy, and only with it.

        Returns:
            ReadRequest: The model, unchanged.

        Raises:
            SEReadRequestInvalidTargetCustomerRef: When a masked copy has no customer, or another target has one.
        """
        if (self.target is ReadTarget.MASKED_COPY) != (self.target_customer_ref is not None):
            raise SEReadRequestInvalidTargetCustomerRef(
                f"Invalid target_customer_ref: {self.target_customer_ref!r}. "  # noqa: E501
                f"Must be given for a {ReadTarget.MASKED_COPY.value!r} target, and only for it."
            )
        return self
