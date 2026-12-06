from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import ClassVar, List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.copy.copies_config.exceptions.copies_config_exceptions import (
    SECopiesConfigInvalidAuditPath,
    SECopiesConfigInvalidCopiesDir,
    SECopiesConfigInvalidHdsCertifiedPath,
    SECopiesConfigInvalidHealthDataSectors,
    SECopiesConfigInvalidMaskingCatalogPath,
    SECopiesConfigInvalidSourceDir,
)


class CopiesConfig(BaseModel):
    """Where the masked copies are made, read and audited, and which sectors hold health data.

    Attributes:
        SECTOR_PATTERN (str): The form of a sector code, ``SC`` and two digits.
        model_config (ConfigDict): Unknown keys are refused, and defaults are validated.
        source_dir (Path): The folder the company data to copy is read from.
        copies_dir (Path): The folder the masked copies are written to.
        audit_path (Path): The file the reads of a copy are audited in.
        masking_catalog_path (Path): The catalogue of what is masked.
        health_data_sectors (List[str]): The sector codes whose data is health data (BR-F25-13).
        hds_certified_path (bool): Whether the path is certified for health data hosting (BR-F25-13).

    Notes:
        - The paths are relative to the working folder of the service.
        - **``hds_certified_path`` is false by default**, so health data stays out of reach until it is set.
    """

    SECTOR_PATTERN: ClassVar[str] = r"^SC\d{2}$"

    model_config = ConfigDict(extra="forbid", validate_default=True)

    source_dir: Path = Field(default=Path("data/sources"), description="The folder the company data is read from.")
    copies_dir: Path = Field(default=Path("data/copies"), description="The folder the masked copies are written to.")
    audit_path: Path = Field(
        default=Path("data/audit/copy_reads.jsonl"), description="The file the reads of a copy are audited in."
    )
    masking_catalog_path: Path = Field(
        default=Path("conf/catalogs/masking.yaml"), description="The catalogue of what is masked."
    )
    health_data_sectors: List[str] = Field(
        default_factory=lambda: ["SC09"], description="The sector codes handled as health data."
    )
    hds_certified_path: bool = Field(
        default=False, description="Whether the path is certified for health data hosting."
    )

    @field_validator("source_dir", mode="before")
    def validate_source_dir(cls, value: JsonValue) -> JsonValue:
        """Validate ``source_dir``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped folder, or the default when it is ``None``.

        Raises:
            SECopiesConfigInvalidSourceDir: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["source_dir"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SECopiesConfigInvalidSourceDir(
                f"Invalid source_dir: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()

    @field_validator("copies_dir", mode="before")
    def validate_copies_dir(cls, value: JsonValue) -> JsonValue:
        """Validate ``copies_dir``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped folder, or the default when it is ``None``.

        Raises:
            SECopiesConfigInvalidCopiesDir: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["copies_dir"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SECopiesConfigInvalidCopiesDir(
                f"Invalid copies_dir: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()

    @field_validator("audit_path", mode="before")
    def validate_audit_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``audit_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped path, or the default when it is ``None``.

        Raises:
            SECopiesConfigInvalidAuditPath: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["audit_path"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SECopiesConfigInvalidAuditPath(
                f"Invalid audit_path: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()

    @field_validator("masking_catalog_path", mode="before")
    def validate_masking_catalog_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``masking_catalog_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped path, or the default when it is ``None``.

        Raises:
            SECopiesConfigInvalidMaskingCatalogPath: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["masking_catalog_path"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SECopiesConfigInvalidMaskingCatalogPath(
                f"Invalid masking_catalog_path: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()

    @field_validator("health_data_sectors", mode="before")
    def validate_health_data_sectors(cls, value: JsonValue) -> JsonValue:
        """Validate ``health_data_sectors``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The sector codes, or the default when it is ``None``.

        Raises:
            SECopiesConfigInvalidHealthDataSectors: When it is not a non-empty list of codes such as ``SC09``.
        """
        if value is None:
            return cls.model_fields["health_data_sectors"].get_default(call_default_factory=True)
        if (
            not isinstance(value, list)
            or not value
            or not all(isinstance(item, str) and re.match(cls.SECTOR_PATTERN, item) for item in value)
        ):
            raise SECopiesConfigInvalidHealthDataSectors(
                f"Invalid health_data_sectors: {value!r}. "  # noqa: E501
                "Must be a non-empty list of sector codes such as SC09."
            )
        return value

    @field_validator("hds_certified_path", mode="before")
    def validate_hds_certified_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``hds_certified_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The boolean, or the default when it is ``None``.

        Raises:
            SECopiesConfigInvalidHdsCertifiedPath: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["hds_certified_path"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SECopiesConfigInvalidHdsCertifiedPath(
                f"Invalid hds_certified_path: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value
