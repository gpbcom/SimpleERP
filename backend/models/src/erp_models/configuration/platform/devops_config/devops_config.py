from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.agent.quality_config.quality_config import QualityConfig
from erp_models.configuration.copy.copies_config.copies_config import CopiesConfig
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.github.vulnerability_case_config.vulnerability_case_config import (
    VulnerabilityCaseConfig,
)
from erp_models.configuration.platform.devops_config.exceptions.devops_config_exceptions import (
    SEDevOpsConfigInvalidRequestStatus,
    SEDevOpsConfigInvalidStore,
    SEDevOpsConfigInvalidTriageTargets,
    SEDevOpsConfigInvalidVulnerabilityCases,
)
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.configuration.request.status_config.status_config import RequestStatusConfig
from erp_models.configuration.request.triage_targets_config.triage_targets_config import TriageTargetsConfig
from erp_models.configuration.spend.budgets_config.budgets_config import BudgetsConfig


class DevOpsConfig(BaseModel):
    """The configuration of the DevOps service, read from ``conf/app.yaml``.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        intake (IntakeConfig): How the intake stores its records, retries and refuses health data.
        github (GithubAppConfig): How the intake reaches GitHub as its App.
        triage_targets (TriageTargetsConfig): The target times of every severity level (BR-F25-14).
        store (StoreConfig): Where the agent runs, rights and audit are stored.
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

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    intake: IntakeConfig = Field(default_factory=IntakeConfig, description="The settings of the intake.")
    github: GithubAppConfig = Field(default_factory=GithubAppConfig, description="The settings of the GitHub App.")
    triage_targets: TriageTargetsConfig = Field(
        default_factory=TriageTargetsConfig, description="The target times of every severity level."
    )

    store: StoreConfig = Field(default_factory=StoreConfig, description="Where the runs, rights and audit are stored.")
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

    @field_validator("store", mode="before")
    def validate_store(cls, value: JsonValue) -> JsonValue:
        """Validate ``store``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping or the ``StoreConfig``, or the default when it is ``None``.

        Raises:
            SEDevOpsConfigInvalidStore: When it is neither a mapping nor a ``StoreConfig``.
        """
        if value is None:
            return cls.model_fields["store"].get_default(call_default_factory=True)
        if isinstance(value, (dict, StoreConfig)):
            return value
        raise SEDevOpsConfigInvalidStore(
            f"Invalid store: {value!r}. "  # noqa: E501
            "Must be a mapping of paths."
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
