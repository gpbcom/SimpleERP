from __future__ import annotations

from contextlib import asynccontextmanager
from functools import partial
from pathlib import Path
from typing import AsyncIterator, Iterator, List

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from erp_devops.api.exception_handlers.run_problem import RunProblemHandler
from erp_devops.api.v1.copy.copy import router
from erp_devops.service.copy.copy import CopyService
from erp_devops.storage.bases.database import Database
from erp_models.configuration.copy.copies import CopiesConfig
from erp_models.configuration.platform.database import DatabaseConfig

MASKING_CATALOG = Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "masking.yaml"
ERROR_CODES = MASKING_CATALOG.parent / "error-codes.yaml"
PERSONAL_VALUES: List[str] = [
    "Jeanne Martin",
    "jeanne.martin@example.fr",
    "+33 6 12 34 56 78",
    "FR7630006000011234567890189",
    "Paul Durand",
    "paul.durand@example.fr",
    "sk-test-0123456789abcdef",
    "eyJhbGciOi.test.token",
    "Luc Bernard",
    "luc.bernard@example.fr",
    "Anne Petit",
]


@asynccontextmanager
async def copy_lifespan(
    database_config: DatabaseConfig, secrets_dir: Path, copies_config: CopiesConfig, app: FastAPI
) -> AsyncIterator[None]:
    """Open the database of the test, build the service on it, and close it at the end.

    Args:
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files.
        copies_config (CopiesConfig): The settings of the copies.
        app (FastAPI): The application, whose state receives the service.

    Yields:
        None: While the application serves.
    """
    own = Database(database_config, secrets_dir)
    await own.open()
    app.state.copy_service = CopyService(copies_config, own)
    try:
        yield
    finally:
        await own.close()


@pytest.fixture
def personal_values() -> List[str]:
    """Return the personal values that no copy may leak.

    Returns:
        List[str]: A fresh copy of the personal values.
    """
    return list(PERSONAL_VALUES)


@pytest.fixture
def copies_config() -> CopiesConfig:
    """Build the copies configuration that uses the masking catalogue of the service.

    Returns:
        CopiesConfig: The configuration of the copies.
    """
    return CopiesConfig(masking_catalog_path=MASKING_CATALOG)


@pytest.fixture
def client(database_config: DatabaseConfig, secrets_dir: Path, copies_config: CopiesConfig) -> Iterator[TestClient]:
    """Serve a small application holding only the copy router, with the copy service on the test database.

    Args:
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files.
        copies_config (CopiesConfig): The settings of the copies.

    Yields:
        TestClient: The client of the running application.
    """
    app = FastAPI(lifespan=partial(copy_lifespan, database_config, secrets_dir, copies_config))
    RunProblemHandler(ERROR_CODES).register(app)
    app.include_router(router)
    with TestClient(app) as test_client:
        yield test_client
