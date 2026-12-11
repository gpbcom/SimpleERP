from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest

from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.request import RequestRepository
from erp_models.configuration.github.app import GithubAppConfig
from erp_models.configuration.request.intake import IntakeConfig
from tests.service.github.user.ticket.ticket.helpers import (
    TOKEN_PATH,
    a_github_config,
    an_intake_config,
    generate_private_key,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture(scope="session")
def private_key_pem() -> bytes:
    """Generate the private key of the GitHub App, once for the session.

    Returns:
        bytes: The key, in PEM format.
    """
    return generate_private_key()


@pytest.fixture
def server() -> Iterator[StandInServer]:
    """Start GitHub's stand-in with an answer for the installation token, and close it at the end.

    Yields:
        StandInServer: The running stand-in.
    """
    stand_in = StandInServer()
    try:
        stand_in.initialize()
        token = {"token": "ghs_installation_token", "expires_at": "2099-01-01T00:00:00Z"}
        stand_in.answer("POST", TOKEN_PATH, StandInAnswer(status=201, body=token))
        yield stand_in
    finally:
        stand_in.close()


@pytest.fixture
def intake(tmp_path: Path, private_key_pem: bytes) -> IntakeConfig:
    """Build the intake configuration, with the private key written in the folder of the test.

    Args:
        tmp_path (Path): The temporary folder of the test.
        private_key_pem (bytes): The private key of the GitHub App.

    Returns:
        IntakeConfig: The intake configuration.
    """
    return an_intake_config(tmp_path, private_key_pem)


@pytest.fixture
def github(server: StandInServer) -> GithubAppConfig:
    """Build the GitHub App configuration that points at the stand-in.

    Args:
        server (StandInServer): The running stand-in.

    Returns:
        GithubAppConfig: The GitHub App configuration.
    """
    return a_github_config(server.url)


@pytest.fixture
def requests(database: Database) -> RequestRepository:
    """Build the repository of the requests on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        RequestRepository: The repository of the requests.
    """
    return RequestRepository(database)


@pytest.fixture
def service(intake: IntakeConfig, github: GithubAppConfig, database: Database) -> UserTicketService:
    """Build the service of the user tickets on the stand-in and the database of the test.

    Args:
        intake (IntakeConfig): The intake configuration.
        github (GithubAppConfig): The GitHub App configuration.
        database (Database): The open database of the test.

    Returns:
        UserTicketService: The service under test.
    """
    return UserTicketService(intake, github, database)
