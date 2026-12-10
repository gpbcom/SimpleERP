from __future__ import annotations

# Standard library imports
from typing import ClassVar, List, Optional, Tuple

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.schema.responses.request.request.exceptions import (
    SERequestItemInvalidCaseState,
    SERequestItemInvalidCompany,
    SERequestItemInvalidExamples,
    SERequestItemInvalidIssue,
    SERequestItemInvalidKind,
    SERequestItemInvalidPrivate,
    SERequestItemInvalidReference,
    SERequestItemInvalidReporter,
    SERequestItemInvalidState,
    SERequestItemInvalidStatus,
    SERequestItemInvalidText,
    SERequestItemPrivateWithDetails,
)


class RequestItem(BaseModel):
    """One bug or feature request of the list and of its read by reference (E-F25-01).

    Attributes:
        ISSUE_MIN (int): The smallest ``issue``.
        STATES (Tuple[str, ...]): The lifecycle states of the list (E-F25-01).
        CASE_STATES (Tuple[str, ...]): The states of a security case (E-F25-12).
        reference (RecordId): The reference of the intake receipt.
        company (CompanyId): The customer company that sent the request.
        reporter (str): The person who reported it.
        kind (RequestKind): Whether it is a bug or a feature.
        text (Optional[str]): What the customer wrote, null for a private request.
        status (RequestState): Where the request stands, in plain words (BR-F25-09).
        state (str): The lifecycle state of the list, ``Active`` for a request that is open.
        private (bool): Whether it is a security report, kept private (BR-F25-12).
        issue (Optional[int]): The number of its USER feature issue, null for a private request.
        examples (List[str]): The examples the customer gave, empty for a private request.
        case_state (Optional[str]): The state of its security case, ``reported`` for a private request, else null.

    Notes:
        - **A private request holds no text, no issue and no example**: a security report is never listed or read in
          full (BR-F25-12).
        - The console filters and badges the list on ``state``, ``examples`` and ``case_state``: the keys of this model
          are the keys the console reads, so a field added here is added to its stand-ins too.
    """

    ISSUE_MIN: ClassVar[int] = 1
    STATES: ClassVar[Tuple[str, ...]] = ("Active",)
    CASE_STATES: ClassVar[Tuple[str, ...]] = ("reported", "confirmed", "fixed", "closed")

    model_config = ConfigDict(extra="forbid")

    reference: RecordId = Field(description="The reference of the intake receipt.")
    company: CompanyId = Field(description="The customer company that sent the request.")
    reporter: str = Field(description="The person who reported it.")
    kind: RequestKind = Field(description="Whether it is a bug or a feature.")
    text: Optional[str] = Field(default=None, description="What the customer wrote, null for a private request.")
    status: RequestState = Field(description="Where the request stands, in plain words (BR-F25-09).")
    state: str = Field(default="Active", description="The lifecycle state of the list (E-F25-01).")
    private: bool = Field(default=False, description="Whether it is a security report, kept private (BR-F25-12).")
    issue: Optional[int] = Field(
        default=None, description="The number of its USER feature issue, null for a private request."
    )
    examples: List[str] = Field(
        default_factory=list, description="The examples the customer gave, empty for a private request."
    )
    case_state: Optional[str] = Field(
        default=None, description="The state of its security case (E-F25-12), null unless private."
    )

    ##############
    # Validators #
    ##############

    @field_validator("reference", mode="before")
    def validate_reference(cls, value: JsonValue) -> JsonValue:
        """Validate ``reference``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestItemInvalidReference: When it is not a non-empty text.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestItemInvalidReference(
                f"Invalid reference: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestItemInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestItemInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("reporter", mode="before")
    def validate_reporter(cls, value: JsonValue) -> JsonValue:
        """Validate ``reporter``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestItemInvalidReporter: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SERequestItemInvalidReporter(
                f"Invalid reporter: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``RequestKind`` or its value.

        Raises:
            SERequestItemInvalidKind: When it is not one of the members of ``RequestKind``.
        """
        if isinstance(value, RequestKind):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RequestKind}:
            raise SERequestItemInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in RequestKind)}."
            )
        return value

    @field_validator("text", mode="before")
    def validate_text(cls, value: JsonValue) -> JsonValue:
        """Validate ``text``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestItemInvalidText: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["text"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestItemInvalidText(
                f"Invalid text: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``RequestState`` or its value.

        Raises:
            SERequestItemInvalidStatus: When it is not one of the members of ``RequestState``.
        """
        if isinstance(value, RequestState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RequestState}:
            raise SERequestItemInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in RequestState)}."
            )
        return value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The state, or the default when ``None``.

        Raises:
            SERequestItemInvalidState: When it is not one of ``STATES``.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if not isinstance(value, str) or value not in cls.STATES:
            raise SERequestItemInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {list(cls.STATES)}."
            )
        return value

    @field_validator("private", mode="before")
    def validate_private(cls, value: JsonValue) -> JsonValue:
        """Validate ``private``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default when ``None``.

        Raises:
            SERequestItemInvalidPrivate: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["private"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SERequestItemInvalidPrivate(
                f"Invalid private: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @field_validator("issue", mode="before")
    def validate_issue(cls, value: JsonValue) -> JsonValue:
        """Validate ``issue``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SERequestItemInvalidIssue: When it is not an integer of ``ISSUE_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["issue"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.ISSUE_MIN:
            raise SERequestItemInvalidIssue(
                f"Invalid issue: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.ISSUE_MIN} or more."
            )
        return value

    @field_validator("examples", mode="before")
    def validate_examples(cls, value: JsonValue) -> JsonValue:
        """Validate ``examples``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped examples, or the default when ``None``.

        Raises:
            SERequestItemInvalidExamples: When it is not a list of non-empty texts.
        """
        if value is None:
            return cls.model_fields["examples"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
            raise SERequestItemInvalidExamples(
                f"Invalid examples: {value!r}. "  # noqa: E501
                "Must be a list of non-empty texts."
            )
        return [item.strip() for item in value if isinstance(item, str)]

    @field_validator("case_state", mode="before")
    def validate_case_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``case_state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The case state, or ``None``.

        Raises:
            SERequestItemInvalidCaseState: When it is not one of ``CASE_STATES``.
        """
        if value is None:
            return cls.model_fields["case_state"].get_default(call_default_factory=True)
        if not isinstance(value, str) or value not in cls.CASE_STATES:
            raise SERequestItemInvalidCaseState(
                f"Invalid case_state: {value!r}. "  # noqa: E501
                f"Must be one of {list(cls.CASE_STATES)}."
            )
        return value

    @model_validator(mode="after")
    def validate_private_holds_no_details(self) -> RequestItem:
        """Check that a private request holds no text, issue or example, and the case state of its kind.

        Returns:
            RequestItem: The same model.

        Raises:
            SERequestItemPrivateWithDetails: When it is private and holds a text, an issue or an example.
            SERequestItemInvalidCaseState: When the case state is not ``reported`` for a private request, or is set
                for a public one.
        """
        if self.private and (self.text is not None or self.issue is not None or self.examples):
            raise SERequestItemPrivateWithDetails(
                f"Invalid private: {self.private!r}. "  # noqa: E501
                "Must hold no text, no issue and no example."
            )
        expected = "reported" if self.private else None
        if self.case_state != expected:
            raise SERequestItemInvalidCaseState(
                f"Invalid case_state: {self.case_state!r}. "  # noqa: E501
                f"Must be {expected!r} for this request."
            )
        return self
