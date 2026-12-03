from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.bug_or_feature_requests.exceptions.bug_or_feature_request_exceptions import (
    SEBugOrFeatureRequestInvalidCompany,
    SEBugOrFeatureRequestInvalidKind,
    SEBugOrFeatureRequestInvalidReporter,
    SEBugOrFeatureRequestInvalidText,
)
from erp_devops.models.requests.enums import RequestKind


class BugOrFeatureRequest(BaseModel):
    """A bug or a feature a customer sends to the maintainers (E-F25-01).

    Attributes:
        company (str): The customer company that sends the request.
        reporter (str): The person of that company who reports it.
        kind (RequestKind): Whether it is a bug or a feature.
        text (str): What the customer wrote.

    Notes:
        - **It holds personal data, so no value of it is ever logged.**
        - One user feature becomes one ticket (BR-F25-02).
    """

    model_config = ConfigDict(extra="forbid")

    company: str = Field(description="The customer company that sends the request.")
    reporter: str = Field(description="The person of that company who reports it.")
    kind: RequestKind = Field(description="Whether the request is a bug or a feature.")
    text: str = Field(description="What the customer wrote.")

    ##############
    # Validators #
    ##############

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEBugOrFeatureRequestInvalidCompany: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEBugOrFeatureRequestInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("reporter", mode="before")
    def validate_reporter(cls, value: JsonValue) -> JsonValue:
        """Validate ``reporter``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEBugOrFeatureRequestInvalidReporter: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEBugOrFeatureRequestInvalidReporter(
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
            JsonValue: The kind, as a ``RequestKind`` or its value.

        Raises:
            SEBugOrFeatureRequestInvalidKind: When it is not one of the kinds.
        """
        if isinstance(value, RequestKind):
            return value
        if not isinstance(value, str) or value not in {kind.value for kind in RequestKind}:
            raise SEBugOrFeatureRequestInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(kind.value for kind in RequestKind)}."
            )
        return value

    @field_validator("text", mode="before")
    def validate_text(cls, value: JsonValue) -> JsonValue:
        """Validate ``text``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEBugOrFeatureRequestInvalidText: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEBugOrFeatureRequestInvalidText(
                f"Invalid text: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()
