from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterator

import pytest

from erp_devops.storage.github.github_app_client import GithubAppClient
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from erp_devops.storage.secrets.secret_file_reader import SecretFileReader
from tests.storage.github.github_app_client.helpers import (
    INSTALLATION_TOKEN,
    KEY_NAME,
    TOKEN_PATH,
    a_config,
    generate_key_pair,
    write_secret,
)
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture(scope="session")
def key_pair() -> Dict[str, str]:
    return generate_key_pair()


@pytest.fixture
def server() -> Iterator[StandInServer]:
    stand_in = StandInServer()
    try:
        stand_in.initialize()
        token = {"token": INSTALLATION_TOKEN, "expires_at": "2099-01-01T00:00:00Z"}
        stand_in.answer("POST", TOKEN_PATH, StandInAnswer(status=201, body=token))
        yield stand_in
    finally:
        stand_in.close()


@pytest.fixture
def client(server: StandInServer, tmp_path: Path, key_pair: Dict[str, str]) -> GithubAppClient:
    secrets_dir = tmp_path / "secrets"
    write_secret(secrets_dir, KEY_NAME, key_pair["private"])
    return GithubAppClient(a_config(server.url), SecretFileReader(secrets_dir))


@pytest.fixture
def repository(tmp_path: Path) -> IntakeRecordRepository:
    return IntakeRecordRepository(tmp_path / "records")
