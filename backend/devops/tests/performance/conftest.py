from __future__ import annotations

from typing import Dict, Iterator, Union

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from erp_models.configuration.github.app import GithubAppConfig
from tests.performance.data_filler import DataFiller
from tests.performance.measured_calls import MeasuredCalls
from tests.performance.statement_plans import StatementPlans
from tests.support.stand_in.stand_in_answer import StandInAnswer
from tests.support.stand_in.stand_in_server import StandInServer


@pytest.fixture
def owner_connection(database_config, secrets_dir) -> Dict[str, Union[str, int]]:
    """Return the arguments that open a connection of the owner user to the database of the test.

    Args:
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files, where the owner's password is read.

    Returns:
        Dict[str, Union[str, int]]: The host, port, database name, user and password of the owner.
    """
    password = (secrets_dir / database_config.owner_password_key).read_text(encoding="utf-8").strip()
    return {
        "host": database_config.host,
        "port": database_config.port,
        "dbname": database_config.name,
        "user": database_config.owner_user,
        "password": password,
    }


@pytest.fixture
def filled(database, owner_connection) -> Dict[str, Union[str, int]]:
    """Fill the tables with 100,000 rows each, once for the test, and give the owner's connection.

    Args:
        database (Database): The open database of the test, so that it exists before it is filled.
        owner_connection (Dict[str, Union[str, int]]): The arguments of the owner's connection.

    Returns:
        Dict[str, Union[str, int]]: The arguments of the owner's connection, to read the plans.
    """
    DataFiller(owner_connection).fill()
    return owner_connection


@pytest.fixture
def calls(database, filled) -> MeasuredCalls:
    """Return the repositories on the filled database.

    Args:
        database (Database): The open database of the test.
        filled (Dict[str, Union[str, int]]): The owner's connection, which only orders the fixture after the fill.

    Returns:
        MeasuredCalls: The repositories whose calls the tests measure.
    """
    return MeasuredCalls(database)


@pytest.fixture
def plans(database, filled) -> StatementPlans:
    """Return what captures the statements and asks for their plan.

    Args:
        database (Database): The open database of the test, whose engine is captured.
        filled (Dict[str, Union[str, int]]): The owner's connection, used to ask for the plans.

    Returns:
        StatementPlans: The capture of the statements and their plans.
    """
    return StatementPlans(database.engine, filled)


@pytest.fixture
def stand_in(secrets_dir) -> Iterator[StandInServer]:
    """Start GitHub's stand-in, and write the key of the App that signs the token requests.

    Args:
        secrets_dir (Path): The folder of the password files, where the private key of the App is written.

    Yields:
        StandInServer: The running stand-in, which answers the token and the search requests, closed at the end.
    """
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    (secrets_dir / GithubAppConfig().private_key_key).write_bytes(pem)
    server = StandInServer()
    server.initialize()
    try:
        server.answer(
            "POST",
            "/app/installations/1/access_tokens",
            StandInAnswer(status=201, body={"token": "ghs_installation", "expires_at": "2099-01-01T00:00:00Z"}),
        )
        server.answer("GET", "/search/issues", StandInAnswer(status=200, body={"total_count": 0, "items": []}))
        yield server
    finally:
        server.close()
