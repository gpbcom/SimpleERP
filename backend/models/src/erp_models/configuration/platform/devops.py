from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.github.vulnerability_case import (
    VulnerabilityCaseConfig,
)
from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.exceptions.devops_config_exceptions import (
    SEDevOpsConfigInvalidDatabase,
    SEDevOpsConfigInvalidRequestStatus,
    SEDevOpsConfigInvalidTriageTargets,
    SEDevOpsConfigInvalidVulnerabilityCases,
)
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.status import RequestStatusConfig
from erp_models.configuration.request.triage.targets import TriageTargetsConfig
from erp_models.configuration.spend.budgets import BudgetsConfig


class DevOpsConfig(BaseModel):
    """The configuration of the DevOps service, read from ``conf/app.yaml``.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults validated, frozen, inputs hidden in errors.
        intake (IntakeConfig): How the intake stores its records, retries and refuses health data.
        github (GithubAppConfig): How the intake reaches GitHub as its App.
        triage_targets (TriageTargetsConfig): The target times of every severity level (BR-F25-14).
        database (DatabaseChoice): The database the service uses, named in ``conf/databases.yaml`` (D601).
        copies (CopiesConfig): Where the masked copies are made, read and audited (BR-F25-04, BR-F25-13).
        budgets (BudgetsConfig): How the budgets warn and the turns are limited (D398).
        quality (QualityConfig): How the quality of the agents' work is measured (UC-F25-19).
        request_status (RequestStatusConfig): How the request statuses, notices and votes are stored (BR-F25-17).
        vulnerability_cases (VulnerabilityCaseConfig): How the vulnerability cases, notices and alerts
            are stored (BR-F25-15).

    Notes:
        - The address and the port are uvicorn's options, never the service's configuration.
        - It is a plain Pydantic model, because the configuration library of the platform is AGPL code that this
          closed service may not link.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True, hide_input_in_errors=True)

    intake: IntakeConfig = Field(default_factory=IntakeConfig, description="The settings of the intake.")
    github: GithubAppConfig = Field(default_factory=GithubAppConfig, description="The settings of the GitHub App.")
    triage_targets: TriageTargetsConfig = Field(
        default_factory=TriageTargetsConfig, description="The target times of every severity level."
    )

    database: DatabaseChoice = Field(
        default_factory=DatabaseChoice,
        description="The database the service uses, named in conf/databases.yaml of common-storage-lib.",
    )
    copies: CopiesConfig = Field(default_factory=CopiesConfig, description="The settings of the masked copies.")
    budgets: BudgetsConfig = Field(default_factory=BudgetsConfig, description="The settings of the budgets.")
    quality: QualityConfig = Field(default_factory=QualityConfig, description="The settings of the quality measure.")

    request_status: RequestStatusConfig = Field(
        default_factory=RequestStatusConfig, description="The settings of the request statuses, notices and votes."
    )
    vulnerability_cases: VulnerabilityCaseConfig = Field(
        default_factory=VulnerabilityCaseConfig,
        description="The settings of the vulnerability cases, notices and deadline alerts.",
    )

    @field_validator("database", mode="before")
    def validate_database(cls, value: JsonValue) -> JsonValue:
        """Validate ``database``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping or the ``DatabaseChoice``, the choice a ``DatabaseConfig`` stands for, or the
                default when it is ``None``.

        Raises:
            SEDevOpsConfigInvalidDatabase: When it is neither a mapping nor a ``DatabaseChoice``.
        """
        if value is None:
            return cls.model_fields["database"].get_default(call_default_factory=True)
        if isinstance(value, DatabaseConfig):
            return DatabaseChoice(name=value.name, host=value.host).model_dump()
        if isinstance(value, DatabaseChoice):
            return value.model_dump()
        if isinstance(value, dict):
            return value
        raise SEDevOpsConfigInvalidDatabase(
            f"Invalid database of type {type(value).__name__}. "  # noqa: E501
            "Must be a mapping of settings."
        )

    @field_validator("triage_targets", mode="before")
    def validate_triage_targets(cls, value: JsonValue) -> JsonValue:
        """Validate ``triage_targets``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping or the ``TriageTargetsConfig``, or the default when it is ``None``.

        Raises:
            SEDevOpsConfigInvalidTriageTargets: When it is neither a mapping nor a ``TriageTargetsConfig``.
        """
        if value is None:
            return cls.model_fields["triage_targets"].get_default(call_default_factory=True)
        if isinstance(value, (dict, TriageTargetsConfig)):
            return value
        raise SEDevOpsConfigInvalidTriageTargets(
            f"Invalid triage_targets: {value!r}. "  # noqa: E501
            "Must be a mapping of severities."
        )

    @field_validator("request_status", mode="before")
    def validate_request_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``request_status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping or the ``RequestStatusConfig``, or the default when it is ``None``.

        Raises:
            SEDevOpsConfigInvalidRequestStatus: When it is neither a mapping nor a ``RequestStatusConfig``.
        """
        if value is None:
            return cls.model_fields["request_status"].get_default(call_default_factory=True)
        if isinstance(value, (dict, RequestStatusConfig)):
            return value
        raise SEDevOpsConfigInvalidRequestStatus(
            f"Invalid request_status: {value!r}. "  # noqa: E501
            "Must be a mapping of settings."
        )

    @field_validator("vulnerability_cases", mode="before")
    def validate_vulnerability_cases(cls, value: JsonValue) -> JsonValue:
        """Validate ``vulnerability_cases``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping or the ``VulnerabilityCaseConfig``, or the default when it is ``None``.

        Raises:
            SEDevOpsConfigInvalidVulnerabilityCases: When it is neither a mapping nor a ``VulnerabilityCaseConfig``.
        """
        if value is None:
            return cls.model_fields["vulnerability_cases"].get_default(call_default_factory=True)
        if isinstance(value, (dict, VulnerabilityCaseConfig)):
            return value
        raise SEDevOpsConfigInvalidVulnerabilityCases(
            f"Invalid vulnerability_cases: {value!r}. "  # noqa: E501
            "Must be a mapping of settings."
        )
