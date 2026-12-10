from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.configuration.request.exceptions import (
    SERequestStatusConfigInvalidCommentsPath,
    SERequestStatusConfigInvalidNoticeCatalogPath,
    SERequestStatusConfigInvalidNoticesPath,
    SERequestStatusConfigInvalidOfferChoicesPath,
    SERequestStatusConfigInvalidRatingsPath,
    SERequestStatusConfigInvalidStatusesPath,
    SERequestStatusConfigInvalidStudiedLabel,
    SERequestStatusConfigInvalidVotesPath,
    SERequestStatusConfigInvalidVoteThreshold,
    SERequestStatusConfigInvalidWebhooksPath,
)


class RequestStatusConfig(BaseModel):
    """The vote threshold, the studied label and the files of the request statuses (BR-F25-17, BR-F25-09).

    Attributes:
        VOTE_THRESHOLD_MIN (int): The smallest vote threshold.
        SUFFIX (str): The ending every store path must have, as the files are JSON lines.
        CATALOG_SUFFIX (str): The ending the notice catalogue path must have.
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        vote_threshold (int): The votes past which a declined request, already public, is studied again.
        studied_label (str): The GitHub label that marks a request studied.
        statuses_path (str): The file the request statuses are written to.
        notices_path (str): The file the notices are written to.
        webhooks_path (str): The file the webhooks are written to.
        votes_path (str): The file the votes are written to.
        comments_path (str): The file the comments are written to.
        ratings_path (str): The file the ratings are written to.
        offer_choices_path (str): The file the offer choices are written to.
        notice_catalog_path (str): The catalogue of the notice texts.

    Notes:
        - The paths are relative to the working folder of the service.
        - **The seven ``.jsonl`` paths must differ**, or two stores would write to the same file.
    """

    VOTE_THRESHOLD_MIN: ClassVar[int] = 1
    SUFFIX: ClassVar[str] = ".jsonl"
    CATALOG_SUFFIX: ClassVar[str] = ".yaml"

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    vote_threshold: int = Field(
        default=25, description="The votes past which a declined request, already public, is studied again."
    )
    studied_label: str = Field(default="studied", description="The GitHub label that marks a request studied.")
    statuses_path: str = Field(
        default="data/request-statuses.jsonl", description="The file the statuses are written to."
    )
    notices_path: str = Field(default="data/request-notices.jsonl", description="The file the notices are written to.")
    webhooks_path: str = Field(
        default="data/request-webhooks.jsonl", description="The file the webhooks are written to."
    )
    votes_path: str = Field(default="data/request-votes.jsonl", description="The file the votes are written to.")
    comments_path: str = Field(
        default="data/request-comments.jsonl", description="The file the comments are written to."
    )
    ratings_path: str = Field(default="data/request-ratings.jsonl", description="The file the ratings are written to.")
    offer_choices_path: str = Field(
        default="data/request-offer-choices.jsonl", description="The file the offer choices are written to."
    )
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

    @field_validator("statuses_path", mode="before")
    def validate_statuses_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``statuses_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidStatuses: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["statuses_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SERequestStatusConfigInvalidStatusesPath(
                f"Invalid statuses_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @field_validator("notices_path", mode="before")
    def validate_notices_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``notices_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidNotices: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["notices_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SERequestStatusConfigInvalidNoticesPath(
                f"Invalid notices_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @field_validator("webhooks_path", mode="before")
    def validate_webhooks_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``webhooks_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidWebhooks: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["webhooks_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SERequestStatusConfigInvalidWebhooksPath(
                f"Invalid webhooks_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @field_validator("votes_path", mode="before")
    def validate_votes_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``votes_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidVotes: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["votes_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SERequestStatusConfigInvalidVotesPath(
                f"Invalid votes_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @field_validator("comments_path", mode="before")
    def validate_comments_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``comments_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidCommentsPath: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["comments_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SERequestStatusConfigInvalidCommentsPath(
                f"Invalid comments_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @field_validator("ratings_path", mode="before")
    def validate_ratings_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``ratings_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidRatingsPath: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["ratings_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SERequestStatusConfigInvalidRatingsPath(
                f"Invalid ratings_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @field_validator("offer_choices_path", mode="before")
    def validate_offer_choices_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``offer_choices_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when it is ``None``.

        Raises:
            SERequestStatusConfigInvalidOfferChoicesPath: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["offer_choices_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SERequestStatusConfigInvalidOfferChoicesPath(
                f"Invalid offer_choices_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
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

    @model_validator(mode="after")
    def validate_distinct_paths(self) -> RequestStatusConfig:
        """Validate that the seven ``.jsonl`` paths are distinct.

        Returns:
            RequestStatusConfig: This model.

        Raises:
            SERequestStatusConfigInvalidNoticesPath: When it equals ``statuses_path``.
            SERequestStatusConfigInvalidWebhooksPath: When it equals an earlier path.
            SERequestStatusConfigInvalidVotesPath: When it equals an earlier path.
            SERequestStatusConfigInvalidCommentsPath: When it equals an earlier path.
            SERequestStatusConfigInvalidRatingsPath: When it equals an earlier path.
            SERequestStatusConfigInvalidOfferChoicesPath: When it equals an earlier path.
        """
        if self.notices_path == self.statuses_path:
            raise SERequestStatusConfigInvalidNoticesPath(
                f"Invalid notices_path: {self.notices_path!r}. "  # noqa: E501
                "Must differ from statuses_path."
            )
        if self.webhooks_path in (self.statuses_path, self.notices_path):
            raise SERequestStatusConfigInvalidWebhooksPath(
                f"Invalid webhooks_path: {self.webhooks_path!r}. "  # noqa: E501
                "Must differ from statuses_path and notices_path."
            )
        if self.votes_path in (self.statuses_path, self.notices_path, self.webhooks_path):
            raise SERequestStatusConfigInvalidVotesPath(
                f"Invalid votes_path: {self.votes_path!r}. "  # noqa: E501
                "Must differ from the other paths."
            )
        earlier = (self.statuses_path, self.notices_path, self.webhooks_path, self.votes_path)
        if self.comments_path in earlier:
            raise SERequestStatusConfigInvalidCommentsPath(
                f"Invalid comments_path: {self.comments_path!r}. "  # noqa: E501
                "Must differ from the other paths."
            )
        if self.ratings_path in (*earlier, self.comments_path):
            raise SERequestStatusConfigInvalidRatingsPath(
                f"Invalid ratings_path: {self.ratings_path!r}. "  # noqa: E501
                "Must differ from the other paths."
            )
        if self.offer_choices_path in (*earlier, self.comments_path, self.ratings_path):
            raise SERequestStatusConfigInvalidOfferChoicesPath(
                f"Invalid offer_choices_path: {self.offer_choices_path!r}. "  # noqa: E501
                "Must differ from the other paths."
            )
        return self
