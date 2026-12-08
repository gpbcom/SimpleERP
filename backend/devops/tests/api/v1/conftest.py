from __future__ import annotations

from pathlib import Path
from typing import AsyncIterator, Iterator

import httpx
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi import FastAPI

from erp_devops.api.app import AppFactory
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app_config.app_config import GithubAppConfig
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from tests.api.v1.request.request.helpers import APP_ID, CATALOGS, INSTALLATION_ID, TOKEN_BODY, TOKEN_PATH
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture
def stand_in() -> Iterator[StandInServer]:
    server = StandInServer()
    server.initialize()
    try:
        server.answer("POST", TOKEN_PATH, StandInAnswer(status=201, body=TOKEN_BODY))
        yield server
    finally:
        server.close()


@pytest.fixture
def secrets_dir(tmp_path: Path) -> Path:
    folder = tmp_path / "secrets"
    folder.mkdir()
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    (folder / GithubAppConfig().private_key_key).write_bytes(pem)
    return folder


@pytest.fixture
def records_dir(tmp_path: Path) -> Path:
    return tmp_path / "records"


@pytest.fixture
def repository(records_dir: Path) -> RequestRepository:
    return RequestRepository(records_dir)


@pytest.fixture
def config(stand_in: StandInServer, secrets_dir: Path, records_dir: Path) -> DevOpsConfig:
    intake = IntakeConfig(
        records_dir=str(records_dir),
        secrets_dir=str(secrets_dir),
        retry_base_wait_ms=1,
        sanitiser_catalog_path=str(CATALOGS / "sanitiser-patterns.yaml"),
        security_terms_path=str(CATALOGS / "security-terms.yaml"),
    )
    github = GithubAppConfig(api_url=stand_in.url, app_id=APP_ID, installation_id=INSTALLATION_ID)
    return DevOpsConfig(intake=intake, github=github)


@pytest.fixture
def application(config: DevOpsConfig) -> FastAPI:
    return AppFactory(config).build()


@pytest.fixture
async def client(application: FastAPI) -> AsyncIterator[httpx.AsyncClient]:
    transport = httpx.ASGITransport(app=application)
    async with httpx.AsyncClient(transport=transport, base_url="http://probe") as probe:
        yield probe
