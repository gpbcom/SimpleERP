from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.configuration.platform.store_config.exceptions import (
    SEStoreConfigInvalidAuditPath,
    SEStoreConfigInvalidRightsPath,
    SEStoreConfigInvalidRunsPath,
)


class StoreConfig(BaseModel):
    """Where the agent runs, the agent rights and the audit are stored (E-F25-10, BR-F25-11, UC-F25-17).

    Attributes:
        SUFFIX (str): The ending every path must have, as the files are JSON lines.
        model_config (ConfigDict): Unknown keys are refused, and defaults are validated.
        runs_path (str): The file the agent runs are written to.
        rights_path (str): The file the agent rights are written to.
        audit_path (str): The file the audit entries are written to.

    Notes:
        - The paths are relative to the working folder of the service.
        - **The three paths must differ**, or two stores would write to the same file.
    """

    SUFFIX: ClassVar[str] = ".jsonl"

    model_config = ConfigDict(extra="forbid", validate_default=True)

    runs_path: str = Field(default="data/agent_runs.jsonl", description="The file the agent runs are written to.")
    rights_path: str = Field(default="data/agent_rights.jsonl", description="The file the agent rights are written to.")
    audit_path: str = Field(default="data/audit.jsonl", description="The file the audit entries are written to.")

    @field_validator("runs_path", mode="before")
    def validate_runs_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``runs_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped path, or the default when it is ``None``.

        Raises:
            SEStoreConfigInvalidRunsPath: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["runs_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SEStoreConfigInvalidRunsPath(
                f"Invalid runs_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @field_validator("rights_path", mode="before")
    def validate_rights_path(cls, value: JsonValue) -> JsonValue:
        """Validate ``rights_path``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped path, or the default when it is ``None``.

        Raises:
            SEStoreConfigInvalidRightsPath: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["rights_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SEStoreConfigInvalidRightsPath(
                f"Invalid rights_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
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
            SEStoreConfigInvalidAuditPath: When it is not a non-empty text ending in ``.jsonl``.
        """
        if value is None:
            return cls.model_fields["audit_path"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().endswith(cls.SUFFIX):
            raise SEStoreConfigInvalidAuditPath(
                f"Invalid audit_path: {value!r}. "  # noqa: E501
                f"Must be a non-empty text ending in {cls.SUFFIX!r}."
            )
        return value.strip()

    @model_validator(mode="after")
    def validate_distinct_paths(self) -> StoreConfig:
        """Validate that the three paths are distinct.

        Returns:
            StoreConfig: This model.

        Raises:
            SEStoreConfigInvalidRightsPath: When ``rights_path`` equals ``runs_path``.
            SEStoreConfigInvalidAuditPath: When ``audit_path`` equals ``runs_path`` or ``rights_path``.
        """
        if self.rights_path == self.runs_path:
            raise SEStoreConfigInvalidRightsPath(
                f"Invalid rights_path: {self.rights_path!r}. "  # noqa: E501
                "Must differ from runs_path."
            )
        if self.audit_path in (self.runs_path, self.rights_path):
            raise SEStoreConfigInvalidAuditPath(
                f"Invalid audit_path: {self.audit_path!r}. "  # noqa: E501
                "Must differ from runs_path and rights_path."
            )
        return self
