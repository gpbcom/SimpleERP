from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.config.intake.intake_config import IntakeConfig
from erp_devops.service.ticket_draft.ticket_draft_service import TicketDraftService
from erp_devops.storage.request.request_repository import RequestRepository


@pytest.fixture
def intake(tmp_path: Path) -> IntakeConfig:
    return IntakeConfig(records_dir=str(tmp_path / "records"), secrets_dir=str(tmp_path / "secrets"))


@pytest.fixture
def requests(intake: IntakeConfig) -> RequestRepository:
    return RequestRepository(Path(intake.records_dir))


@pytest.fixture
def service(intake: IntakeConfig) -> TicketDraftService:
    return TicketDraftService(intake)
