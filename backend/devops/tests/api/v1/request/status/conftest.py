from __future__ import annotations

from pathlib import Path
from typing import Dict

import pytest
from fastapi.testclient import TestClient
from pydantic import JsonValue

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops_config.devops_config import DevOpsConfig
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from tests.api.v1.request.status.seeder import RequestStatusSeeder


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    store = StoreConfig(
        runs_path=str(tmp_path / "runs.jsonl"),
        rights_path=str(tmp_path / "rights.jsonl"),
        audit_path=str(tmp_path / "audit.jsonl"),
    )
    status_paths: Dict[str, JsonValue] = {
        "statuses_path": str(tmp_path / "statuses.jsonl"),
        "notices_path": str(tmp_path / "notices.jsonl"),
        "webhooks_path": str(tmp_path / "webhooks.jsonl"),
        "votes_path": str(tmp_path / "votes.jsonl"),
        "comments_path": str(tmp_path / "comments.jsonl"),
        "ratings_path": str(tmp_path / "ratings.jsonl"),
        "offer_choices_path": str(tmp_path / "offer-choices.jsonl"),
    }
    options: Dict[str, JsonValue] = {
        "store": store,
        "intake": IntakeConfig(records_dir=tmp_path / "intake"),
        "request_status": status_paths,
    }
    return TestClient(AppFactory(DevOpsConfig(**options)).build())


@pytest.fixture
def seed(tmp_path: Path) -> RequestStatusSeeder:
    return RequestStatusSeeder(tmp_path / "intake")
