from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.service.intake.intake_service import IntakeService
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.service.intake.intake_service.helpers import (
    ADVISORIES_PATH,
    ADVISORY_ID,
    ISSUE_ID,
    ISSUE_NUMBER,
    ISSUES_PATH,
    KEY_NAME,
    SUB_ISSUES_PATH,
    TOKEN_PATH,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer

CATALOGS = Path(__file__).resolve().parents[4] / "conf" / "catalogs"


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
        issue = {"id": ISSUE_ID, "number": ISSUE_NUMBER, "html_url": "https://github.test/issues/7"}
        server.answer("POST", ISSUES_PATH, StandInAnswer(status=201, body=issue))
        server.answer("POST", SUB_ISSUES_PATH, StandInAnswer(status=201, body=issue))
        advisory = {"ghsa_id": ADVISORY_ID, "html_url": "https://github.test/advisories/1"}
        server.answer("POST", ADVISORIES_PATH, StandInAnswer(status=201, body=advisory))
        yield server
    finally:
        server.close()


@pytest.fixture
def intake_config(tmp_path: Path) -> IntakeConfig:
    return IntakeConfig(
        records_dir=str(tmp_path / "records"),
        secrets_dir=str(tmp_path / "secrets"),
        retry_base_wait_ms=1,
        sanitiser_catalog_path=str(CATALOGS / "sanitiser_patterns.yaml"),
        security_terms_path=str(CATALOGS / "security_terms.yaml"),
    )


@pytest.fixture
def github_config(github_server: StandInServer, intake_config: IntakeConfig, private_key_pem: bytes) -> GithubAppConfig:
    secrets_dir = Path(intake_config.secrets_dir)
    secrets_dir.mkdir(parents=True, exist_ok=True)
    (secrets_dir / KEY_NAME).write_bytes(private_key_pem)
    return GithubAppConfig(api_url=github_server.url, app_id=1, installation_id=1)


@pytest.fixture
def service(intake_config: IntakeConfig, github_config: GithubAppConfig) -> IntakeService:
    return IntakeService.from_config(intake_config, github_config)


@pytest.fixture
def records(intake_config: IntakeConfig) -> IntakeRecordRepository:
    return IntakeRecordRepository(Path(intake_config.records_dir))
