from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field

# First-party imports
from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.config.intake.intake_config import IntakeConfig


class DevopsConfig(BaseModel):
    """The configuration of the DevOps service, read from ``conf/app.yaml``.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        intake (IntakeConfig): How the intake stores its records, retries and refuses health data.
        github (GithubAppConfig): How the intake reaches GitHub as its App.

    Notes:
        - The address and the port are uvicorn's options, never the service's configuration.
        - It is a plain Pydantic model, because the configuration library of the platform is AGPL code that this
          closed service may not link.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    intake: IntakeConfig = Field(default_factory=IntakeConfig, description="The settings of the intake.")
    github: GithubAppConfig = Field(default_factory=GithubAppConfig, description="The settings of the GitHub App.")
