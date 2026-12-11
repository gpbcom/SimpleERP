from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.request.exceptions import (
    SERequestStatusConfigInvalidNoticeCatalogPath,
    SERequestStatusConfigInvalidStudiedLabel,
    SERequestStatusConfigInvalidVoteThreshold,
)


class RequestStatusConfig(BaseModel):
    """The vote threshold, the studied label and the files of the request statuses (BR-F25-17, BR-F25-09).

    Attributes:
        VOTE_THRESHOLD_MIN (int): The smallest vote threshold.
        CATALOG_SUFFIX (str): The ending the notice catalogue path must have.
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        vote_threshold (int): The votes past which a declined request, already public, is studied again.
        studied_label (str): The GitHub label that marks a request studied.
        notice_catalog_path (str): The catalogue of the notice texts.

    Notes:
        - The paths are relative to the working folder of the service.
        - **The seven ``.jsonl`` paths must differ**, or two stores would write to the same file.
    """

    VOTE_THRESHOLD_MIN: ClassVar[int] = 1
    CATALOG_SUFFIX: ClassVar[str] = ".yaml"

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    vote_threshold: int = Field(
        default=25, description="The votes past which a declined request, already public, is studied again."
    )
    studied_label: str = Field(default="studied", description="The GitHub label that marks a request studied.")
    notice_catalog_path: str = Field(
        default="conf/catalogs/request-notices.yaml", description="The catalogue of the notice texts."
    )

    @field_validator("vote_threshold", mode="before")
    def validate_vote_threshold(cls, value: JsonValue) -> JsonValue:
        """Validate ``vote_threshold``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The threshold, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidVoteThreshold: When it is not an integer of the minimum or more.
        """
        if value is None:
            return cls.model_fields["vote_threshold"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.VOTE_THRESHOLD_MIN:
            raise SERequestStatusConfigInvalidVoteThreshold(
                f"Invalid vote_threshold: {value!r}. "  # noqa: E501
                f"Must be at least {cls.VOTE_THRESHOLD_MIN}."
            )
        return value

    @field_validator("studied_label", mode="before")
    def validate_studied_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``studied_label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidStudiedLabel: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["studied_label"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestStatusConfigInvalidStudiedLabel(
                f"Invalid studied_label: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("notice_catalog_path", mode="before")
    def validate_notice_catalog_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``notice_catalog_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidNoticeCatalogPath: When it is not a non-empty text ending in ``.yaml``.
        """
        if value is None:
            return cls.model_fields["notice_catalog_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.CATALOG_SUFFIX):
            raise SERequestStatusConfigInvalidNoticeCatalogPath(
                f"Invalid notice_catalog_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.CATALOG_SUFFIX!r}."
            )
        return value.strip()
