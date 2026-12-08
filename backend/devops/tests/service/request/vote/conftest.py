from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from erp_devops.service.request.status import RequestStatusService
from erp_devops.service.request.vote import RequestVoteService
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.configuration.request.status_config.status_config import RequestStatusConfig
from tests.service.request.vote.support.decliner import Decliner
from tests.support.triage.fixed_clock import FixedClock

OWNER_COMPANY = "Acme SARL"
OWNER_REPORTER = "Jean Dupont"
TITLE = "Export the invoices to a spreadsheet"
REASON = "It does not fit the product for now."
THRESHOLD = 25
NOW = datetime(2026, 6, 1, 12, 0, tzinfo=UTC)
DECLINED_AT = datetime(2026, 5, 1, 9, 0, tzinfo=UTC)
CATALOG_TEXT = """\
texts:
  received: We have received your request.
  studied: We are looking at your request.
  planned: Your request is planned for release {release}.
  shipped: Your request ships in release {release}.
  declined: We will not do your request. {reason}
  studied-again: Enough companies asked for it, so we look at it again.
  factory-offer: This need is specific to your company, so we offer you the feature factory.
  factory-offer-reason: The need is specific to one company.
ai_disclosure: This message was written by the DevOps agents of SimpleERP, an AI.
"""


@pytest.fixture
def config(tmp_path: Path) -> RequestStatusConfig:
    catalog = tmp_path / "request-notices.yaml"
    catalog.write_text(CATALOG_TEXT, encoding="utf-8")
    return RequestStatusConfig(
        vote_threshold=THRESHOLD,
        statuses_path=str(tmp_path / "statuses.jsonl"),
        notices_path=str(tmp_path / "notices.jsonl"),
        webhooks_path=str(tmp_path / "webhooks.jsonl"),
        votes_path=str(tmp_path / "votes.jsonl"),
        notice_catalog_path=str(catalog),
    )


@pytest.fixture
def intake(tmp_path: Path) -> IntakeConfig:
    return IntakeConfig(records_dir=tmp_path / "records", secrets_dir=tmp_path / "secrets", retry_base_wait_ms=1)


@pytest.fixture
def clock() -> FixedClock:
    return FixedClock(NOW)


@pytest.fixture
def statuses(config: RequestStatusConfig, intake: IntakeConfig, clock: FixedClock) -> RequestStatusService:
    return RequestStatusService(config, intake, clock=clock.now)


@pytest.fixture
def service(
    config: RequestStatusConfig, intake: IntakeConfig, statuses: RequestStatusService, clock: FixedClock
) -> RequestVoteService:
    return RequestVoteService(config, intake, statuses=statuses, clock=clock.now)


@pytest.fixture
def notices(config: RequestStatusConfig) -> RequestStatusRepository:
    return RequestStatusRepository(Path(config.statuses_path), Path(config.notices_path), Path(config.webhooks_path))


@pytest.fixture
def decline(intake: IntakeConfig, statuses: RequestStatusService) -> Decliner:
    return Decliner(intake, statuses, OWNER_COMPANY, OWNER_REPORTER, TITLE, REASON, DECLINED_AT)
