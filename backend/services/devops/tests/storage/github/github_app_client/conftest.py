from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterator

import pytest

from erp_devops.storage.github.github_app_client import GithubAppClient
from erp_devops.storage.secrets.secret_file_reader import SecretFileReader
from tests.storage.github.github_app_client.helpers import (
    KEY_NAME,
    a_config,
    generate_key_pair,
    register_routes,
    write_secret,
)
from tests.support.logs.log_capture import LogCapture
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture(scope="session")
def key_pair() -> Dict[str, str]:
    return generate_key_pair()


@pytest.fixture
def secrets_dir(tmp_path: Path, key_pair: Dict[str, str]) -> Path:
    directory = tmp_path / "secrets"
    write_secret(directory, KEY_NAME, key_pair["private"])
    return directory


@pytest.fixture
def server() -> Iterator[StandInServer]:
    stand_in = StandInServer()
    try:
        stand_in.initialize()
        register_routes(stand_in)
        yield stand_in
    finally:
        stand_in.close()


@pytest.fixture
def client(server: StandInServer, secrets_dir: Path) -> GithubAppClient:
    return GithubAppClient(a_config(server.url), SecretFileReader(secrets_dir))


@pytest.fixture
def logs() -> Iterator[LogCapture]:
    with LogCapture() as capture:
        yield capture
