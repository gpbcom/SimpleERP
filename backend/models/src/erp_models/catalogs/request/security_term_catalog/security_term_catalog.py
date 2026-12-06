from __future__ import annotations

# Standard library imports
from typing import ClassVar, List, Type

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.catalogs.request.security_term_catalog.exceptions.security_term_catalog_exceptions import (
    SESecurityTermCatalogInvalidTerms,
    SESecurityTermCatalogUnreadable,
)
from erp_models.catalogs.yaml_catalog.yaml_catalog import YamlCatalog


class SecurityTermCatalog(YamlCatalog):
    """The terms that make a report a possible vulnerability, kept private (BR-F25-12).

    Attributes:
        UNREADABLE (Type[Exception]): The exception ``load`` raises when the file cannot be read.
        terms (List[str]): The lower-case terms, in English and French.

    Notes:
        - The data is in ``conf/catalogs/security-terms.yaml``, never in code.
        - Terms are stripped and lower-cased, so that the selector compares them with a lower-cased text.
    """

    UNREADABLE: ClassVar[Type[Exception]] = SESecurityTermCatalogUnreadable

    terms: List[str] = Field(description="The lower-case terms of a possible vulnerability.")

    @field_validator("terms", mode="before")
    def validate_terms(cls, value: JsonValue) -> JsonValue:
        """Validate ``terms``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped lower-case terms.

        Raises:
            SESecurityTermCatalogInvalidTerms: When it is not a non-empty list of non-empty texts.
        """
        if not isinstance(value, list) or not value:
            raise SESecurityTermCatalogInvalidTerms(
                "Invalid terms. "  # noqa: E501
                "Must be a non-empty list of texts."
            )
        terms: List[JsonValue] = []
        for item in value:
            if not isinstance(item, str) or not item.strip():
                raise SESecurityTermCatalogInvalidTerms(
                    "Invalid terms. "  # noqa: E501
                    "Each one must be a non-empty text."
                )
            terms.append(item.strip().lower())
        return terms
