from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from erp_devops.service.request.request import RequestService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.triage.targets import TriageTargetsConfig
from tests.service.request.request.helpers import CATALOGS, KEY_NAME, TOKEN_PATH
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture(scope="session")
def private_key_pem() -> bytes:
    """Generate the private key of the GitHub application, once for the session.

    Returns:
        bytes: The key in PEM form.
    """
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )


@pytest.fixture
def github_server() -> Iterator[StandInServer]:
    """Start a stand-in server of GitHub that answers the installation token request.

    Yields:
        StandInServer: The running stand-in server.
    """
    server = StandInServer()
    server.initialize()
    try:
        token = {"token": "ghs_installation_token", "expires_at": "2099-01-01T00:00:00Z"}
        server.answer("POST", TOKEN_PATH, StandInAnswer(status=201, body=token))
        yield server
    finally:
        server.close()


@pytest.fixture
def intake_config(tmp_path: Path) -> IntakeConfig:
    """Build the intake configuration with a short retry wait and the test catalogues.

    Args:
        tmp_path (Path): The temporary folder of the test, holding the secrets.

    Returns:
        IntakeConfig: The configuration of the intake.
    """
    return IntakeConfig(
        secrets_dir=str(tmp_path / "secrets"),
        retry_base_wait_ms=1,
        sanitiser_catalog_path=str(CATALOGS / "sanitiser-patterns.yaml"),
        security_terms_path=str(CATALOGS / "security-terms.yaml"),
    )


@pytest.fixture
def github_config(github_server: StandInServer, intake_config: IntakeConfig, private_key_pem: bytes) -> GithubAppConfig:
    """Write the private key into the secrets folder and point the GitHub configuration at the stand-in server.

    Args:
        github_server (StandInServer): The stand-in server of GitHub.
        intake_config (IntakeConfig): The intake configuration, whose secrets folder receives the key.
        private_key_pem (bytes): The private key in PEM form.

    Returns:
        GithubAppConfig: The configuration of the GitHub application.
    """
    secrets_dir = Path(intake_config.secrets_dir)
    secrets_dir.mkdir(parents=True, exist_ok=True)
    (secrets_dir / KEY_NAME).write_bytes(private_key_pem)
    return GithubAppConfig(api_url=github_server.url, app_id=1, installation_id=1)


@pytest.fixture
def service(intake_config: IntakeConfig, github_config: GithubAppConfig, database: Database) -> RequestService:
    """Build the request service on the database of the test.

    Args:
        intake_config (IntakeConfig): The intake configuration.
        github_config (GithubAppConfig): The GitHub application configuration.
        database (Database): The open database of the test.

    Returns:
        RequestService: The service under test.
    """
    return RequestService(intake_config, github_config, TriageTargetsConfig(), database)


@pytest.fixture
def requests(database: Database) -> RequestRepository:
    """Build the request repository on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        RequestRepository: The repository of the requests.
    """
    return RequestRepository(database)
