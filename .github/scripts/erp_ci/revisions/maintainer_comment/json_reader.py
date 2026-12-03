from __future__ import annotations

# Standard library imports
from typing import List

# First-party imports
from erp_ci.models.json_types import JsonTypes


class JsonReader:
    """Read values of a decoded JSON document without trusting its shape."""

    ############################
    # Publicly Exposed Methods #
    ############################

    def get(self, data: JsonTypes.Value, *path: str) -> JsonTypes.Value:
        """Follow ``path`` through nested objects.

        Args:
            data (JsonTypes.Value): The decoded JSON value to start from.
            *path (str): The keys to follow.

        Returns:
            JsonTypes.Value: The value found, or ``None`` when a key is missing or a value is not an object.
        """
        current = data
        for key in path:
            if not isinstance(current, dict):
                return None
            current = current.get(key)
        return current

    def text(self, data: JsonTypes.Value, *path: str) -> str:
        """Return the string at ``path``, or an empty string.

        Args:
            data (JsonTypes.Value): The decoded JSON value to start from.
            *path (str): The keys to follow.

        Returns:
            str: The string found, empty when the value is missing or not a string.
        """
        value = self.get(data, *path)
        return value if isinstance(value, str) else ""

    def objects(self, data: JsonTypes.Value, *path: str) -> List[JsonTypes.Object]:
        """Return the objects of the list at ``path``.

        Args:
            data (JsonTypes.Value): The decoded JSON value to start from.
            *path (str): The keys to follow.

        Returns:
            List[JsonTypes.Object]: The objects of the list, empty when the value is not a list.
        """
        value = self.get(data, *path)
        if not isinstance(value, list):
            return []
        return [item for item in value if isinstance(item, dict)]
