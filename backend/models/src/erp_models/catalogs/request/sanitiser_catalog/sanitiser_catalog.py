from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List, Type

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.catalogs.request.sanitiser_catalog.exceptions.sanitiser_catalog_exceptions import (
    SESanitiserCatalogInvalidPatterns,
    SESanitiserCatalogInvalidReplacement,
    SESanitiserCatalogUnreadable,
)
from erp_models.catalogs.yaml_catalog.yaml_catalog import YamlCatalog


class SanitiserCatalog(YamlCatalog):
    """The patterns the sanitiser removes from a summary, and what replaces them (BR-F25-13).

    Attributes:
        UNREADABLE (Type[Exception]): The exception ``load`` raises when the file cannot be read.
        patterns (List[str]): The regular expressions of what is removed.
        replacement (str): The text that replaces each match.

    Notes:
        - The data is in ``conf/catalogs/sanitiser-patterns.yaml``, never in code.
        - A pattern that does not compile is refused when the catalogue is built.
    """

    UNREADABLE: ClassVar[Type[Exception]] = SESanitiserCatalogUnreadable

    patterns: List[str] = Field(description="The regular expressions of what is removed.")
    replacement: str = Field(default="[removed]", description="The text that replaces each match.")

    @field_validator("patterns", mode="before")
    def validate_patterns(cls, value: JsonValue) -> JsonValue:
        """Validate ``patterns``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The patterns.

        Raises:
            SESanitiserCatalogInvalidPatterns: When it is not a non-empty list of valid regular expressions.
        """
        if not isinstance(value, list) or not value:
            raise SESanitiserCatalogInvalidPatterns(
                "Invalid patterns. "  # noqa: E501
                "Must be a non-empty list of regular expressions."
            )
        for item in value:
            if not isinstance(item, str) or not item:
                raise SESanitiserCatalogInvalidPatterns(
                    "Invalid patterns. "  # noqa: E501
                    "Each one must be a non-empty text."
                )
            try:
                re.compile(item)
            except re.error as error:
                raise SESanitiserCatalogInvalidPatterns(
                    "Invalid patterns. "  # noqa: E501
                    "Each one must be a valid regular expression."
                ) from error
        return value

    @field_validator("replacement", mode="before")
    def validate_replacement(cls, value: JsonValue) -> JsonValue:
        """Validate ``replacement``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The replacement, or the default when it is ``None``.

        Raises:
            SESanitiserCatalogInvalidReplacement: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["replacement"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SESanitiserCatalogInvalidReplacement(
                f"Invalid replacement: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value
