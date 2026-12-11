from __future__ import annotations

from pathlib import Path

import pytest

from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.request.intake import IntakeConfig


@pytest.fixture
def devops_config(database_config: DatabaseConfig, secrets_dir: Path) -> DevOpsConfig:
    """Return the configuration of an application on the migrated database of the test, with its passwords.

    Args:
        database_config (DatabaseConfig): The configuration of the migrated database of the test.
        secrets_dir (Path): The folder that holds the secrets of the test.

    Returns:
        DevOpsConfig: The configuration of the application.
    """
    return DevOpsConfig(database=database_config, intake=IntakeConfig(secrets_dir=str(secrets_dir)))
