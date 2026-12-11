from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_models.base.exceptions import SETextGuardNulCharacter


class TextGuard:
    """The guard that refuses the NUL character, which PostgreSQL cannot store in a text.

    Attributes:
        NUL (str): The refused character.

    Notes:
        - The guard is written once and called by ``ErpModel`` and by the ``RootModel`` of free-form documents.
        - **The message never quotes the text**, which may be a secret.
    """

    NUL: ClassVar[str] = chr(0)

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    @classmethod
    def refuse_nul(cls, value: JsonValue) -> JsonValue:
        """Refuse a value that holds the NUL character, in a text, a list or a mapping, keys included.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, unchanged.

        Raises:
            SETextGuardNulCharacter: When a text of the value holds the NUL character.
        """
        if isinstance(value, str):
            if cls.NUL in value:
                raise SETextGuardNulCharacter("Invalid text: it holds the NUL character.")
        elif isinstance(value, list):
            for item in value:
                cls.refuse_nul(item)
        elif isinstance(value, dict):
            for key, item in value.items():
                cls.refuse_nul(key)
                cls.refuse_nul(item)
        return value
