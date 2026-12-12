from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from erp_models.configuration.platform.database import DatabaseConfig
from erp_models.configuration.platform.database_choice import DatabaseChoice
from erp_models.configuration.platform.devops import DevOpsConfig
from erp_models.configuration.request.intake import IntakeConfig
from tests.support.postgres.postgres_server import PostgresServer


@pytest.fixture
def devops_config(
    postgres_server: PostgresServer,
    database_config: DatabaseConfig,
    secrets_dir: Path,
    service_folder: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> DevOpsConfig:
    """Return the configuration of an application on the migrated database of the test, with its passwords.

    Args:
        postgres_server (PostgresServer): The server that holds the database and writes its settings.
        database_config (DatabaseConfig): The configuration of the migrated database of the test.
        secrets_dir (Path): The folder that holds the secrets of the test.
        service_folder (Path): The service folder, which the autouse fixture changed to first.
        tmp_path (Path): The temporary folder of the test, which becomes the working folder.
        monkeypatch (pytest.MonkeyPatch): The fixture that changes the working folder.

    Returns:
        DevOpsConfig: The configuration of the application.

    Notes:
        - The application builds its ``DatabaseJob`` from ``DatabaseSettings()``, which reads
          ``conf/databases.yaml`` of the working folder: this fixture copies the ``conf/`` folder of the service to
          ``tmp_path``, writes that file in it, and changes to it after ``service_folder`` did.
    """
    shutil.copytree(service_folder / "conf", tmp_path / "conf")
    postgres_server.write_settings(tmp_path / "conf" / "databases.yaml", database_config.name)
    monkeypatch.chdir(tmp_path)
    return DevOpsConfig(
        database=DatabaseChoice(name=database_config.name), intake=IntakeConfig(secrets_dir=str(secrets_dir))
    )
