from __future__ import annotations

from pathlib import Path
from socket import socket
from typing import Dict, Iterator

import pytest

from erp_devops.storage.user_ticket.user_ticket_repository import UserTicketRepository
from tests.storage.user_ticket.user_ticket_repository.helpers import (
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
def silent_url() -> Iterator[str]:
    """The address of a socket that takes connections and never answers."""
    listener = socket()
    try:
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        yield f"http://127.0.0.1:{listener.getsockname()[1]}"
    finally:
        listener.close()


@pytest.fixture
def repository(server: StandInServer, secrets_dir: Path) -> UserTicketRepository:
    return UserTicketRepository(a_config(server.url), secrets_dir)


@pytest.fixture
def logs() -> Iterator[LogCapture]:
    with LogCapture() as capture:
        yield capture
