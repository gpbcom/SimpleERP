from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest

from erp_devops.models.config.intake.github_app_config import GithubAppConfig
from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.service.user_feature.user_feature_service import UserFeatureService
from erp_devops.storage.request.request_repository import RequestRepository
from tests.service.user_ticket.user_ticket_service.helpers import (
    TOKEN_PATH,
    a_github_config,
    an_intake_config,
    generate_private_key,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture(scope="session")
def private_key_pem() -> bytes:
    return generate_private_key()


@pytest.fixture
def server() -> Iterator[StandInServer]:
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
    return an_intake_config(tmp_path, private_key_pem)


@pytest.fixture
def github(server: StandInServer) -> GithubAppConfig:
    return a_github_config(server.url)


@pytest.fixture
def requests(intake: IntakeConfig) -> RequestRepository:
    return RequestRepository(Path(intake.records_dir))


@pytest.fixture
def service(intake: IntakeConfig, github: GithubAppConfig) -> UserFeatureService:
    return UserFeatureService(intake, github)
