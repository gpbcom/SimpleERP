from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List

# Third-party imports
from fastapi.responses import JSONResponse
from pydantic import JsonValue, ValidationError


class RunProblemBuilder:
    """Build the problem answers of the agent run routes, naming the fields at fault and never a value.

    Attributes:
        MEDIA_TYPE (ClassVar[str]): The media type of every answer.
        FIELD_PATTERN (ClassVar[str]): Reads the field out of the name of a model exception.

    Notes:
        - **No message of an exception reaches a body**: a message may quote a value of the run (BR-F25-11).
        - A model exception names its field in its class name, as in ``SEAgentRunInvalidCostUsd``.
    """

    MEDIA_TYPE: ClassVar[str] = "application/problem+json"
    FIELD_PATTERN: ClassVar[str] = r"^SE[A-Za-z]*?Invalid([A-Za-z]+)$"

    ############################
    # Internal Helpers Methods #
    ############################

    def _snake(self, name: str) -> str:
        """Turn a title-case name into snake case.

        Args:
            name (str): The name, such as ``CostUsd``.

        Returns:
            str: The snake case name, such as ``cost_usd``.
        """
        return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()

    ############################
    # Publicly Exposed Methods #
    ############################

    def fields_of(self, error: Exception) -> List[str]:
        """Name the fields a validation failure is about.

        Args:
            error (Exception): A model exception or a Pydantic ``ValidationError``.

        Returns:
            List[str]: The names of the fields, sorted, with no value.
        """
        if isinstance(error, ValidationError):
            names = {str(item["loc"][0]) for item in error.errors() if item["loc"]}
            return sorted(names)
        found = re.match(self.FIELD_PATTERN, type(error).__name__)
        return [self._snake(found.group(1))] if found else []

    def problem(self, code: int, title: str, fields: List[str]) -> JSONResponse:
        """Build one problem answer.

        Args:
            code (int): The HTTP status.
            title (str): The short title of the problem.
            fields (List[str]): The fields at fault.

        Returns:
            JSONResponse: The ``application/problem+json`` answer.
        """
        body: Dict[str, JsonValue] = {
            "type": "about:blank",
            "title": title,
            "status": code,
            "fields": list(fields),
        }
        return JSONResponse(status_code=code, content=body, media_type=self.MEDIA_TYPE)
