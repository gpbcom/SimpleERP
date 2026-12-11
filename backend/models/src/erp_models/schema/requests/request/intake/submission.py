from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.record_id import RecordId
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.request.intake.exceptions import (
    SEIntakeSubmissionInvalidCompanySectors,
    SEIntakeSubmissionInvalidExamples,
    SEIntakeSubmissionInvalidSecurity,
    SEIntakeSubmissionInvalidSubmissionId,
)


class IntakeSubmission(FrozenErpModel):
    """What the customer's SimpleERP sends to the intake API (UC-F25-01, UC-F25-02).

    Attributes:
        SUBMISSION_ID_PATTERN (re.Pattern[str]): Letters, digits and ``-``, one to 64 characters.
        SECTOR_PATTERN (re.Pattern[str]): The shape of a sector code, ``SC`` and two digits.
        submission_id (RecordId): The identifier the app gives the submission, which names its stored file.
        request (BugOrFeatureRequest): The bug or feature itself (E-F25-01).
        examples (List[str]): Examples the customer gives of what they expect.
        security (bool): Whether the customer marks it as a security report.
        company_sectors (List[str]): The sectors of the customer company, used to spot health data (BR-F25-13).
        screenshot (Optional[MaskedScreenshot]): The masked screenshot, if the customer attached one.

    Notes:
        - **It holds personal data, so no value of it is ever logged.**
        - ``submission_id`` is restricted because it names a file: no separator or dot can get in.
    """

    SUBMISSION_ID_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"[A-Za-z0-9-]{1,64}")
    SECTOR_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"SC[0-9]{2}")

    model_config = ConfigDict(extra="forbid", frozen=True)

    submission_id: RecordId = Field(description="The identifier of the submission, which names its stored file.")
    request: BugOrFeatureRequest = Field(description="The bug or feature the customer reports.")
    examples: List[str] = Field(default_factory=list, description="Examples of what the customer expects.")
    security: bool = Field(default=False, description="Whether the customer marks it as a security report.")
    company_sectors: List[str] = Field(default_factory=list, description="The sector codes of the customer company.")
    screenshot: Optional[MaskedScreenshot] = Field(default=None, description="The masked screenshot, if attached.")

    ##############
    # Validators #
    ##############

    @field_validator("submission_id", mode="before")
    def validate_submission_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``submission_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped identifier.

        Raises:
            SEIntakeSubmissionInvalidSubmissionId: When it is not one to 64 letters, digits or ``-``.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not cls.SUBMISSION_ID_PATTERN.fullmatch(text.strip()):
            raise SEIntakeSubmissionInvalidSubmissionId(
                f"Invalid submission_id: {value!r}. "  # noqa: E501
                "Must be one to 64 letters, digits or hyphens."
            )
        return text.strip()

    @field_validator("examples", mode="before")
    def validate_examples(cls, value: JsonValue) -> JsonValue:
        """Validate ``examples``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped examples, or the default when ``None``.

        Raises:
            SEIntakeSubmissionInvalidExamples: When it is not a list of non-empty texts.
        """
        if value is None:
            return cls.model_fields["examples"].get_default(call_default_factory=True)
        if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
            raise SEIntakeSubmissionInvalidExamples(
                f"Invalid examples: {value!r}. "  # noqa: E501
                "Must be a list of non-empty texts."
            )
        return [str(item).strip() for item in value]

    @field_validator("security", mode="before")
    def validate_security(cls, value: JsonValue) -> JsonValue:
        """Validate ``security``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default when ``None``.

        Raises:
            SEIntakeSubmissionInvalidSecurity: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["security"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEIntakeSubmissionInvalidSecurity(
                f"Invalid security: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @field_validator("company_sectors", mode="before")
    def validate_company_sectors(cls, value: JsonValue) -> JsonValue:
        """Validate ``company_sectors``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The sector codes, or the default when ``None``.

        Raises:
            SEIntakeSubmissionInvalidCompanySectors: When it is not a list of codes such as ``SC09``.
        """
        if value is None:
            return cls.model_fields["company_sectors"].get_default(call_default_factory=True)
        if not isinstance(value, list) or any(
            not isinstance(item, str) or not cls.SECTOR_PATTERN.fullmatch(item) for item in value
        ):
            raise SEIntakeSubmissionInvalidCompanySectors(
                f"Invalid company_sectors: {value!r}. "  # noqa: E501
                "Must be a list of sector codes such as SC09."
            )
        return value

    @field_validator("screenshot", mode="before")
    def validate_screenshot(cls, value: JsonValue) -> JsonValue:
        """Validate ``screenshot``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The screenshot, or the default when ``None``.
        """
        if value is None:
            return cls.model_fields["screenshot"].get_default(call_default_factory=True)
        return value
