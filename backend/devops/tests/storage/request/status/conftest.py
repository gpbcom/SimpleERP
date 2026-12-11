from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Callable, Optional

import pytest

from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.support.postgres.ticket_filer import TicketFiler

START = datetime(2026, 1, 1, 10, 0, tzinfo=UTC)


@pytest.fixture
async def repository(database: Database, tickets: TicketFiler) -> RequestStatusRepository:
    """Open the status repository on a database that holds four tickets of three companies.

    Args:
        database (Database): The open database of the test.
        tickets (TicketFiler): The filer of tickets and their submissions.

    Returns:
        RequestStatusRepository: The repository under test, with tickets 7 to 10 filed.
    """
    for number in (7, 8):
        await tickets.file(
            number=number,
            company=CompanyId(value="company-secret-1"),
            reporter="reporter-secret-1",
            submission_id=RecordId(value=f"sub-{number}"),
            route=IntakeRoute.PUBLIC_ISSUE,
            kind=RequestKind.FEATURE,
            feature=None,
        )
    for number, company in ((9, "company-secret-2"), (10, "company-other")):
        await tickets.file(
            number=number,
            company=CompanyId(value=company),
            reporter="reporter-secret-2",
            submission_id=RecordId(value=f"sub-{number}"),
            route=IntakeRoute.PUBLIC_ISSUE,
            kind=RequestKind.BUG,
            feature=None,
        )
    return RequestStatusRepository(database)


def build_comment(
    request: int = 7, company: str = "company-secret-1", minute: int = 0, text: str = "Any news?"
) -> RequestComment:
    """Build a request comment.

    Args:
        request (int): The number of the request.
        company (str): The company of the record.
        minute (int): The minutes after the start of the test clock.
        text (str): The text of the comment.

    Returns:
        RequestComment: The comment built.
    """
    return RequestComment(
        request=request, company=CompanyId(value=company), text=text, created_at=START + timedelta(minutes=minute)
    )


@pytest.fixture
def a_comment() -> Callable[..., RequestComment]:
    """Give the builder of request comments.

    Returns:
        Callable[..., RequestComment]: The ``build_comment`` function.
    """
    return build_comment


def build_rating(
    request: int = 7, company: str = "company-secret-1", minute: int = 0, rating: int = 4
) -> RequestRating:
    """Build a request rating.

    Args:
        request (int): The number of the request.
        company (str): The company of the record.
        minute (int): The minutes after the start of the test clock.
        rating (int): The rating given.

    Returns:
        RequestRating: The rating built.
    """
    return RequestRating(
        request=request, company=CompanyId(value=company), rating=rating, rated_at=START + timedelta(minutes=minute)
    )


@pytest.fixture
def a_rating() -> Callable[..., RequestRating]:
    """Give the builder of request ratings.

    Returns:
        Callable[..., RequestRating]: The ``build_rating`` function.
    """
    return build_rating


def build_offer_choice(
    request: int = 7,
    company: str = "company-secret-1",
    minute: int = 0,
    choice: OfferChoice = OfferChoice.ACCEPTED,
) -> RequestOfferChoice:
    """Build a request offer choice.

    Args:
        request (int): The number of the request.
        company (str): The company of the record.
        minute (int): The minutes after the start of the test clock.
        choice (OfferChoice): The choice made.

    Returns:
        RequestOfferChoice: The offer choice built.
    """
    return RequestOfferChoice(
        request=request, company=CompanyId(value=company), choice=choice, chosen_at=START + timedelta(minutes=minute)
    )


@pytest.fixture
def an_offer_choice() -> Callable[..., RequestOfferChoice]:
    """Give the builder of request offer choices.

    Returns:
        Callable[..., RequestOfferChoice]: The ``build_offer_choice`` function.
    """
    return build_offer_choice


def build_status(
    request: int = 7,
    status: RequestState = RequestState.RECEIVED,
    minute: int = 0,
    reason: Optional[str] = None,
    release: Optional[str] = None,
) -> RequestStatus:
    """Build a request status.

    Args:
        request (int): The number of the request.
        status (RequestState): The state of the request.
        minute (int): The minutes after the start of the test clock.
        reason (Optional[str]): The reason of the status, if any.
        release (Optional[str]): The release of the status, if any.

    Returns:
        RequestStatus: The status built.
    """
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
    """Give the builder of request statuses.

    Returns:
        Callable[..., RequestStatus]: The ``build_status`` function.
    """
    return build_status


def build_notice(
    request: int = 7,
    company: str = "company-secret-1",
    channel: NoticeChannel = NoticeChannel.APP,
    kind: NoticeKind = NoticeKind.STATUS_CHANGED,
    minute: int = 0,
    text: str = "Your request was studied.",
) -> RequestNotice:
    """Build a request notice.

    Args:
        request (int): The number of the request.
        company (str): The company of the record.
        channel (NoticeChannel): The channel of the notice.
        kind (NoticeKind): The kind of the notice.
        minute (int): The minutes after the start of the test clock.
        text (str): The text of the notice.

    Returns:
        RequestNotice: The notice built.
    """
    return RequestNotice(
        request=request,
        company=CompanyId(value=company),
        reporter="reporter-secret-1",
        channel=channel,
        kind=kind,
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
    """Give the builder of request notices.

    Returns:
        Callable[..., RequestNotice]: The ``build_notice`` function.
    """
    return build_notice


def build_webhook(request: int = 7, company: str = "company-secret-1", minute: int = 0) -> RequestWebhook:
    """Build a request webhook.

    Args:
        request (int): The number of the request.
        company (str): The company of the record.
        minute (int): The minutes after the start of the test clock.

    Returns:
        RequestWebhook: The webhook built.
    """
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
    """Give the builder of request webhooks.

    Returns:
        Callable[..., RequestWebhook]: The ``build_webhook`` function.
    """
    return build_webhook
