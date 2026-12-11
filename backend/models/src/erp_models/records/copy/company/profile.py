from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.copy.company.exceptions import (
    SECompanyProfileInvalidCompanyId,
    SECompanyProfileInvalidCountry,
    SECompanyProfileInvalidSectors,
)


class CompanyProfile(FrozenErpModel):
    """The shape of a company's data, which a masked copy reproduces without its content (E-F25-07, BR-F25-04).

    Attributes:
        company_id (CompanyId): The company, as a reference.
        country (str): The company's country, as a two-letter code.
        sectors (Optional[List[str]]): The company's sectors, or ``None`` when they are unknown.
        COUNTRY_PATTERN (str): The shape of a country code.
        SECTOR_PATTERN (str): The shape of a sector code.

    Notes:
        An empty list of sectors is valid and differs from ``None``, which means the sectors are unknown.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    COUNTRY_PATTERN: ClassVar[str] = r"[A-Z]{2}"
    SECTOR_PATTERN: ClassVar[str] = r"SC\d{2}"

    company_id: CompanyId = Field(description="The company, as a reference.")
    country: str = Field(description="The company's country, as a two-letter code.")
    sectors: Optional[List[str]] = Field(
        default=None, description="The company's sectors, or None when they are unknown."
    )

    ##############
    # Validators #
    ##############

    @field_validator("company_id", mode="before")
    def validate_company_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``company_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SECompanyProfileInvalidCompanyId: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SECompanyProfileInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("country", mode="before")
    def validate_country(cls, value: JsonValue) -> JsonValue:
        """Validate ``country``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The country code, stripped and in upper case.

        Raises:
            SECompanyProfileInvalidCountry: When it is not a two-letter country code.
        """
        if not isinstance(value, str) or re.fullmatch(cls.COUNTRY_PATTERN, value.strip().upper()) is None:
            raise SECompanyProfileInvalidCountry(
                f"Invalid country: {value!r}. "  # noqa: E501
                "Must be a two-letter country code."
            )
        return value.strip().upper()

    @field_validator("sectors", mode="before")
    def validate_sectors(cls, value: JsonValue) -> JsonValue:
        """Validate ``sectors``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The sector codes, or ``None`` when they are unknown.

        Raises:
            SECompanyProfileInvalidSectors: When it is not a list of sector codes such as ``SC01``.
        """
        if value is None:
            return None
        if not isinstance(value, list) or any(
            not isinstance(item, str) or re.fullmatch(cls.SECTOR_PATTERN, item) is None for item in value
        ):
            raise SECompanyProfileInvalidSectors(
                f"Invalid sectors: {value!r}. "  # noqa: E501
                "Must be a list of sector codes such as 'SC01'."
            )
        return value
