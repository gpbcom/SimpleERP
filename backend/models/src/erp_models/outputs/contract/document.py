from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, RootModel, field_validator

# First-party imports
from erp_models.outputs.contract.exceptions.open_api_document_exceptions import SEOpenApiDocumentInvalidRoot


class OpenApiDocument(RootModel[Dict[str, JsonValue]]):
    """An OpenAPI document.

    Attributes:
        root (Dict[str, JsonValue]): The document, a mapping with text keys.
    """

    model_config = ConfigDict(frozen=True)

    root: Dict[str, JsonValue] = Field(default_factory=dict, description="The document, a mapping with text keys.")

    @field_validator("root", mode="before")
    def validate_root(cls, value: JsonValue) -> JsonValue:
        """Validate ``root``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or an empty one for ``None``.

        Raises:
            SEOpenApiDocumentInvalidRoot: When it is not a mapping with text keys.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or not all(isinstance(key, str) for key in value):
            raise SEOpenApiDocumentInvalidRoot(
                f"Invalid root: {type(value).__name__}. "  # noqa: E501
                "Must be a mapping with text keys."
            )
        return value
