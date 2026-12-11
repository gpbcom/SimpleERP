from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, JsonValue, model_validator

# First-party imports
from erp_models.base.text_guard import TextGuard


class ErpModel(BaseModel):
    """The base of every shared model.

    Attributes:
        model_config (ConfigDict): Pydantic configuration, which refuses unknown keys.

    Notes:
        - **A text holding the NUL character is refused**, wherever it is in the input, because PostgreSQL cannot
          store it.
    """

    model_config = ConfigDict(extra="forbid")

    @model_validator(mode="before")
    @classmethod
    def refuse_nul_character(cls, value: JsonValue) -> JsonValue:
        """Refuse the NUL character in the raw input.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The input, unchanged.

        Raises:
            SETextGuardNulCharacter: When a text of the input holds the NUL character.
        """
        return TextGuard.refuse_nul(value)
