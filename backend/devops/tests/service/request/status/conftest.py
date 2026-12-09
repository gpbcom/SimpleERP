from __future__ import annotations

from datetime import UTC, datetime
from functools import partial
from pathlib import Path
from typing import Awaitable, Callable

import pytest

from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.request.status import RequestStatusRepository
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.catalogs.request.notice_catalog.notice_catalog import RequestNoticeCatalog
from erp_models.configuration.request.intake_config.intake_config import IntakeConfig
from erp_models.configuration.request.status_config.status_config import RequestStatusConfig
from erp_models.records.request.intake_record.intake_record import IntakeRecord
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.vote.vote import RequestVote
from tests.service.request.status.seeding.seeding import cast_vote, make_change, seed_record
from tests.support.triage.fixed_clock import FixedClock

CATALOG_TEXT = """\
texts:
  received: We have received your request.
  studied: We have looked at your request.
  planned: Your request is planned for release {release}.
  shipped: Your request is delivered in release {release}.
  declined: "We will not do your request. The reason is: {reason}"
  studied-again: We are looking at your declined request again.
  factory-offer: This need is specific to your company. The feature factory can build it for you.
  factory-offer-reason: This need is useful to one company only.
ai_disclosure: This message was written by the DevOps agents of SimpleERP, an AI.
"""


@pytest.fixture
def now() -> datetime:
    return datetime(2026, 12, 1, 12, 0, tzinfo=UTC)


@pytest.fixture
def changed_at() -> datetime:
    return datetime(2026, 11, 30, 9, 30, tzinfo=UTC)


@pytest.fixture
def clock(now: datetime) -> FixedClock:
    return FixedClock(now)


@pytest.fixture
def intake_config(tmp_path: Path) -> IntakeConfig:
    return IntakeConfig(records_dir=str(tmp_path / "records"))


@pytest.fixture
def config(tmp_path: Path) -> RequestStatusConfig:
    data = tmp_path / "data"
    data.mkdir()
    catalog = tmp_path / "request-notices.yaml"
    catalog.write_text(CATALOG_TEXT, encoding="utf-8")
    return RequestStatusConfig(
        statuses_path=str(data / "statuses.jsonl"),
        notices_path=str(data / "notices.jsonl"),
        webhooks_path=str(data / "webhooks.jsonl"),
        votes_path=str(data / "votes.jsonl"),
        comments_path=str(data / "comments.jsonl"),
        ratings_path=str(data / "ratings.jsonl"),
        offer_choices_path=str(data / "offer-choices.jsonl"),
        notice_catalog_path=str(catalog),
    )


@pytest.fixture
def catalog(config: RequestStatusConfig) -> RequestNoticeCatalog:
    return RequestNoticeCatalog.load(Path(config.notice_catalog_path))


@pytest.fixture
def statuses(config: RequestStatusConfig) -> RequestStatusRepository:
    return RequestStatusRepository(
        Path(config.statuses_path),
        Path(config.notices_path),
        Path(config.webhooks_path),
        comments_path=Path(config.comments_path),
        ratings_path=Path(config.ratings_path),
        offer_choices_path=Path(config.offer_choices_path),
    )


@pytest.fixture
def votes(config: RequestStatusConfig) -> RequestVoteRepository:
    return RequestVoteRepository(Path(config.votes_path))


@pytest.fixture
def requests(intake_config: IntakeConfig) -> RequestRepository:
    return RequestRepository(Path(intake_config.records_dir))


@pytest.fixture
def service(
    config: RequestStatusConfig,
    intake_config: IntakeConfig,
    statuses: RequestStatusRepository,
    votes: RequestVoteRepository,
    requests: RequestRepository,
    catalog: RequestNoticeCatalog,
    clock: FixedClock,
) -> RequestStatusService:
    return RequestStatusService(config, intake_config, statuses, votes, requests, catalog, clock.now)


@pytest.fixture
def seed(requests: RequestRepository, intake_config: IntakeConfig) -> Callable[..., Awaitable[IntakeRecord]]:
    return partial(seed_record, requests, intake_config)


@pytest.fixture
def vote(votes: RequestVoteRepository, now: datetime) -> Callable[..., Awaitable[RequestVote]]:
    return partial(cast_vote, votes, now)


@pytest.fixture
def change(changed_at: datetime) -> Callable[..., RequestStatus]:
    return partial(make_change, changed_at)
