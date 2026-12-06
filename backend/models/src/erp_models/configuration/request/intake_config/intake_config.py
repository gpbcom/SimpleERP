from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import ClassVar, List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.request.intake_config.exceptions.intake_config_exceptions import (
    SEIntakeConfigInvalidHdsCertifiedModelPath,
    SEIntakeConfigInvalidHealthSectors,
    SEIntakeConfigInvalidRecordsDir,
    SEIntakeConfigInvalidRetryBaseWaitMs,
    SEIntakeConfigInvalidSanitiserCatalogPath,
    SEIntakeConfigInvalidSecretsDir,
    SEIntakeConfigInvalidSecurityTermsPath,
)


class IntakeConfig(BaseModel):
    """How the intake stores its records, retries and refuses health data (BR-F25-12, BR-F25-13, BR-F3-32).

    Attributes:
        RETRY_BASE_WAIT_MS_MIN (int): The smallest base wait before a retry, in milliseconds.
        RETRY_BASE_WAIT_MS_MAX (int): The largest base wait before a retry, in milliseconds.
        SECTOR_PATTERN (str): The form of a sector code, ``SC`` and two digits.
        model_config (ConfigDict): Unknown keys are refused, and defaults are validated.
        records_dir (Path): The folder the intake records are written to.
        secrets_dir (Path): The folder the secret store entries are read from.
        retry_base_wait_ms (int): The base wait before a retry, in milliseconds.
        health_sectors (List[str]): The sector codes whose reports are handled as health data.
        hds_certified_model_path (bool): Whether the model path is certified for health data hosting.
        sanitiser_catalog_path (Path): The catalogue of what the sanitiser removes.
        security_terms_path (Path): The catalogue of the terms of a possible vulnerability.

    Notes:
        - ``secrets_dir`` is a folder of entries, and no secret is written in this model.
        - The paths are relative to the working folder of the service.
    """

    RETRY_BASE_WAIT_MS_MIN: ClassVar[int] = 1
    RETRY_BASE_WAIT_MS_MAX: ClassVar[int] = 60000
    SECTOR_PATTERN: ClassVar[str] = r"^SC\d{2}$"

    model_config = ConfigDict(extra="forbid", validate_default=True)

    records_dir: Path = Field(default=Path("data/intake"), description="The folder the intake records are written to.")
    secrets_dir: Path = Field(default=Path("/run/secrets"), description="The folder the secret entries are read from.")
    retry_base_wait_ms: int = Field(default=1000, description="The base wait before a retry, in milliseconds.")
    health_sectors: List[str] = Field(
        default_factory=lambda: ["SC09"], description="The sector codes handled as health data."
    )
    hds_certified_model_path: bool = Field(
        default=False, description="Whether the model path is certified for health data hosting."
    )
    sanitiser_catalog_path: Path = Field(
        default=Path("conf/catalogs/sanitiser-patterns.yaml"), description="The catalogue of what is removed."
    )
    security_terms_path: Path = Field(
        default=Path("conf/catalogs/security-terms.yaml"), description="The catalogue of the security terms."
    )

    @field_validator("records_dir", mode="before")
    def validate_records_dir(cls, value: JsonValue) -> JsonValue:
        """Validate ``records_dir``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped folder, or the default when it is ``None``.

        Raises:
            SEIntakeConfigInvalidRecordsDir: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["records_dir"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SEIntakeConfigInvalidRecordsDir(
                f"Invalid records_dir: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()

    @field_validator("secrets_dir", mode="before")
    def validate_secrets_dir(cls, value: JsonValue) -> JsonValue:
        """Validate ``secrets_dir``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped folder, or the default when it is ``None``.

        Raises:
            SEIntakeConfigInvalidSecretsDir: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["secrets_dir"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SEIntakeConfigInvalidSecretsDir(
                f"Invalid secrets_dir: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()

    @field_validator("retry_base_wait_ms", mode="before")
    def validate_retry_base_wait_ms(cls, value: JsonValue) -> JsonValue:
        """Validate ``retry_base_wait_ms``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The wait, or the default when it is ``None``.

        Raises:
            SEIntakeConfigInvalidRetryBaseWaitMs: When it is not an integer in the bounds.
        """
        if value is None:
            return cls.model_fields["retry_base_wait_ms"].get_default(call_default_factory=True)
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not cls.RETRY_BASE_WAIT_MS_MIN <= value <= cls.RETRY_BASE_WAIT_MS_MAX
        ):
            raise SEIntakeConfigInvalidRetryBaseWaitMs(
                f"Invalid retry_base_wait_ms: {value!r}. "  # noqa: E501
                f"Must be in [{cls.RETRY_BASE_WAIT_MS_MIN}, {cls.RETRY_BASE_WAIT_MS_MAX}]."
            )
        return value

    @field_validator("health_sectors", mode="before")
    def validate_health_sectors(cls, value: JsonValue) -> JsonValue:
        """Validate ``health_sectors``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The sector codes, or the default when it is ``None``.

        Raises:
            SEIntakeConfigInvalidHealthSectors: When it is not a list of sector codes such as ``SC09``.
        """
        if value is None:
            return cls.model_fields["health_sectors"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(
            isinstance(item, str) and re.match(cls.SECTOR_PATTERN, item) for item in value
        ):
            raise SEIntakeConfigInvalidHealthSectors(
                f"Invalid health_sectors: {value!r}. "  # noqa: E501
                "Must be a list of sector codes such as SC09."
            )
        return value

    @field_validator("hds_certified_model_path", mode="before")
    def validate_hds_certified_model_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``hds_certified_model_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The boolean, or the default when it is ``None``.

        Raises:
            SEIntakeConfigInvalidHdsCertifiedModelPath: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["hds_certified_model_path"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEIntakeConfigInvalidHdsCertifiedModelPath(
                f"Invalid hds_certified_model_path: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value

    @field_validator("sanitiser_catalog_path", mode="before")
    def validate_sanitiser_catalog_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``sanitiser_catalog_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped path, or the default when it is ``None``.

        Raises:
            SEIntakeConfigInvalidSanitiserCatalogPath: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["sanitiser_catalog_path"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SEIntakeConfigInvalidSanitiserCatalogPath(
                f"Invalid sanitiser_catalog_path: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()

    @field_validator("security_terms_path", mode="before")
    def validate_security_terms_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``security_terms_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped path, or the default when it is ``None``.

        Raises:
            SEIntakeConfigInvalidSecurityTermsPath: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["security_terms_path"].get_default(call_default_factory=True)
        if isinstance(value, Path):
            value = str(value)
        if not isinstance(value, str) or not value.strip():
            raise SEIntakeConfigInvalidSecurityTermsPath(
                f"Invalid security_terms_path: {value!r}. "  # noqa: E501
                "Must be a non-empty path."
            )
        return value.strip()
