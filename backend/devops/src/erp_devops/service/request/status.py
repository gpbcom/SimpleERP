from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from pathlib import Path
from typing import Callable, ClassVar, Dict, List, Optional, Set, Tuple

# Third-party imports
from pydantic import JsonValue

# First-party imports
from erp_devops.service.bases.paged import PagedService
from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.request.exceptions import (
    SERequestStatusFactoryOfferRefusedError,
    SERequestStatusNotShippedError,
    SERequestStatusOfferChoiceMadeError,
    SERequestStatusReasonMissingError,
    SERequestStatusTransitionError,
    SERequestStatusUnknownRequestError,
)
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.exceptions import SERequestOfferChoiceAlreadyStoredError
from erp_devops.storage.request.internals.enums import RequestRecord, RequestStatusRecord
from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.request.status import RequestStatusRepository
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_devops.utils.clock.clock import Clock
from erp_models.base.no_payload import NoPayload
from erp_models.catalogs.request.notice import RequestNoticeCatalog
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.status import RequestStatusConfig
from erp_models.ids.company_id import CompanyId
from erp_models.paging.list_page import ListPage
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.enums import RequestState
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.requests.request.intake.enums import GithubEventAction, GithubStateReason, IntakeRoute
from erp_models.schema.requests.request.intake.github_event import GithubRequestEvent
from erp_models.schema.requests.request.request.comment_posting import CommentPosting
from erp_models.schema.requests.request.request.offer_choosing import OfferChoosing
from erp_models.schema.requests.request.request.rating_giving import RatingGiving
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from erp_models.schema.responses.request.request.factory_offer import FactoryOffer
from erp_models.schema.responses.request.status.item import RequestStatusItem


class RequestStatusService(PagedService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery]):
    """Follow the status of each request, tell its reporters and its voters, and offer the feature factory.

    Attributes:
        TRANSITIONS (Dict[RequestState, Tuple[RequestState, ...]]): The statuses each status may move to.
        CHANNELS (Tuple[NoticeChannel, ...]): The channels every reporter is told on.
        VIEWS (Tuple[ReadView, ...]): The saved views of the request list, the first being the default.
        FACETS (Tuple[str, ...]): The facets of the request list, which are also its filters.
        SHIP_BATCH_SIZE (int): How many planned requests a release ships in each batch.
        config (RequestStatusConfig): Where the statuses, notices, webhooks, votes and texts are kept.
        intake (IntakeConfig): The intake configuration, whose folder holds the reporters' records.
        database (Database): The database whose transactions make each change atomic.
        statuses (RequestStatusRepository): Where the status changes, notices and webhooks are kept.
        votes (RequestVoteRepository): Where the votes on declined requests are kept.
        requests (RequestRepository): Where the intake records, and so the reporters, are kept.
        catalog (RequestNoticeCatalog): The plain words of the notices.
        clock (Clock): Gives the current timezone-aware time, from the given clock or the system.
        logger (Logger): Logger instance.

    Notes:
        - The reporters of a request are the intake records of its ticket number that took the public issue route.
          **A record of the private advisory or person route never reaches a status, a notice or a webhook**
          (BR-F25-12).
        - ``create`` records one change and tells the reporters, ``record`` maps a GitHub event to changes,
          ``offer_factory`` declines a need of one company and offers the feature factory (BR-F25-10) and
          ``study_again`` reopens a declined request (BR-F25-17).
        - ``get_own`` answers one company about a request it reported, ``list_notices`` lists its app notices and
          ``list_declined`` lists the declined requests that stay public as votes, which ``count_declined`` counts.
        - ``list_comments``, ``add_comment``, ``rate``, ``get_factory_offer`` and ``choose_factory_offer`` serve a
          company on the requests it reported only (UC-F25-14 to UC-F25-16): another company's request is not found.
        - A rating needs a shipped request and the last one wins. An offer is chosen once, and the choice changes no
          status and writes no F19 link, since F19 is P11.
        - ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, since every change stays for the audit.
        - **No company, reporter, reason, title or text is logged**, only request numbers, statuses and counts.
    """

    TRANSITIONS: ClassVar[Dict[RequestState, Tuple[RequestState, ...]]] = {
        RequestState.RECEIVED: (RequestState.STUDIED, RequestState.PLANNED, RequestState.DECLINED),
        RequestState.STUDIED: (RequestState.PLANNED, RequestState.DECLINED),
        RequestState.PLANNED: (RequestState.PLANNED, RequestState.SHIPPED, RequestState.DECLINED),
        RequestState.DECLINED: (RequestState.STUDIED,),
        RequestState.SHIPPED: (),
    }
    CHANNELS: ClassVar[Tuple[NoticeChannel, ...]] = (NoticeChannel.APP, NoticeChannel.EMAIL)
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state", "status")
    SHIP_BATCH_SIZE: ClassVar[int] = 100

    def __init__(
        self,
        config: RequestStatusConfig,
        intake: IntakeConfig,
        database: Database,
        statuses: Optional[RequestStatusRepository] = None,
        votes: Optional[RequestVoteRepository] = None,
        requests: Optional[RequestRepository] = None,
        catalog: Optional[RequestNoticeCatalog] = None,
        clock: Optional[Callable[[], datetime]] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service and load its catalogue.

        Args:
            config (RequestStatusConfig): Where the statuses, notices, webhooks, votes and texts are kept.
            intake (IntakeConfig): The intake configuration.
            database (Database): The open database.
            statuses (Optional[RequestStatusRepository]): Where the changes are kept, or the default repository.
            votes (Optional[RequestVoteRepository]): Where the votes are kept, or the default repository.
            requests (Optional[RequestRepository]): Where the intake records are kept, or the default repository.
            catalog (Optional[RequestNoticeCatalog]): The plain words of the notices, or the configured file.
            clock (Optional[Callable[[], datetime]]): Returns the current time, or ``None`` for the system clock.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.intake = intake
        self.clock = Clock(clock)
        self.logger = logger if logger else getLogger(__name__)
        self.database = database
        self.statuses = statuses if statuses else RequestStatusRepository(database)
        self.votes = votes if votes else RequestVoteRepository(database)
        self.requests = requests if requests else RequestRepository(database)
        self.catalog = catalog if catalog else RequestNoticeCatalog.load(Path(config.notice_catalog_path))

    ############################
    # Internal Helpers Methods #
    ############################

    def _is_same(self, last: Optional[RequestStatus], status: RequestState, release: Optional[str]) -> bool:
        """Tell whether a change repeats the last one.

        Args:
            last (Optional[RequestStatus]): The last change of the request.
            status (RequestState): The status asked for.
            release (Optional[str]): The release asked for.

        Returns:
            bool: ``True`` when the last change has the same status and release.
        """
        return last is not None and last.status is status and last.release == release

    def _is_allowed(self, last: Optional[RequestStatus], status: RequestState) -> bool:
        """Tell whether the table lets a request move to a status.

        Args:
            last (Optional[RequestStatus]): The last change of the request.
            status (RequestState): The status asked for.

        Returns:
            bool: ``True`` when the move is allowed, a first ``RECEIVED`` change included.
        """
        if last is None:
            self.logger.debug("Checking a first change to %s.", status.value)
            return status is RequestState.RECEIVED or status in self.TRANSITIONS[RequestState.RECEIVED]
        return status in self.TRANSITIONS[last.status]

    def _item(self, record: IntakeRecord, last: Optional[RequestStatus]) -> RequestStatusItem:
        """Build what a customer reads of one of its requests.

        Args:
            record (IntakeRecord): The intake record.
            last (Optional[RequestStatus]): The last change of its request, if any.

        Returns:
            RequestStatusItem: The reference, the kind and the status, ``RECEIVED`` without a change.
        """
        self.logger.debug("Built the item of request %s.", record.ticket_number)
        return RequestStatusItem(
            reference=record.submission.submission_id,
            request=record.ticket_number,
            kind=record.submission.request.kind,
            status=last.status if last else RequestState.RECEIVED,
            release=last.release if last else None,
            reason=last.reason if last else None,
            changed_at=last.changed_at if last else None,
        )

    def _notice(
        self,
        status: RequestStatus,
        company: CompanyId,
        reporter: Optional[str],
        channel: NoticeChannel,
        kind: NoticeKind,
        text: str,
    ) -> RequestNotice:
        """Build one notice of a change.

        Args:
            status (RequestStatus): The change told.
            company (CompanyId): The company told.
            reporter (Optional[str]): The person told, ``None`` for a voting company.
            channel (NoticeChannel): Where the notice reaches the person.
            kind (NoticeKind): What the notice tells.
            text (str): The plain words, the disclosure included.

        Returns:
            RequestNotice: The notice, made now.
        """
        self.logger.debug("Built a %s notice for request %s.", kind.value, status.request)
        return RequestNotice(
            request=status.request,
            company=company,
            reporter=reporter,
            channel=channel,
            kind=kind,
            status=status.status,
            release=status.release,
            reason=status.reason,
            text=text,
            ai_disclosed=True,
            created_at=self.clock.now(),
        )

    def _row(self, item: RequestStatusItem) -> Dict[str, JsonValue]:
        """Build the row of the list from an item.

        Args:
            item (RequestStatusItem): What the customer reads of one request.

        Returns:
            Dict[str, JsonValue]: The item as JSON, plus ``state``, equal to ``status``.
        """
        self.logger.debug("Built the row of request %s.", item.request)
        row = item.model_dump(mode="json")
        row["state"] = row["status"]
        return row

    def _offer_of(self, notice: RequestNotice, choice: Optional[RequestOfferChoice]) -> FactoryOffer:
        """Build the offer a notice tells, with the company's choice.

        Args:
            notice (RequestNotice): The factory offer notice.
            choice (Optional[RequestOfferChoice]): The choice of the company, if made.

        Returns:
            FactoryOffer: The offer, with its choice and the time of it when made.
        """
        self.logger.debug("Built the offer of request %s.", notice.request)
        return FactoryOffer(
            request=notice.request,
            text=notice.text,
            offered_at=notice.created_at,
            factory_link=notice.factory_link,
            choice=choice.choice if choice else None,
            chosen_at=choice.chosen_at if choice else None,
        )

    def _release_of(self, milestone: Optional[str]) -> Optional[str]:
        """Read a release from a milestone or a tag name.

        Args:
            milestone (Optional[str]): The name, with at most one leading ``v``.

        Returns:
            Optional[str]: The release, or ``None`` when the name is not one.
        """
        if milestone is None:
            self.logger.debug("No milestone to read a release from.")
            return None
        name = milestone[1:] if milestone.startswith("v") else milestone
        return name if RequestStatus.RELEASE_PATTERN.fullmatch(name) else None

    def _reporter_notices(
        self,
        stored: RequestStatus,
        reporters: List[IntakeRecord],
        kind: NoticeKind,
        text: str,
        keep_reason: bool = True,
    ) -> List[RequestNotice]:
        """Build one notice per reporter and channel, each company and reporter pair once.

        Args:
            stored (RequestStatus): The change told.
            reporters (List[IntakeRecord]): The records of the public reporters.
            kind (NoticeKind): The kind of the notices.
            text (str): The text of the notices.
            keep_reason (bool): Whether the notices carry the reason of the change.

        Returns:
            List[RequestNotice]: The notices to write.
        """
        notices: List[RequestNotice] = []
        told: Set[Tuple[str, str]] = set()
        for record in reporters:
            company = record.submission.request.company
            reporter = record.submission.request.reporter
            if (company.value, reporter) in told:
                continue
            told.add((company.value, reporter))
            for channel in self.CHANNELS:
                notice = self._notice(stored, company, reporter, channel, kind, text)
                if not keep_reason:
                    notice = notice.model_copy(update={"reason": None})
                notices.append(notice)
        self.logger.debug("Built %d notices for request %d.", len(notices), stored.request)
        return notices

    def _webhooks(self, stored: RequestStatus, reporters: List[IntakeRecord]) -> List[RequestWebhook]:
        """Build one webhook per reporting company.

        Args:
            stored (RequestStatus): The change told.
            reporters (List[IntakeRecord]): The records of the public reporters.

        Returns:
            List[RequestWebhook]: The webhooks to write.
        """
        companies: List[CompanyId] = []
        for record in reporters:
            company = record.submission.request.company
            if company not in companies:
                companies.append(company)
        self.logger.debug("Built %d webhooks for request %d.", len(companies), stored.request)
        return [
            RequestWebhook(
                request=stored.request,
                company=company,
                status=stored.status,
                release=stored.release,
                reason=stored.reason,
                occurred_at=stored.changed_at,
            )
            for company in companies
        ]

    async def _owned(self, company: CompanyId, request: int) -> IntakeRecord:
        """Find the record of a request that a company reported.

        Args:
            company (CompanyId): The company that asks.
            request (int): The request number.

        Returns:
            IntakeRecord: The first public record of the company on the request.

        Raises:
            SEReadNotFoundError: If the company reported no such request, which is also the answer for another
                company's request.
        """
        record = await self.requests.read(record=RequestRecord.REPORTED, request=request, company=company)
        if record is None or record.route is not IntakeRoute.PUBLIC_ISSUE:
            self.logger.error("Request %d is not one the company reported.", request)
            raise SEReadNotFoundError("The request does not exist.")
        return record

    async def _offer_notice(self, company: CompanyId, request: int) -> RequestNotice:
        """Find the newest app notice of a factory offer on a request.

        Args:
            company (CompanyId): The company that asks.
            request (int): The request number.

        Returns:
            RequestNotice: The newest app notice of kind ``factory-offer`` of the company on the request.

        Raises:
            SEReadNotFoundError: If the company has no such notice.
        """
        notice = await self.statuses.read(record=RequestStatusRecord.OFFER_NOTICE, request=request, company=company)
        if notice is None:
            self.logger.error("Request %d has no factory offer for the company.", request)
            raise SEReadNotFoundError("The offer does not exist.")
        return notice

    async def _reporters(self, request: int) -> List[IntakeRecord]:
        """List the records of the public reporters of a request.

        Args:
            request (int): The request number.

        Returns:
            List[IntakeRecord]: The records of the request that took the public issue route.
        """
        records = await self.requests.list(record=RequestRecord.REPORTER, request=request)
        found = [record for record in records if record.route is IntakeRoute.PUBLIC_ISSUE]
        self.logger.debug("Found %d public reporters for request %d.", len(found), request)
        return found

    async def _voting_companies(self, request: int) -> List[CompanyId]:
        """List the companies with a counted vote on a request.

        Args:
            request (int): The request number.

        Returns:
            List[CompanyId]: The distinct companies, in the order of their votes.
        """
        companies: List[CompanyId] = []
        seen: Set[str] = set()
        for vote in await self.votes.list(request):
            if vote.company.value not in seen:
                seen.add(vote.company.value)
                companies.append(vote.company)
        self.logger.debug("Found %d voting companies for request %d.", len(companies), request)
        return companies

    async def _voter_notices(
        self, stored: RequestStatus, reporters: List[IntakeRecord], last: Optional[RequestStatus]
    ) -> List[RequestNotice]:
        """Build the notices that tell the voting companies that a request shipped or is studied again.

        Args:
            stored (RequestStatus): The change told.
            reporters (List[IntakeRecord]): The records of the public reporters, who are told apart.
            last (Optional[RequestStatus]): The change before it.

        Returns:
            List[RequestNotice]: The notices to write, empty when the status tells no voter.
        """
        match stored.status:
            case RequestState.SHIPPED:
                self.logger.info("Telling the voters of request %d that it shipped.", stored.request)
                kind = NoticeKind.SHIPPED
                text = self.catalog.text("shipped", stored.release)
            case RequestState.STUDIED if last is not None and last.status is RequestState.DECLINED:
                self.logger.info("Telling the voters of request %d that it is studied again.", stored.request)
                kind = NoticeKind.STUDIED_AGAIN
                text = self.catalog.text("studied-again")
            case _:
                self.logger.info(
                    "The voters of request %d are not told of the status %s.", stored.request, stored.status.value
                )
                return []
        owners = {record.submission.request.company.value for record in reporters}
        voters = [company for company in await self._voting_companies(stored.request) if company.value not in owners]
        notices = [
            self._notice(stored, company, None, channel, kind, text) for company in voters for channel in self.CHANNELS
        ]
        self.logger.info("Built the notices of %d voting companies of request %d.", len(voters), stored.request)
        return notices

    async def _write(
        self, payload: RequestStatus, reporters: List[IntakeRecord], last: Optional[RequestStatus]
    ) -> RequestStatus:
        """Write a checked change with its notices and webhooks, in the open transaction.

        Args:
            payload (RequestStatus): The change to record.
            reporters (List[IntakeRecord]): The records of the public reporters.
            last (Optional[RequestStatus]): The change before it, read for update.

        Returns:
            RequestStatus: The change stored.
        """
        change = payload.model_copy(update={"title": payload.title or (last.title if last else None)})
        stored = await self.statuses.create(change)
        kind = NoticeKind.SHIPPED if stored.status is RequestState.SHIPPED else NoticeKind.STATUS_CHANGED
        text = self.catalog.text(stored.status.value, stored.release, stored.reason)
        notices = self._reporter_notices(stored, reporters, kind, text)
        reporter_count = len(notices) // len(self.CHANNELS)
        notices.extend(await self._voter_notices(stored, reporters, last))
        await self.statuses.create(notices)
        await self.statuses.create(self._webhooks(stored, reporters))
        self.logger.info("Told %d reporters of request %d.", reporter_count, stored.request)
        self.logger.info("Request %d is now %s.", stored.request, stored.status.value)
        return stored

    async def _apply(self, request: int, change: RequestStatus) -> Optional[RequestStatus]:
        """Record the change of an event, or skip it without raising.

        Args:
            request (int): The request number.
            change (RequestStatus): The change the event gives.

        Returns:
            Optional[RequestStatus]: The change recorded, or ``None`` when it was skipped.
        """
        async with self.database.transaction():
            reporters = await self._reporters(request)
            if not reporters:
                self.logger.debug("Skipped request %d: no public reporter filed it.", request)
                return None
            last = await self.statuses.read(request, for_update=True)
            if self._is_same(last, change.status, change.release):
                self.logger.debug("Skipped request %d: it already is %s.", request, change.status.value)
                return None
            if not self._is_allowed(last, change.status):
                self.logger.warning("Skipped request %d: it cannot move to %s.", request, change.status.value)
                return None
            return await self._write(change, reporters, last)

    async def _ship(self, event: GithubRequestEvent) -> List[RequestStatus]:
        """Ship every request planned for the release an event publishes.

        Args:
            event (GithubRequestEvent): The ``PUBLISHED`` event.

        Returns:
            List[RequestStatus]: The changes made, possibly none.
        """
        release = self._release_of(event.release)
        if release is None:
            self.logger.debug("The published event names no release.")
            return []
        shipped: List[RequestStatus] = []
        after = 0
        while True:
            batch = await self.statuses.list(
                record=RequestStatusRecord.PLANNED, release=release, after=after, limit=self.SHIP_BATCH_SIZE
            )
            for last in batch:
                change = RequestStatus(
                    request=last.request,
                    status=RequestState.SHIPPED,
                    release=release,
                    title=event.title,
                    changed_at=event.occurred_at,
                )
                applied = await self._apply(last.request, change)
                if applied is not None:
                    shipped.append(applied)
            if len(batch) < self.SHIP_BATCH_SIZE:
                break
            after = batch[-1].request
        self.logger.info("Shipped %d requests.", len(shipped))
        return shipped

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestStatus) -> RequestStatus:
        """Record one status change and tell the reporters, the webhooks and the voters.

        Args:
            payload (RequestStatus): The change to record.

        Returns:
            RequestStatus: The change stored, or the last one when the payload repeats it.

        Raises:
            SERequestStatusUnknownRequestError: If no public reporter filed the request.
            SERequestStatusTransitionError: If the table does not allow the change.
        """
        self.logger.info("Start recording a status change of request %d.", payload.request)
        async with self.database.transaction():
            reporters = await self._reporters(payload.request)
            if not reporters:
                self.logger.error("Request %d has no public reporter.", payload.request)
                raise SERequestStatusUnknownRequestError(
                    f"Unknown request: {payload.request!r}. "  # noqa: E501
                    "Must be a request that a public reporter filed."
                )
            last = await self.statuses.read(payload.request, for_update=True)
            if last is not None and self._is_same(last, payload.status, payload.release):
                self.logger.debug("Request %d already is %s.", payload.request, payload.status.value)
                return last
            if not self._is_allowed(last, payload.status):
                self.logger.error(
                    "Request %d cannot move from %s to %s.",
                    payload.request,
                    last.status.value if last else RequestState.RECEIVED.value,
                    payload.status.value,
                )
                raise SERequestStatusTransitionError(
                    f"Invalid status: {payload.status.value!r}. "  # noqa: E501
                    "Must be one the table of transitions allows."
                )
            return await self._write(payload, reporters, last)

    async def record(self, event: GithubRequestEvent) -> List[RequestStatus]:
        """Turn one GitHub event into the status changes it gives.

        Args:
            event (GithubRequestEvent): The event of the user issues.

        Returns:
            List[RequestStatus]: The changes made, possibly none.

        Raises:
            SERequestStatusReasonMissingError: If an issue is closed as not planned without a reason.
        """
        self.logger.info("Start recording one GitHub event.")
        status: Optional[RequestState] = None
        release: Optional[str] = None
        reason: Optional[str] = None
        match event.action:
            case GithubEventAction.OPENED:
                self.logger.info("Recording an opened event.")
                status = RequestState.RECEIVED
            case GithubEventAction.LABELED:
                self.logger.info("Recording a labeled event.")
                if event.label == self.config.studied_label:
                    status = RequestState.STUDIED
            case GithubEventAction.MILESTONED:
                self.logger.info("Recording a milestoned event.")
                release = self._release_of(event.milestone)
                if release is not None:
                    status = RequestState.PLANNED
            case GithubEventAction.CLOSED:
                self.logger.info("Recording a closed event.")
                if event.state_reason is GithubStateReason.NOT_PLANNED:
                    if event.reason is None:
                        self.logger.error("An issue was closed as not planned without a reason.")
                        raise SERequestStatusReasonMissingError(
                            "Invalid reason: None. "  # noqa: E501
                            "Must be given when an issue is closed as not planned."
                        )
                    status = RequestState.DECLINED
                    reason = event.reason
            case GithubEventAction.PUBLISHED:
                self.logger.info("Recording a published event.")
                return await self._ship(event)
        if status is None or event.request is None:
            self.logger.debug("The %s event gives no change.", event.action.value)
            return []
        change = RequestStatus(
            request=event.request,
            status=status,
            release=release,
            reason=reason,
            title=event.title,
            changed_at=event.occurred_at,
        )
        applied = await self._apply(event.request, change)
        return [applied] if applied is not None else []

    async def offer_factory(self, request: int) -> List[RequestNotice]:
        """Decline a need of one company and offer it the feature factory (BR-F25-10).

        Args:
            request (int): The request number.

        Returns:
            List[RequestNotice]: The offers written, one per reporter and channel.

        Raises:
            SERequestStatusUnknownRequestError: If no public reporter filed the request.
            SERequestStatusFactoryOfferRefusedError: If several companies report or vote for the request.

        Notes:
            - Offering the factory for a request that already is declined writes nothing and returns an empty list.
        """
        self.logger.info("Start offering the feature factory on request %d.", request)
        async with self.database.transaction():
            reporters = await self._reporters(request)
            if not reporters:
                self.logger.error("Request %d has no public reporter.", request)
                raise SERequestStatusUnknownRequestError(
                    f"Unknown request: {request!r}. "  # noqa: E501
                    "Must be a request that a public reporter filed."
                )
            last = await self.statuses.read(request, for_update=True)
            if last is not None and last.status is RequestState.DECLINED:
                self.logger.info("Request %d already is declined, so the factory is not offered again.", request)
                return []
            companies = {record.submission.request.company.value for record in reporters}
            companies.update(company.value for company in await self._voting_companies(request))
            if len(companies) > 1:
                self.logger.error("Request %d is needed by %d companies.", request, len(companies))
                raise SERequestStatusFactoryOfferRefusedError(
                    f"Invalid request: {request!r}. "  # noqa: E501
                    "Must be the need of one company only."
                )
            stored = await self.create(
                RequestStatus(
                    request=request,
                    status=RequestState.DECLINED,
                    reason=self.catalog.texts["factory-offer-reason"],
                    changed_at=self.clock.now(),
                )
            )
            text = self.catalog.text("factory-offer")
            offers = await self.statuses.create(
                self._reporter_notices(stored, reporters, NoticeKind.FACTORY_OFFER, text, keep_reason=False)
            )
        self.logger.info(
            "Offered the feature factory for request %d to %d reporters.", request, len(offers) // len(self.CHANNELS)
        )
        return offers

    async def study_again(self, request: int) -> RequestStatus:
        """Study a declined request again (BR-F25-17).

        Args:
            request (int): The request number.

        Returns:
            RequestStatus: The change stored.
        """
        self.logger.info("Start studying request %d again.", request)
        return await self.create(
            RequestStatus(request=request, status=RequestState.STUDIED, changed_at=self.clock.now())
        )

    async def get(self, key: int) -> Optional[RequestStatus]:
        """Give the last status change of a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestStatus]: The last change, or ``None`` when there is none.
        """
        self.logger.info("Start reading the last status of request %d.", key)
        return await self.statuses.read(key)

    async def get_own(self, company: CompanyId, request: int) -> RequestStatusItem:
        """Give the status of a request that a company reported.

        Args:
            company (CompanyId): The company that asks.
            request (int): The request number.

        Returns:
            RequestStatusItem: The reference, the kind and the last status of the request.

        Raises:
            SEReadNotFoundError: If the company reported no such request, which is also the answer for another
                company's request.
        """
        self.logger.info("Start reading the status of request %d of one company.", request)
        record = await self._owned(company, request)
        self.logger.info("Read the status of request %d.", request)
        return self._item(record, await self.statuses.read(request))

    async def list(self, query: RequestStatusQuery) -> ListPage:
        """List the requests of a company with their last status, filtered and in a saved view.

        Args:
            query (RequestStatusQuery): The company, the view, the filters, the cursor and the size of the page.

        Returns:
            ListPage: The rows, the cursor of the next page, the number of requests and the facets.

        Raises:
            SEReadInvalidCursorError: If the cursor is not one the service gave.
            SEReadInvalidViewError: If the view is not one the list names.

        Notes:
            - The default view keeps the most recently changed records first, and ``recently-changed`` sorts by
              the change of the status, newest first, the unchanged requests last.
            - Each row holds ``state``, equal to ``status``.
        """
        self.logger.info("Start listing the requests of one company.")
        offset = self._offset_of(query.cursor)
        view = self._view_of(query.view)
        listing = ListingQuery(
            view=view, company=query.company, filters=query.filters, offset=offset, limit=query.limit
        )
        items = await self.statuses.list(record=RequestStatusRecord.COMPANY_ITEM, listing=listing)
        counts = await self.statuses.read(record=RequestStatusRecord.COMPANY_COUNTS, listing=listing)
        rows = [self._row(item) for item in items]
        self.logger.info("Listed %d of %d requests in the %s view.", len(rows), counts.total, view.value)
        return self._page(rows, counts.total, offset, query.limit, counts.facets)

    async def list_notices(self, query: RequestStatusQuery) -> ListPage:
        """List the app notices of a company, newest first.

        Args:
            query (RequestStatusQuery): The company, the cursor and the size of the page.

        Returns:
            ListPage: The notices, the cursor of the next page and their number.

        Raises:
            SEReadInvalidCursorError: If the cursor is not one the service gave.
        """
        self.logger.info("Start listing the notices of one company.")
        offset = self._offset_of(query.cursor)
        notices = await self.statuses.list(
            record=RequestStatusRecord.NOTICE,
            company=query.company,
            channel=NoticeChannel.APP,
            offset=offset,
            limit=query.limit,
        )
        total = await self.statuses.read(
            record=RequestStatusRecord.NOTICE_COUNT, company=query.company, channel=NoticeChannel.APP
        )
        rows = [notice.model_dump(mode="json") for notice in notices]
        self.logger.info("Listed %d of %d notices.", len(rows), total)
        return self._page(rows, total, offset, query.limit)

    async def list_declined(self, offset: int, limit: int) -> List[RequestStatus]:
        """List the requests whose last change is a decline, the most recently changed first.

        Args:
            offset (int): How many requests to skip.
            limit (int): How many requests at most.

        Returns:
            List[RequestStatus]: The last changes that are declined, of one page.
        """
        self.logger.info("Start listing the declined requests from %d.", offset)
        declined = await self.statuses.list(record=RequestStatusRecord.DECLINED, offset=offset, limit=limit)
        self.logger.info("Found %d declined requests.", len(declined))
        return declined

    async def count_declined(self) -> int:
        """Count the requests whose last change is a decline.

        Returns:
            int: How many requests are declined.
        """
        self.logger.info("Start counting the declined requests.")
        return await self.statuses.read(record=RequestStatusRecord.DECLINED_COUNT)

    async def list_comments(self, company: CompanyId, request: int) -> List[RequestComment]:
        """List the comments of a company on a request it reported, oldest first.

        Args:
            company (CompanyId): The company that asks.
            request (int): The request number.

        Returns:
            List[RequestComment]: The comments, empty when there are none.

        Raises:
            SEReadNotFoundError: If the company did not report the request.
        """
        self.logger.info("Start listing the comments on request %d.", request)
        await self._owned(company, request)
        comments = await self.statuses.list(record=RequestStatusRecord.COMMENT, request=request, company=company)
        self.logger.info("Listed %d comments on request %d.", len(comments), request)
        return comments

    async def add_comment(self, company: CompanyId, request: int, posting: CommentPosting) -> RequestComment:
        """Keep a comment of a company on a request it reported.

        Args:
            company (CompanyId): The company that comments.
            request (int): The request number.
            posting (CommentPosting): The text of the comment.

        Returns:
            RequestComment: The comment kept, made now.

        Raises:
            SEReadNotFoundError: If the company did not report the request.
        """
        self.logger.info("Start adding a comment on request %d.", request)
        await self._owned(company, request)
        comment = await self.statuses.create(
            RequestComment(request=request, company=company, text=posting.text, created_at=self.clock.now())
        )
        self.logger.info("Kept a comment on request %d.", request)
        return comment

    async def rate(self, company: CompanyId, request: int, giving: RatingGiving) -> RequestRating:
        """Keep the rating of a company on a shipped request it reported, the last rating winning.

        Args:
            company (CompanyId): The company that rates.
            request (int): The request number.
            giving (RatingGiving): The rating.

        Returns:
            RequestRating: The rating kept, made now.

        Raises:
            SEReadNotFoundError: If the company did not report the request.
            SERequestStatusNotShippedError: If the last status of the request is not shipped.
        """
        self.logger.info("Start rating request %d.", request)
        await self._owned(company, request)
        last = await self.statuses.read(request)
        if last is None or last.status is not RequestState.SHIPPED:
            self.logger.error("Request %d is not shipped, so it cannot be rated.", request)
            raise SERequestStatusNotShippedError(
                f"Invalid request: {request!r}. "  # noqa: E501
                "Must be a shipped request."
            )
        rating = await self.statuses.create(
            RequestRating(request=request, company=company, rating=giving.rating, rated_at=self.clock.now())
        )
        self.logger.info("Kept a rating on request %d.", request)
        return rating

    async def get_factory_offer(self, company: CompanyId, request: int) -> FactoryOffer:
        """Give the feature factory offer a company was told for a request, with its choice.

        Args:
            company (CompanyId): The company that asks.
            request (int): The request number.

        Returns:
            FactoryOffer: The offer of the newest app notice of that kind, with the choice when made.

        Raises:
            SEReadNotFoundError: If the company has no such offer, another company's included.
        """
        self.logger.info("Start reading the factory offer of request %d.", request)
        notice = await self._offer_notice(company, request)
        choice = await self.statuses.read(record=RequestStatusRecord.OFFER_CHOICE, request=request, company=company)
        self.logger.info("Read the factory offer of request %d.", request)
        return self._offer_of(notice, choice)

    async def choose_factory_offer(self, company: CompanyId, request: int, choosing: OfferChoosing) -> FactoryOffer:
        """Record the choice of a company on the feature factory offer, once.

        Args:
            company (CompanyId): The company that chooses.
            request (int): The request number.
            choosing (OfferChoosing): Whether the offer is accepted or declined.

        Returns:
            FactoryOffer: The offer, with the choice made now.

        Raises:
            SEReadNotFoundError: If the company has no such offer.
            SERequestStatusOfferChoiceMadeError: If the company already chose.

        Notes:
            - **The choice changes no status and writes no F19 link**: F19 is P11.
        """
        self.logger.info("Start choosing on the factory offer of request %d.", request)
        notice = await self._offer_notice(company, request)
        try:
            choice = await self.statuses.create(
                RequestOfferChoice(request=request, company=company, choice=choosing.choice, chosen_at=self.clock.now())
            )
        except SERequestOfferChoiceAlreadyStoredError as error:
            self.logger.error("The offer of request %d already has a choice.", request)
            raise SERequestStatusOfferChoiceMadeError(
                f"Invalid offer of request {request!r}. "  # noqa: E501
                "Must be one without a choice."
            ) from error
        self.logger.info("Recorded the choice on the offer of request %d.", request)
        return self._offer_of(notice, choice)

    async def update(self, key: int, change: NoPayload) -> RequestStatus:
        """Refuse the change of a status: a new change is recorded instead.

        Args:
            key (int): The request number.
            change (NoPayload): Nothing.

        Returns:
            RequestStatus: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the status of request %d.", key)
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse the deletion of a status: the changes stay for the audit.

        Args:
            key (int): The request number.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the status of request %d.", key)
        raise self._unsupported("delete")
