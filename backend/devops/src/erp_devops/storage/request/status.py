from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Literal, Optional, Tuple, Union, Unpack, overload, override

# Third-party imports
import sqlalchemy
from sqlalchemy import ColumnElement, func
from sqlalchemy.dialects.postgresql import insert as pg_insert

# First-party imports
from common_storage_lib.adapters.devops.request.feedback.comment import RequestCommentAdapter
from common_storage_lib.adapters.devops.request.feedback.offer_choice import RequestOfferChoiceAdapter
from common_storage_lib.adapters.devops.request.feedback.rating import RequestRatingAdapter
from common_storage_lib.adapters.devops.request.notice.notice import RequestNoticeAdapter
from common_storage_lib.adapters.devops.request.notice.webhook import RequestWebhookAdapter
from common_storage_lib.adapters.devops.request.ticket.history import UserTicketHistoryAdapter
from common_storage_lib.adapters.devops.request.ticket.ticket import UserTicketAdapter
from common_storage_lib.tables.devops.request.feedback.comment import RequestCommentTable
from common_storage_lib.tables.devops.request.feedback.offer_choice import RequestOfferChoiceTable
from common_storage_lib.tables.devops.request.feedback.rating import RequestRatingTable
from common_storage_lib.tables.devops.request.notice.notice import RequestNoticeTable
from common_storage_lib.tables.devops.request.notice.webhook import RequestWebhookTable
from common_storage_lib.tables.devops.request.submission.request import RequestTable
from common_storage_lib.tables.devops.request.ticket.history import UserTicketHistoryTable
from common_storage_lib.tables.devops.request.ticket.ticket import UserTicketTable
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.request.exceptions import (
    SERequestOfferChoiceAlreadyStoredError,
    SERequestStatusTicketMissingError,
)
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.internals.status.list import RequestStatusListOptions
from erp_devops.storage.request.internals.status.read import RequestStatusReadOptions
from erp_models.base.no_payload import NoPayload
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_counts import ListingCounts
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.comment import RequestComment
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.rating import RequestRating
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.webhook import RequestWebhook
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.responses.request.status.item import RequestStatusItem


class RequestStatusRepository(SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]):
    """Keep every status change of each request, with its notices, webhooks and customer records in PostgreSQL.

    Attributes:
        STATUS_FILTERS (Tuple[str, ...]): The filter keys, and the facets, that select the status of a request.
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the request status: its key is its request number, ``read`` gives the current status held by
          the ticket row and ``list`` every change of ``user_ticket_history``, so every change stays audited.
        - A status change writes the current status and its history row in one transaction, after it locked the
          ticket row, so two changes at once are both kept and the current one is the newest.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - A total and its facets are read by one statement, and a list of notices or webhooks is written by one.
        - A statement joins the open transaction of the task, or runs in one of its own.
        - **A company, a reporter, a reason or a text is never logged, only request numbers and counts.**
    """

    STATUS_FILTERS: ClassVar[Tuple[str, ...]] = ("state", "status")

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            database (Database): The open database the statements run on.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(database, logger)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _current(self) -> sqlalchemy.Select:
        """Build the statement that reads the tickets that have a current status.

        Returns:
            sqlalchemy.Select: The statement, of whole ticket rows.
        """
        return sqlalchemy.select(UserTicketTable).where(UserTicketTable.status_changed_at.is_not(None))

    def _history(self) -> sqlalchemy.Select:
        """Build the statement that reads the history rows.

        Returns:
            sqlalchemy.Select: The statement, of whole history rows.
        """
        return sqlalchemy.select(UserTicketHistoryTable)

    def _status_of(self, row: UserTicketTable) -> RequestStatus:
        """Read one ticket row as its current status.

        Args:
            row (UserTicketTable): The ticket row, which has a status.

        Returns:
            RequestStatus: The current status.
        """
        return UserTicketAdapter(github_id=row.github_id).to_model([row])

    def _status_expression(self) -> ColumnElement[str]:
        """Give the status of a submission, ``received`` while its ticket has no status.

        Returns:
            ColumnElement[str]: The expression.
        """
        return func.coalesce(UserTicketTable.status, RequestState.RECEIVED.value)

    def _listed_from(self) -> sqlalchemy.Join:
        """Join the submissions to their tickets.

        Returns:
            sqlalchemy.Join: The submissions, with their ticket when they have one.
        """
        return sqlalchemy.outerjoin(RequestTable, UserTicketTable, RequestTable.ticket_number == UserTicketTable.number)

    def _listed_conditions(self, query: ListingQuery) -> List[ColumnElement[bool]]:
        """Give the conditions of the public submissions of a company that match the filters.

        Args:
            query (ListingQuery): The company and the filters.

        Returns:
            List[ColumnElement[bool]]: The conditions, which keep no row when the query has no company.
        """
        if query.company is None:
            self.logger.debug("The listing has no company, so it keeps no row.")
            return [sqlalchemy.false()]
        conditions: List[ColumnElement[bool]] = [
            RequestTable.company_id == query.company.value,
            RequestTable.route == IntakeRoute.PUBLIC_ISSUE.value,
        ]
        for name in self.STATUS_FILTERS:
            if name in query.filters:
                conditions.append(self._status_expression() == query.filters[name])
        return conditions

    async def _create(self, payload: RequestStatus) -> RequestStatus:
        """Store one status change: the current status of the ticket and its history row.

        Args:
            payload (RequestStatus): The change to keep.

        Returns:
            RequestStatus: The change kept.

        Raises:
            SERequestStatusTicketMissingError: If the ticket has no row.
        """
        self.logger.debug("Start creating a status change for request %d.", payload.request)
        async with self.database.transaction():
            locked = await self._one(
                sqlalchemy.select(UserTicketTable.number)
                .where(UserTicketTable.number == payload.request)
                .with_for_update()
            )
            if locked is None:
                self.logger.error("Request %d has no ticket row.", payload.request)
                raise SERequestStatusTicketMissingError(f"Request {payload.request} has no ticket row.")
            entry = UserTicketHistoryAdapter().to_rows(payload)[0]
            statement = (
                sqlalchemy.update(UserTicketTable)
                .where(
                    UserTicketTable.number == payload.request,
                    sqlalchemy.or_(
                        UserTicketTable.status_changed_at.is_(None),
                        UserTicketTable.status_changed_at <= payload.changed_at,
                    ),
                )
                .values(
                    status=payload.status.value,
                    release=payload.release,
                    reason=payload.reason,
                    status_changed_at=payload.changed_at,
                )
            )
            if payload.title is not None:
                statement = statement.values(title=payload.title)
            await self._run(statement)
            await self._add([entry])
        self.logger.info("Created a status change for request %d.", payload.request)
        return payload

    async def _read(self, key: int) -> Optional[RequestStatus]:
        """Find the current status of a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestStatus]: The current status, or ``None`` until the first change.
        """
        self.logger.debug("Start reading the status of request %d.", key)
        rows = await self._records(UserTicketTable, self._current().where(UserTicketTable.number == key))
        return self._status_of(rows[0]) if rows else None

    async def _read_for_update(self, key: int) -> Optional[RequestStatus]:
        """Find the current status of a request and lock its row until the transaction ends.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestStatus]: The current status, or ``None`` until the first change.
        """
        self.logger.debug("Start reading the status of request %d for update.", key)
        rows = await self._records(
            UserTicketTable, self._current().where(UserTicketTable.number == key).with_for_update()
        )
        return self._status_of(rows[0]) if rows else None

    async def _list(self, query: int) -> List[RequestStatus]:
        """List the status changes of one request, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestStatus]: The changes, empty when there are none.

        Notes:
            - Rows of one parent: the changes of one request, which grow by one for each status it takes.
        """
        self.logger.debug("Start listing the status changes of request %d.", query)
        rows = await self._records(
            UserTicketHistoryTable,
            self._history()
            .where(UserTicketHistoryTable.ticket_number == query)
            .order_by(UserTicketHistoryTable.changed_at, UserTicketHistoryTable.id),
        )
        self.logger.debug("Found %d status changes for request %d.", len(rows), query)
        return [UserTicketHistoryAdapter().to_model([row]) for row in rows]

    async def _list_planned(self, release: str, after: int, limit: int) -> List[RequestStatus]:
        """List the requests planned for a release, by number.

        Args:
            release (str): The release.
            after (int): The number the requests listed are above.
            limit (int): How many requests at most.

        Returns:
            List[RequestStatus]: The current status of the requests, empty when there are none.
        """
        self.logger.debug("Start listing the requests planned for a release above request %d.", after)
        rows = await self._records(
            UserTicketTable,
            self._current()
            .where(
                UserTicketTable.status == RequestState.PLANNED.value,
                UserTicketTable.release == release,
                UserTicketTable.number > after,
            )
            .order_by(UserTicketTable.number)
            .limit(limit),
        )
        self.logger.debug("Found %d planned requests.", len(rows))
        return [self._status_of(row) for row in rows]

    async def _list_declined(self, offset: int, limit: int) -> List[RequestStatus]:
        """List the declined requests, the last declined first.

        Args:
            offset (int): How many requests to skip.
            limit (int): How many requests at most.

        Returns:
            List[RequestStatus]: The current status of the requests, empty when there are none.
        """
        self.logger.debug("Start listing the declined requests from %d.", offset)
        rows = await self._records(
            UserTicketTable,
            self._current()
            .where(UserTicketTable.status == RequestState.DECLINED.value)
            .order_by(UserTicketTable.status_changed_at.desc(), UserTicketTable.number)
            .offset(offset)
            .limit(limit),
        )
        self.logger.debug("Found %d declined requests.", len(rows))
        return [self._status_of(row) for row in rows]

    async def _read_declined_count(self) -> int:
        """Count the declined requests.

        Returns:
            int: How many requests are declined.
        """
        self.logger.debug("Start counting the declined requests.")
        row = await self._one(
            sqlalchemy.select(func.count().label("total")).where(UserTicketTable.status == RequestState.DECLINED.value)
        )
        return int(row["total"]) if row is not None else 0

    async def _list_company_items(self, query: ListingQuery) -> List[RequestStatusItem]:
        """List the public submissions of a company, last changed first.

        Args:
            query (ListingQuery): The company, the view, the filters and the page.

        Returns:
            List[RequestStatusItem]: The items of the page, empty when there are none.

        Notes:
            - The view ``RECENTLY_CHANGED`` sorts by the change of status, the newest first and the unchanged last.
            - Every other view sorts by the change of the submission.
            - A filter that is not ``state`` or ``status`` selects nothing and is left out.
        """
        self.logger.debug("Start listing the items of one company from %d.", query.offset)
        order: List[Union[ColumnElement[datetime], ColumnElement[Optional[datetime]], ColumnElement[str]]] = [
            RequestTable.changed_at.desc(),
            RequestTable.submission_id.desc(),
        ]
        if query.view is ReadView.RECENTLY_CHANGED:
            order.insert(0, UserTicketTable.status_changed_at.desc().nulls_last())
        rows = await self._all(
            sqlalchemy.select(
                RequestTable.submission_id,
                RequestTable.ticket_number,
                RequestTable.kind,
                self._status_expression().label("status"),
                UserTicketTable.release,
                UserTicketTable.reason,
                UserTicketTable.status_changed_at,
            )
            .select_from(self._listed_from())
            .where(*self._listed_conditions(query))
            .order_by(*order)
            .offset(query.offset)
            .limit(query.limit)
        )
        self.logger.debug("Found %d items.", len(rows))
        return [
            RequestStatusItem(
                reference=RecordId(value=row["submission_id"]),
                request=row["ticket_number"],
                kind=RequestKind(row["kind"]),
                status=RequestState(row["status"]),
                release=row["release"],
                reason=row["reason"],
                changed_at=row["status_changed_at"],
            )
            for row in rows
        ]

    async def _read_company_counts(self, query: ListingQuery) -> ListingCounts:
        """Count the public submissions of a company that match the filters, with the facets, in one statement.

        Args:
            query (ListingQuery): The company and the filters, whose page is left out.

        Returns:
            ListingCounts: The total and, for ``state`` and ``status``, the count of each status.
        """
        self.logger.debug("Start counting the items of one company.")
        status = self._status_expression()
        rows = await self._all(
            sqlalchemy.select(status.label("status"), func.count().label("total"))
            .select_from(self._listed_from())
            .where(*self._listed_conditions(query))
            .group_by(status)
        )
        by_status: Dict[str, int] = {str(row["status"]): int(row["total"]) for row in rows}
        self.logger.debug("Counted the items of %d statuses.", len(by_status))
        return ListingCounts(
            total=sum(by_status.values()), facets={name: dict(by_status) for name in self.STATUS_FILTERS}
        )

    async def _create_notice(self, payload: RequestNotice) -> RequestNotice:
        """Store one notice.

        Args:
            payload (RequestNotice): The notice to keep.

        Returns:
            RequestNotice: The notice kept.
        """
        self.logger.debug("Start creating a notice for request %d.", payload.request)
        await self._add(RequestNoticeAdapter().to_rows(payload))
        self.logger.info("Created a %s notice for request %d.", payload.kind.value, payload.request)
        return payload

    async def _create_notices(self, notices: List[RequestNotice]) -> List[RequestNotice]:
        """Store several notices in one statement.

        Args:
            notices (List[RequestNotice]): The notices to keep.

        Returns:
            List[RequestNotice]: The notices kept.
        """
        self.logger.debug("Start creating %d notices.", len(notices))
        if notices:
            adapter = RequestNoticeAdapter()
            await self._add([row for notice in notices for row in adapter.to_rows(notice)])
        self.logger.info("Created %d notices.", len(notices))
        return notices

    async def _list_notices(
        self, company: CompanyId, channel: NoticeChannel, offset: int, limit: int
    ) -> List[RequestNotice]:
        """List the notices of one company on one channel, newest first.

        Args:
            company (CompanyId): The company.
            channel (NoticeChannel): The channel.
            offset (int): How many notices to skip.
            limit (int): How many notices at most.

        Returns:
            List[RequestNotice]: The notices of the page, empty when there are none.
        """
        self.logger.debug("Start listing the notices of one company on the %s channel from %d.", channel.value, offset)
        rows = await self._records(
            RequestNoticeTable,
            sqlalchemy.select(RequestNoticeTable)
            .where(RequestNoticeTable.company_id == company.value, RequestNoticeTable.channel == channel.value)
            .order_by(RequestNoticeTable.created_at.desc(), RequestNoticeTable.id.desc())
            .offset(offset)
            .limit(limit),
        )
        self.logger.debug("Found %d notices on the %s channel.", len(rows), channel.value)
        return [RequestNoticeAdapter().to_model([row]) for row in rows]

    async def _read_notice_count(self, company: CompanyId, channel: NoticeChannel) -> int:
        """Count the notices of one company on one channel.

        Args:
            company (CompanyId): The company.
            channel (NoticeChannel): The channel.

        Returns:
            int: How many notices there are.
        """
        self.logger.debug("Start counting the notices of one company on the %s channel.", channel.value)
        row = await self._one(
            sqlalchemy.select(func.count().label("total")).where(
                RequestNoticeTable.company_id == company.value, RequestNoticeTable.channel == channel.value
            )
        )
        return int(row["total"]) if row is not None else 0

    async def _read_offer_notice(self, request: int, company: CompanyId) -> Optional[RequestNotice]:
        """Find the newest offer that the app told one company about one request.

        Args:
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestNotice]: The newest app notice of the offer kind, or ``None`` when there is none.
        """
        self.logger.debug("Start reading the offer notice of request %d.", request)
        rows = await self._records(
            RequestNoticeTable,
            sqlalchemy.select(RequestNoticeTable)
            .where(
                RequestNoticeTable.ticket_number == request,
                RequestNoticeTable.company_id == company.value,
                RequestNoticeTable.channel == NoticeChannel.APP.value,
                RequestNoticeTable.kind == NoticeKind.FACTORY_OFFER.value,
            )
            .order_by(RequestNoticeTable.created_at.desc(), RequestNoticeTable.id.desc())
            .limit(1),
        )
        return RequestNoticeAdapter().to_model([rows[0]]) if rows else None

    async def _create_webhook(self, payload: RequestWebhook) -> RequestWebhook:
        """Store one webhook.

        Args:
            payload (RequestWebhook): The webhook to keep.

        Returns:
            RequestWebhook: The webhook kept.
        """
        self.logger.debug("Start creating a webhook for request %d.", payload.request)
        await self._add(RequestWebhookAdapter().to_rows(payload))
        self.logger.info("Created a webhook for request %d.", payload.request)
        return payload

    async def _create_webhooks(self, webhooks: List[RequestWebhook]) -> List[RequestWebhook]:
        """Store several webhooks in one statement.

        Args:
            webhooks (List[RequestWebhook]): The webhooks to keep.

        Returns:
            List[RequestWebhook]: The webhooks kept.
        """
        self.logger.debug("Start creating %d webhooks.", len(webhooks))
        if webhooks:
            adapter = RequestWebhookAdapter()
            await self._add([row for webhook in webhooks for row in adapter.to_rows(webhook)])
        self.logger.info("Created %d webhooks.", len(webhooks))
        return webhooks

    async def _list_webhooks(self, request: int) -> List[RequestWebhook]:
        """List the webhooks of one request, oldest first.

        Args:
            request (int): The request number.

        Returns:
            List[RequestWebhook]: The webhooks, empty when there are none.

        Notes:
            - Rows of one parent: the webhooks of one request, which grow by one for each status it takes.
        """
        self.logger.debug("Start listing the webhooks of request %d.", request)
        rows = await self._records(
            RequestWebhookTable,
            sqlalchemy.select(RequestWebhookTable)
            .where(RequestWebhookTable.ticket_number == request)
            .order_by(RequestWebhookTable.occurred_at, RequestWebhookTable.id),
        )
        self.logger.debug("Found %d webhooks for request %d.", len(rows), request)
        return [RequestWebhookAdapter().to_model([row]) for row in rows]

    async def _create_comment(self, payload: RequestComment) -> RequestComment:
        """Store one comment.

        Args:
            payload (RequestComment): The record to keep.

        Returns:
            RequestComment: The record kept.
        """
        self.logger.debug("Start creating a comment for request %d.", payload.request)
        await self._add(RequestCommentAdapter().to_rows(payload))
        self.logger.info("Created a comment for request %d.", payload.request)
        return payload

    async def _list_comments(self, request: int, company: CompanyId) -> List[RequestComment]:
        """List the comments of one company on one request, oldest first.

        Args:
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            List[RequestComment]: The comments, empty when there are none.

        Notes:
            - Rows of one parent: the comments of one company on one request, which only people write.
        """
        self.logger.debug("Start listing the comments of request %d.", request)
        rows = await self._records(
            RequestCommentTable,
            sqlalchemy.select(RequestCommentTable)
            .where(RequestCommentTable.ticket_number == request, RequestCommentTable.company_id == company.value)
            .order_by(RequestCommentTable.created_at, RequestCommentTable.id),
        )
        self.logger.debug("Found %d comments for request %d.", len(rows), request)
        return [RequestCommentAdapter().to_model([row]) for row in rows]

    async def _create_rating(self, payload: RequestRating) -> RequestRating:
        """Store one rating, which replaces the one the company gave before.

        Args:
            payload (RequestRating): The record to keep.

        Returns:
            RequestRating: The record kept.
        """
        self.logger.debug("Start creating a rating for request %d.", payload.request)
        statement = pg_insert(RequestRatingTable).values(self._values_of(RequestRatingAdapter().to_rows(payload)[0]))
        await self._run(
            statement.on_conflict_do_update(
                index_elements=[RequestRatingTable.ticket_number, RequestRatingTable.company_id],
                set_={"rating": statement.excluded.rating, "rated_at": statement.excluded.rated_at},
            )
        )
        self.logger.info("Created a rating for request %d.", payload.request)
        return payload

    async def _read_rating(self, request: int, company: CompanyId) -> Optional[RequestRating]:
        """Find the rating of one company on one request.

        Args:
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestRating]: The rating, or ``None`` when there is none.
        """
        self.logger.debug("Start reading the rating of request %d.", request)
        rows = await self._records(
            RequestRatingTable,
            sqlalchemy.select(RequestRatingTable).where(
                RequestRatingTable.ticket_number == request, RequestRatingTable.company_id == company.value
            ),
        )
        return RequestRatingAdapter().to_model([rows[0]]) if rows else None

    async def _create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice:
        """Store the offer choice of a company, once.

        Args:
            payload (RequestOfferChoice): The record to keep.

        Returns:
            RequestOfferChoice: The record kept.

        Raises:
            SERequestOfferChoiceAlreadyStoredError: If the company already chose on that request.
        """
        self.logger.debug("Start creating an offer choice for request %d.", payload.request)
        stored = await self._one(
            pg_insert(RequestOfferChoiceTable)
            .values(self._values_of(RequestOfferChoiceAdapter().to_rows(payload)[0]))
            .on_conflict_do_nothing()
            .returning(RequestOfferChoiceTable.ticket_number)
        )
        if stored is None:
            self.logger.error("Request %d has an offer choice already.", payload.request)
            raise SERequestOfferChoiceAlreadyStoredError(f"Request {payload.request} has an offer choice already.")
        self.logger.info("Created an offer choice for request %d.", payload.request)
        return payload

    async def _read_offer_choice(self, request: int, company: CompanyId) -> Optional[RequestOfferChoice]:
        """Find the offer choice of one company on one request.

        Args:
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestOfferChoice]: The choice, or ``None`` when there is none.
        """
        self.logger.debug("Start reading the offer choice of request %d.", request)
        rows = await self._records(
            RequestOfferChoiceTable,
            sqlalchemy.select(RequestOfferChoiceTable).where(
                RequestOfferChoiceTable.ticket_number == request, RequestOfferChoiceTable.company_id == company.value
            ),
        )
        return RequestOfferChoiceAdapter().to_model([rows[0]]) if rows else None

    ############################
    # Publicly Exposed Methods #
    ############################

    @overload
    async def create(self, payload: RequestStatus) -> RequestStatus:
        """Store one status of a request.

        Args:
            payload (RequestStatus): The status to keep.

        Returns:
            RequestStatus: The status kept.
        """

    @overload
    async def create(self, payload: RequestNotice) -> RequestNotice:
        """Store one notice.

        Args:
            payload (RequestNotice): The notice to keep.

        Returns:
            RequestNotice: The notice kept.
        """

    @overload
    async def create(self, payload: List[RequestNotice]) -> List[RequestNotice]:
        """Store several notices in one statement.

        Args:
            payload (List[RequestNotice]): The notices to keep.

        Returns:
            List[RequestNotice]: The notices kept.
        """

    @overload
    async def create(self, payload: RequestWebhook) -> RequestWebhook:
        """Store one webhook.

        Args:
            payload (RequestWebhook): The webhook to keep.

        Returns:
            RequestWebhook: The webhook kept.
        """

    @overload
    async def create(self, payload: List[RequestWebhook]) -> List[RequestWebhook]:
        """Store several webhooks in one statement.

        Args:
            payload (List[RequestWebhook]): The webhooks to keep.

        Returns:
            List[RequestWebhook]: The webhooks kept.
        """

    @overload
    async def create(self, payload: RequestComment) -> RequestComment:
        """Store one comment.

        Args:
            payload (RequestComment): The comment to keep.

        Returns:
            RequestComment: The comment kept.
        """

    @overload
    async def create(self, payload: RequestRating) -> RequestRating:
        """Store one rating.

        Args:
            payload (RequestRating): The rating to keep.

        Returns:
            RequestRating: The rating kept.
        """

    @overload
    async def create(self, payload: RequestOfferChoice) -> RequestOfferChoice:
        """Store the offer choice of a company on a request.

        Args:
            payload (RequestOfferChoice): The offer choice to keep.

        Returns:
            RequestOfferChoice: The offer choice kept.
        """

    @override
    async def create(
        self,
        payload: Union[
            RequestStatus,
            RequestNotice,
            List[RequestNotice],
            RequestWebhook,
            List[RequestWebhook],
            RequestComment,
            RequestRating,
            RequestOfferChoice,
        ],
    ) -> Union[
        RequestStatus,
        RequestNotice,
        List[RequestNotice],
        RequestWebhook,
        List[RequestWebhook],
        RequestComment,
        RequestRating,
        RequestOfferChoice,
    ]:
        """Store one record, or several notices or webhooks, whichever the payload is.

        Args:
            payload (Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]): The record to keep.

        Returns:
            Union[RequestStatus, RequestNotice, List[RequestNotice], RequestWebhook, List[RequestWebhook], RequestComment, RequestRating, RequestOfferChoice]: The record kept.

        Raises:
            SERequestOfferChoiceAlreadyStoredError: If the company already chose on that request.
            SERequestStatusTicketMissingError: If the ticket of a status change has no row.

        Notes:
            - The type of the payload says what to create, and a list creates several notices or webhooks in one
              statement.
            - An empty list returns an empty list and runs no statement.
        """  # noqa: E501
        self.logger.info("Start creating a %s.", type(payload).__name__)
        match payload:
            case RequestStatus():
                self.logger.info("Creating a status change.")
                return await self._create(payload)
            case RequestNotice():
                self.logger.info("Creating a notice.")
                return await self._create_notice(payload)
            case RequestWebhook():
                self.logger.info("Creating a webhook.")
                return await self._create_webhook(payload)
            case RequestComment():
                self.logger.info("Creating a comment.")
                return await self._create_comment(payload)
            case RequestRating():
                self.logger.info("Creating a rating.")
                return await self._create_rating(payload)
            case RequestOfferChoice():
                self.logger.info("Creating an offer choice.")
                return await self._create_offer_choice(payload)
            case [RequestNotice(), *_]:
                self.logger.info("Creating several notices.")
                return await self._create_notices([item for item in payload if isinstance(item, RequestNotice)])
            case [RequestWebhook(), *_]:
                self.logger.info("Creating several webhooks.")
                return await self._create_webhooks([item for item in payload if isinstance(item, RequestWebhook)])
            case _:
                self.logger.info("Creating nothing, the list is empty.")
                return []

    @overload
    async def read(self, key: Optional[int] = None, *, for_update: bool = False) -> Optional[RequestStatus]:
        """Find the current status of a request.

        Args:
            key (Optional[int]): The request number of the current status, where ``None`` reads nothing.
            for_update (bool): Whether to lock the row until the transaction ends.

        Returns:
            Optional[RequestStatus]: The current status, or ``None`` when there is none.
        """

    @overload
    async def read(self, key: None = None, *, record: Literal[RequestStatusRecord.DECLINED_COUNT]) -> int:
        """Count the declined requests.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.DECLINED_COUNT]): The kind of record, here
                ``RequestStatusRecord.DECLINED_COUNT``.

        Returns:
            int: How many requests are declined.
        """

    @overload
    async def read(
        self, key: None = None, *, record: Literal[RequestStatusRecord.COMPANY_COUNTS], listing: ListingQuery
    ) -> ListingCounts:
        """Count the public submissions of a company that match the filters, with the facets.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.COMPANY_COUNTS]): The kind of record, here
                ``RequestStatusRecord.COMPANY_COUNTS``.
            listing (ListingQuery): The company and the filters, whose page is left out.

        Returns:
            ListingCounts: The total and the facets.
        """

    @overload
    async def read(
        self,
        key: None = None,
        *,
        record: Literal[RequestStatusRecord.NOTICE_COUNT],
        company: CompanyId,
        channel: NoticeChannel,
    ) -> int:
        """Count the notices of one company on one channel.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.NOTICE_COUNT]): The kind of record, here
                ``RequestStatusRecord.NOTICE_COUNT``.
            company (CompanyId): The company.
            channel (NoticeChannel): The channel.

        Returns:
            int: How many notices there are.
        """

    @overload
    async def read(
        self,
        key: None = None,
        *,
        record: Literal[RequestStatusRecord.OFFER_NOTICE],
        request: int,
        company: CompanyId,
    ) -> Optional[RequestNotice]:
        """Find the newest offer that the app told one company about one request.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.OFFER_NOTICE]): The kind of record, here
                ``RequestStatusRecord.OFFER_NOTICE``.
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestNotice]: The notice, or ``None`` when there is none.
        """

    @overload
    async def read(
        self, key: None = None, *, record: Literal[RequestStatusRecord.RATING], request: int, company: CompanyId
    ) -> Optional[RequestRating]:
        """Find the rating of one company on one request.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.RATING]): The kind of record, here ``RequestStatusRecord.RATING``.
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestRating]: The rating, or ``None`` when there is none.
        """

    @overload
    async def read(
        self,
        key: None = None,
        *,
        record: Literal[RequestStatusRecord.OFFER_CHOICE],
        request: int,
        company: CompanyId,
    ) -> Optional[RequestOfferChoice]:
        """Find the offer choice of one company on one request.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.OFFER_CHOICE]): The kind of record, here
                ``RequestStatusRecord.OFFER_CHOICE``.
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            Optional[RequestOfferChoice]: The choice, or ``None`` when there is none.
        """

    @override
    async def read(
        self, key: Optional[int] = None, **kwargs: Unpack[RequestStatusReadOptions]
    ) -> Union[
        Optional[RequestStatus],
        int,
        ListingCounts,
        Optional[RequestNotice],
        Optional[RequestRating],
        Optional[RequestOfferChoice],
    ]:
        """Find the current status of a request, or the record that the ``record`` option names.

        Args:
            key (Optional[int]): The request number of the current status.
            **kwargs (Unpack[RequestStatusReadOptions]): The options of the read.

        Returns:
            Union[Optional[RequestStatus], int, ListingCounts, Optional[RequestNotice], Optional[RequestRating], Optional[RequestOfferChoice]]: The status, count or record found, ``None`` when there is none.

        Notes:
            - Without ``record``, ``for_update`` locks the row until the transaction ends.
            - Without a key and without ``record``, nothing is read and the result is ``None``.
        """  # noqa: E501
        self.logger.info("Start reading a %s.", kwargs.get("record", "status"))
        match kwargs.get("record"):
            case None:
                if key is None:
                    self.logger.info("Reading nothing, no key and no record.")
                    return None
                if kwargs.get("for_update", False):
                    self.logger.info("Reading the status of a request for update.")
                    return await self._read_for_update(key)
                self.logger.info("Reading the status of a request.")
                return await self._read(key)
            case RequestStatusRecord.DECLINED_COUNT:
                self.logger.info("Reading the count of declined requests.")
                return await self._read_declined_count()
            case RequestStatusRecord.COMPANY_COUNTS:
                self.logger.info("Reading the counts of a company.")
                return await self._read_company_counts(kwargs["listing"])
            case RequestStatusRecord.NOTICE_COUNT:
                self.logger.info("Reading the count of notices.")
                return await self._read_notice_count(kwargs["company"], kwargs["channel"])
            case RequestStatusRecord.OFFER_NOTICE:
                self.logger.info("Reading the offer notice of a request.")
                return await self._read_offer_notice(kwargs["request"], kwargs["company"])
            case RequestStatusRecord.RATING:
                self.logger.info("Reading the rating of a request.")
                return await self._read_rating(kwargs["request"], kwargs["company"])
            case RequestStatusRecord.OFFER_CHOICE:
                self.logger.info("Reading the offer choice of a request.")
                return await self._read_offer_choice(kwargs["request"], kwargs["company"])
            case _:
                self.logger.info("Reading nothing, the record is not readable.")
                return None

    async def update(self, key: int, change: NoPayload) -> RequestStatus:
        """Refuse the change of a status: a new change is created instead.

        Args:
            key (int): The request number.
            change (NoPayload): Nothing.

        Returns:
            RequestStatus: Never returned, the call always raises.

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

    @overload
    async def list(self, query: Optional[int] = None) -> List[RequestStatus]:
        """List the status changes of one request, oldest first.

        Args:
            query (Optional[int]): The request number, where ``None`` lists nothing.

        Returns:
            List[RequestStatus]: The status changes, empty when there are none.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestStatusRecord.PLANNED], release: str, after: int, limit: int
    ) -> List[RequestStatus]:
        """List the requests planned for a release, by number.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.PLANNED]): The kind of record, here ``RequestStatusRecord.PLANNED``.
            release (str): The release.
            after (int): The number the requests listed are above.
            limit (int): How many requests at most.

        Returns:
            List[RequestStatus]: The current status of the requests, empty when there are none.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestStatusRecord.DECLINED], offset: int, limit: int
    ) -> List[RequestStatus]:
        """List the declined requests, the last declined first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.DECLINED]): The kind of record, here ``RequestStatusRecord.DECLINED``.
            offset (int): How many requests to skip.
            limit (int): How many requests at most.

        Returns:
            List[RequestStatus]: The current status of the requests, empty when there are none.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestStatusRecord.COMPANY_ITEM], listing: ListingQuery
    ) -> List[RequestStatusItem]:
        """List the public submissions of a company, last changed first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.COMPANY_ITEM]): The kind of record, here
                ``RequestStatusRecord.COMPANY_ITEM``.
            listing (ListingQuery): The company, the view, the filters and the page.

        Returns:
            List[RequestStatusItem]: The items of the page, empty when there are none.
        """

    @overload
    async def list(
        self,
        query: None = None,
        *,
        record: Literal[RequestStatusRecord.NOTICE],
        company: CompanyId,
        channel: NoticeChannel,
        offset: int,
        limit: int,
    ) -> List[RequestNotice]:
        """List the notices of one company on one channel, newest first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.NOTICE]): The kind of record, here ``RequestStatusRecord.NOTICE``.
            company (CompanyId): The company.
            channel (NoticeChannel): The channel.
            offset (int): How many notices to skip.
            limit (int): How many notices at most.

        Returns:
            List[RequestNotice]: The notices of the page, empty when there are none.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestStatusRecord.WEBHOOK], request: int
    ) -> List[RequestWebhook]:
        """List the webhooks of one request, oldest first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.WEBHOOK]): The kind of record, here ``RequestStatusRecord.WEBHOOK``.
            request (int): The request number.

        Returns:
            List[RequestWebhook]: The webhooks, empty when there are none.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestStatusRecord.COMMENT], request: int, company: CompanyId
    ) -> List[RequestComment]:
        """List the comments of one company on one request, oldest first.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestStatusRecord.COMMENT]): The kind of record, here ``RequestStatusRecord.COMMENT``.
            request (int): The request number.
            company (CompanyId): The company.

        Returns:
            List[RequestComment]: The comments, empty when there are none.
        """

    @override
    async def list(
        self, query: Optional[int] = None, **kwargs: Unpack[RequestStatusListOptions]
    ) -> Union[
        List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]
    ]:
        """List the status changes of one request, oldest first, or the records that the ``record`` option names.

        Args:
            query (Optional[int]): The request number of the status changes.
            **kwargs (Unpack[RequestStatusListOptions]): The options of the list.

        Returns:
            Union[List[RequestStatus], List[RequestStatusItem], List[RequestNotice], List[RequestWebhook], List[RequestComment]]: The rows found, empty when there are none.

        Notes:
            - Rows of one parent: the changes of one request, which grow by one for each status it takes.
            - Without a query and without ``record``, nothing is listed and the result is empty.
        """  # noqa: E501
        self.logger.info("Start listing the %s.", kwargs.get("record", "status changes"))
        match kwargs.get("record"):
            case None:
                if query is None:
                    self.logger.info("Listing nothing, no query and no record.")
                    return []
                self.logger.info("Listing the status changes of a request.")
                return await self._list(query)
            case RequestStatusRecord.PLANNED:
                self.logger.info("Listing the planned requests.")
                return await self._list_planned(kwargs["release"], kwargs["after"], kwargs["limit"])
            case RequestStatusRecord.DECLINED:
                self.logger.info("Listing the declined requests.")
                return await self._list_declined(kwargs["offset"], kwargs["limit"])
            case RequestStatusRecord.COMPANY_ITEM:
                self.logger.info("Listing the items of a company.")
                return await self._list_company_items(kwargs["listing"])
            case RequestStatusRecord.NOTICE:
                self.logger.info("Listing the notices of a company.")
                return await self._list_notices(kwargs["company"], kwargs["channel"], kwargs["offset"], kwargs["limit"])
            case RequestStatusRecord.WEBHOOK:
                self.logger.info("Listing the webhooks of a request.")
                return await self._list_webhooks(kwargs["request"])
            case RequestStatusRecord.COMMENT:
                self.logger.info("Listing the comments of a request.")
                return await self._list_comments(kwargs["request"], kwargs["company"])
            case _:
                self.logger.info("Listing nothing, the record is not listable.")
                return []
