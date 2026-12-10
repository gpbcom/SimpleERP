from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Callable, Optional

import pytest

from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


@pytest.fixture
def statuses_path(tmp_path: Path) -> Path:
    return tmp_path / "statuses.jsonl"


@pytest.fixture
def notices_path(tmp_path: Path) -> Path:
    return tmp_path / "notices.jsonl"


@pytest.fixture
def webhooks_path(tmp_path: Path) -> Path:
    return tmp_path / "webhooks.jsonl"


@pytest.fixture
def repository(statuses_path: Path, notices_path: Path, webhooks_path: Path) -> RequestStatusRepository:
    return RequestStatusRepository(statuses_path, notices_path, webhooks_path)


@pytest.fixture
def comments_path(tmp_path: Path) -> Path:
    return tmp_path / "comments.jsonl"


@pytest.fixture
def ratings_path(tmp_path: Path) -> Path:
    return tmp_path / "ratings.jsonl"


@pytest.fixture
def offer_choices_path(tmp_path: Path) -> Path:
    return tmp_path / "offer-choices.jsonl"


@pytest.fixture
def customer_repository(
    statuses_path: Path,
    notices_path: Path,
    webhooks_path: Path,
    comments_path: Path,
    ratings_path: Path,
    offer_choices_path: Path,
) -> RequestStatusRepository:
    return RequestStatusRepository(
        statuses_path,
        notices_path,
        webhooks_path,
        comments_path=comments_path,
        ratings_path=ratings_path,
        offer_choices_path=offer_choices_path,
    )


def build_comment(
    request: int = 7, company: str = "company-secret-1", minute: int = 0, text: str = "Any news?"
) -> RequestComment:
    return RequestComment(
        request=request, company=CompanyId(value=company), text=text, created_at=START + timedelta(minutes=minute)
    )


@pytest.fixture
def a_comment() -> Callable[..., RequestComment]:
    return build_comment


def build_rating(
    request: int = 7, company: str = "company-secret-1", minute: int = 0, rating: int = 4
) -> RequestRating:
    return RequestRating(
        request=request, company=CompanyId(value=company), rating=rating, rated_at=START + timedelta(minutes=minute)
    )


@pytest.fixture
def a_rating() -> Callable[..., RequestRating]:
    return build_rating


def build_offer_choice(
    request: int = 7,
    company: str = "company-secret-1",
    minute: int = 0,
    choice: OfferChoice = OfferChoice.ACCEPTED,
) -> RequestOfferChoice:
    return RequestOfferChoice(
        request=request, company=CompanyId(value=company), choice=choice, chosen_at=START + timedelta(minutes=minute)
    )


@pytest.fixture
def an_offer_choice() -> Callable[..., RequestOfferChoice]:
    return build_offer_choice


def build_status(
    request: int = 7,
    status: RequestState = RequestState.RECEIVED,
    minute: int = 0,
    reason: Optional[str] = None,
    release: Optional[str] = None,
) -> RequestStatus:
    return RequestStatus(
        request=request,
        status=status,
        release=release,
        reason=reason,
        title=None,
        changed_at=START + timedelta(minutes=minute),
    )


@pytest.fixture
def a_status() -> Callable[..., RequestStatus]:
    return build_status


def build_notice(
    request: int = 7,
    company: str = "company-secret-1",
    channel: NoticeChannel = NoticeChannel.APP,
    minute: int = 0,
    text: str = "Your request was studied.",
) -> RequestNotice:
    return RequestNotice(
        request=request,
        company=CompanyId(value=company),
        reporter="reporter-secret-1",
        channel=channel,
        kind=NoticeKind.STATUS_CHANGED,
        status=RequestState.STUDIED,
        release=None,
        reason="reason-secret-1",
        text=text,
        ai_disclosed=True,
        factory_link=None,
        created_at=START + timedelta(minutes=minute),
    )


@pytest.fixture
def a_notice() -> Callable[..., RequestNotice]:
    return build_notice


def build_webhook(request: int = 7, company: str = "company-secret-1", minute: int = 0) -> RequestWebhook:
    return RequestWebhook(
        request=request,
        company=CompanyId(value=company),
        status=RequestState.PLANNED,
        release=None,
        reason=None,
        occurred_at=START + timedelta(minutes=minute),
    )


@pytest.fixture
def a_webhook() -> Callable[..., RequestWebhook]:
    return build_webhook
