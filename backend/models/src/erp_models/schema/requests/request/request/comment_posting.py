from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.schema.requests.request.request.exceptions import (
    SECommentPostingInvalidText,
)


class CommentPosting(FrozenErpModel):
    """The body of a comment posted on one request.

    Attributes:
        TEXT_MAX (int): The most characters a comment holds.
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        text (str): The comment.
    """

    TEXT_MAX: ClassVar[int] = 2000

    model_config = ConfigDict(extra="forbid", frozen=True)

    text: str = Field(description="The comment.")

    ##############
    # Validators #
    ##############

    @field_validator("text", mode="before")
    def validate_text(cls, value: JsonValue) -> JsonValue:
        """Validate ``text``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SECommentPostingInvalidText: When it is not a text of 1 to ``TEXT_MAX`` characters once stripped.
        """
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.TEXT_MAX:
            raise SECommentPostingInvalidText(
                f"Invalid text: {value!r}. "  # noqa: E501
                f"Must be 1 to {cls.TEXT_MAX} characters."
            )
        return value.strip()
