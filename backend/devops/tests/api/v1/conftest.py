from __future__ import annotations

from pathlib import Path
from typing import AsyncIterator, Iterator

import httpx
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi import FastAPI

from erp_devops.api.app import AppFactory
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.record_filer import RecordFiler
from tests.api.v1.request.request.helpers import APP_ID, CATALOGS, INSTALLATION_ID, TOKEN_BODY, TOKEN_PATH
from tests.api.v1.ticket_filing import TicketFiling
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture
def stand_in() -> Iterator[StandInServer]:
    """Start a stand-in server that answers the installation token request of GitHub.

    Yields:
        StandInServer: The running stand-in server.
    """
    server = StandInServer()
    server.initialize()
    try:
        server.answer("POST", TOKEN_PATH, StandInAnswer(status=201, body=TOKEN_BODY))
        yield server
    finally:
        server.close()


@pytest.fixture
def secrets_dir(secrets_dir: Path) -> Path:
    """Write a generated private key of the GitHub application into the secrets folder.

    Args:
        secrets_dir (Path): The secrets folder of the test.

    Returns:
        Path: The same folder, now holding the key.
    """
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    (secrets_dir / GithubAppConfig().private_key_key).write_bytes(pem)
    return secrets_dir


@pytest.fixture
def repository(tickets: TicketFiling) -> RecordFiler:
    """Build the filer that stores the records of the test in the ticket repository.

    Args:
        tickets (TicketFiling): The ticket repository of the test.

    Returns:
        RecordFiler: The filer of the records.
    """
    return RecordFiler(tickets)


@pytest.fixture
def config(stand_in: StandInServer, devops_config: DevOpsConfig) -> DevOpsConfig:
    """Point the configuration at the stand-in server, with a short retry wait and the test catalogues.

    Args:
        stand_in (StandInServer): The stand-in server of GitHub.
        devops_config (DevOpsConfig): The base configuration of the test.

    Returns:
        DevOpsConfig: The configuration whose GitHub URL is the stand-in server.
    """
    intake = devops_config.intake.model_copy(
        update={
            "retry_base_wait_ms": 1,
            "sanitiser_catalog_path": str(CATALOGS / "sanitiser-patterns.yaml"),
            "security_terms_path": str(CATALOGS / "security-terms.yaml"),
        }
    )
    github = GithubAppConfig(api_url=stand_in.url, app_id=APP_ID, installation_id=INSTALLATION_ID)
    return devops_config.model_copy(update={"intake": intake, "github": github})


@pytest.fixture
def application(config: DevOpsConfig) -> FastAPI:
    """Build the application of the service from the configuration of the test.

    Args:
        config (DevOpsConfig): The configuration of the test.

    Returns:
        FastAPI: The application, not yet started.
    """
    return AppFactory(config).build()


@pytest.fixture
async def client(application: FastAPI) -> AsyncIterator[httpx.AsyncClient]:
    """Serve the application with its lifespan and give an HTTP client wired to it.

    Args:
        application (FastAPI): The application of the test.

    Yields:
        httpx.AsyncClient: The client calling the application in memory.
    """
    transport = httpx.ASGITransport(app=application)
    async with (
        application.router.lifespan_context(application),
        httpx.AsyncClient(transport=transport, base_url="http://probe") as probe,
    ):
        yield probe
