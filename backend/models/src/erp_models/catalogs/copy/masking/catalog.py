from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, Type

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.catalogs.copy.masking.exceptions import (
    SEMaskingCatalogInvalidCountries,
    SEMaskingCatalogInvalidMask,
    SEMaskingCatalogUnreadable,
)
from erp_models.catalogs.copy.masking.rules import MaskingRules
from erp_models.catalogs.yaml_catalog.yaml_catalog import YamlCatalog


class MaskingCatalog(YamlCatalog):
    """The masking rules of the copies, by country (BR-F25-04, BR-F25-01).

    Attributes:
        UNREADABLE (Type[Exception]): The exception ``load`` raises when the file cannot be read.
        COUNTRY_PATTERN (str): The form of a country code, two upper-case letters.
        mask (str): The text that replaces a masked value.
        default (MaskingRules): The rules of a country that has none of its own.
        countries (Dict[str, MaskingRules]): The rules of each country, by country code.

    Notes:
        - The data is in ``conf/catalogs/masking.yaml``, never in code.
        - The per-country entries come with the country packs, and the catalogue falls back to ``default`` until then.
    """

    UNREADABLE: ClassVar[Type[Exception]] = SEMaskingCatalogUnreadable
    COUNTRY_PATTERN: ClassVar[str] = r"^[A-Z]{2}$"

    mask: str = Field(description="The text that replaces a masked value.")
    default: MaskingRules = Field(description="The rules of a country that has none of its own.")
    countries: Dict[str, MaskingRules] = Field(default_factory=dict, description="The rules of each country.")

    @field_validator("mask", mode="before")
    def validate_mask(cls, value: JsonValue) -> JsonValue:
        """Validate ``mask``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mask.

        Raises:
            SEMaskingCatalogInvalidMask: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEMaskingCatalogInvalidMask(
                f"Invalid mask: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value

    @field_validator("countries", mode="before")
    def validate_countries(cls, value: JsonValue) -> JsonValue:
        """Validate ``countries``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or the default when it is ``None``.

        Raises:
            SEMaskingCatalogInvalidCountries: When it is not a mapping keyed by two-letter upper-case codes.
        """
        if value is None:
            return {}
        if not isinstance(value, dict) or not all(
            isinstance(key, str) and re.match(cls.COUNTRY_PATTERN, key) for key in value
        ):
            raise SEMaskingCatalogInvalidCountries(
                f"Invalid countries: {value!r}. "  # noqa: E501
                "Must be a mapping keyed by country codes such as FR."
            )
        return value

    ############################
    # Publicly Exposed Methods #
    ############################

    def rules_for(self, country: str) -> MaskingRules:
        """Return the rules of one country.

        Args:
            country (str): The country code.

        Returns:
            MaskingRules: The country's own rules, or the default ones when it has none.
        """
        return self.countries.get(country, self.default)
