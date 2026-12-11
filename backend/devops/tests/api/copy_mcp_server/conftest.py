from __future__ import annotations

from pathlib import Path
from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.service.copy.masker import Masker
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.configuration.platform.database import DatabaseConfig
from tests.api.copy_mcp_server.helpers import build_app, seed_copies


@pytest.fixture
async def audit(copies: CopyRepository, masker: Masker) -> CopyRepository:
    """Seed the database with the two copies of the tests and return the repository that holds them.

    Args:
        copies (CopyRepository): The repository of the copies, on the database of the test.
        masker (Masker): The masker that turns the company snapshot into the ready copy.

    Returns:
        CopyRepository: The repository, to read the audit lines of the calls.
    """
    await seed_copies(copies, masker)
    return copies


@pytest.fixture
def client(audit: CopyRepository, database_config: DatabaseConfig, secrets_dir: Path) -> Iterator[TestClient]:
    """Start the application that mounts the MCP server, and yield a client of it.

    Args:
        audit (CopyRepository): The repository holding the seeded copies, so that the copies exist before the call.
        database_config (DatabaseConfig): The database of the test.
        secrets_dir (Path): The folder of the password files.

    Yields:
        TestClient: The client of the running application, closed when the test ends.
    """
    with TestClient(build_app(database_config, secrets_dir)) as test_client:
        yield test_client
