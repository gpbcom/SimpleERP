from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from erp_devops.service.request.request import RequestService
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.configuration.request.triage_targets_config.triage_targets_config import TriageTargetsConfig
from tests.service.request.request.helpers import CATALOGS, KEY_NAME, TOKEN_PATH
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture(scope="session")
def private_key_pem() -> bytes:
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )


@pytest.fixture
def github_server() -> Iterator[StandInServer]:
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
    return IntakeConfig(
        records_dir=str(tmp_path / "records"),
        secrets_dir=str(tmp_path / "secrets"),
        retry_base_wait_ms=1,
        sanitiser_catalog_path=str(CATALOGS / "sanitiser-patterns.yaml"),
        security_terms_path=str(CATALOGS / "security-terms.yaml"),
    )


@pytest.fixture
def github_config(github_server: StandInServer, intake_config: IntakeConfig, private_key_pem: bytes) -> GithubAppConfig:
    secrets_dir = Path(intake_config.secrets_dir)
    secrets_dir.mkdir(parents=True, exist_ok=True)
    (secrets_dir / KEY_NAME).write_bytes(private_key_pem)
    return GithubAppConfig(api_url=github_server.url, app_id=1, installation_id=1)


@pytest.fixture
def service(intake_config: IntakeConfig, github_config: GithubAppConfig) -> RequestService:
    return RequestService(intake_config, github_config, TriageTargetsConfig())


@pytest.fixture
def requests(intake_config: IntakeConfig) -> RequestRepository:
    return RequestRepository(Path(intake_config.records_dir))
