from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture
def settings_file(tmp_path: Path) -> Path:
    """Write a ``databases.yaml`` with common values and two databases, whose keys are not sorted.

    Args:
        tmp_path (Path): The temporary folder of the test.

    Returns:
        Path: The file written.
    """
    path = tmp_path / "databases.yaml"
    path.write_text(
        "common:\n"
        "  host: db.internal\n"
        "  port: 5433\n"
        "  pool_size: 7\n"
        "  pool_timeout_s: 8\n"
        "  connect_timeout_s: 9\n"
        "databases:\n"
        "  outbox:\n"
        "    owner_user: outbox-owner\n"
        "    service_user: outbox-service\n"
        "    loader_user: outbox-loader\n"
        "    owner_password_key: outbox/owner-password\n"
        "    service_password_key: outbox/service-password\n"
        "    pool_size: 3\n"
        "  devops:\n"
        "    owner_user: devops-owner\n"
        "    service_user: devops-service\n"
        "    loader_user: devops-loader\n"
        "    owner_password_key: database/owner-password\n"
        "    service_password_key: database/service-password\n",
        encoding="utf-8",
    )
    return path
