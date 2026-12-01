from __future__ import annotations

# Standard library imports
from typing import Dict, List


class JsonReader:
    """Read values of a decoded JSON document without trusting its shape."""

    ############################
    # Publicly Exposed Methods #
    ############################

    def get(self, data: object, *path: str) -> object:
        """Follow ``path`` through nested objects.

        Args:
            data (object): The decoded JSON value to start from.
            *path (str): The keys to follow.

        Returns:
            object: The value found, or ``None`` when a key is missing or a value is not an object.
        """
        current = data
        for key in path:
            if not isinstance(current, dict):
                return None
            current = current.get(key)
        return current

    def text(self, data: object, *path: str) -> str:
        """Return the string at ``path``, or an empty string.

        Args:
            data (object): The decoded JSON value to start from.
            *path (str): The keys to follow.

        Returns:
            str: The string found, empty when the value is missing or not a string.
        """
        value = self.get(data, *path)
        return value if isinstance(value, str) else ""

    def objects(self, data: object, *path: str) -> List[Dict[str, object]]:
        """Return the objects of the list at ``path``.

        Args:
            data (object): The decoded JSON value to start from.
            *path (str): The keys to follow.

        Returns:
            List[Dict[str, object]]: The objects of the list, empty when the value is not a list.
        """
        value = self.get(data, *path)
        if not isinstance(value, list):
            return []
        return [item for item in value if isinstance(item, dict)]
