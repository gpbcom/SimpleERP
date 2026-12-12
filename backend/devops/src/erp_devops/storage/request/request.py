from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Literal, Optional, Tuple, Union, Unpack, overload, override

# Third-party imports
import sqlalchemy
from pydantic import JsonValue
from sqlalchemy.dialects.postgresql import aggregate_order_by, insert

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.request.submission.request import RequestAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.request.submission.request import RequestTable
from common_storage_lib.tables.devops.request.submission.screenshot.region import RequestScreenshotRegionTable
from common_storage_lib.tables.devops.request.submission.screenshot.screenshot import RequestScreenshotTable
from common_storage_lib.tables.devops.request.ticket.ticket import UserTicketTable
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.request.exceptions import (
    SERequestIntakeRecordUnreadableError,
    SERequestIntakeRecordUnwritableError,
)
from erp_devops.storage.request.internals.enums import RequestRecord
from erp_devops.storage.request.internals.request.list import RequestListOptions
from erp_devops.storage.request.internals.request.read import RequestReadOptions
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_counts import ListingCounts
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.intake.filing import IntakeFiling
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.schema.requests.github.read.enums import ReadView


class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]):
    """Keep the intake submissions in the tables of the request (UC-F25-01, UC-F25-02, BR-F25-02).

    Attributes:
        ACTIVE (ClassVar[str]): The only state a stored submission has.
        STATE (ClassVar[str]): The name of the state filter and facet.
        COMPANY (ClassVar[str]): The name of the company filter and facet.
        KIND (ClassVar[str]): The name of the kind filter and facet.
        PROGRESS (ClassVar[Tuple[str, ...]]): The columns of the progress, which only ``update`` writes.
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - A submission, its image and its regions are written in one transaction.
        - An update changes only the progress and ``changed_at``, in one statement, so two updates made at once lose
          no step.
        - A record is never removed: ``delete`` raises ``SEOperationNotSupportedError``.
        - **The record holds personal data: its text, company, reporter and submission are never logged.**
    """

    ACTIVE: ClassVar[str] = "Active"
    STATE: ClassVar[str] = "state"
    COMPANY: ClassVar[str] = "company"
    KIND: ClassVar[str] = "kind"
    PROGRESS: ClassVar[Tuple[str, ...]] = (
        "feature_number",
        "ticket_number",
        "advisory_id",
        "filed",
        "linked_to_feature",
    )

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

    def _select_records(self) -> sqlalchemy.Select:
        """Build the selection of the whole request rows.

        Returns:
            sqlalchemy.Select: The selection, to which conditions, an order and a page are added.
        """
        self.logger.debug("Select the requests.")
        return sqlalchemy.select(RequestTable)

    def _conditions(self, query: ListingQuery) -> List[sqlalchemy.ColumnElement[bool]]:
        """Turn the filters of a query into conditions.

        Args:
            query (ListingQuery): The query.

        Returns:
            List[sqlalchemy.ColumnElement[bool]]: The conditions, all of which a row must meet.
        """
        conditions: List[sqlalchemy.ColumnElement[bool]] = []
        if query.company is not None:
            conditions.append(RequestTable.company_id == query.company.value)
        if self.COMPANY in query.filters:
            conditions.append(RequestTable.company_id == query.filters[self.COMPANY])
        if self.KIND in query.filters:
            conditions.append(RequestTable.kind == query.filters[self.KIND])
        if query.filters.get(self.STATE, self.ACTIVE) != self.ACTIVE:
            self.logger.debug("A state that is not active matches no row.")
            conditions.append(sqlalchemy.false())
        return conditions

    def _record(self, row: RequestTable, ticket_ids: Dict[int, int], image: Optional[List[TableBase]]) -> IntakeRecord:
        """Build a record from a request row, its ticket identifier and its screenshot rows.

        Args:
            row (RequestTable): The row of the request.
            ticket_ids (Dict[int, int]): The GitHub identifier of each ticket number read.
            image (Optional[List[TableBase]]): The screenshot rows, or ``None`` when it was not read or there is none.

        Returns:
            IntakeRecord: The record.

        Raises:
            SERequestIntakeRecordUnreadableError: If the rows are not a valid record.
        """
        ticket_id = None if row.ticket_number is None else ticket_ids.get(row.ticket_number)
        try:
            return RequestAdapter(ticket_id=ticket_id).to_model([row, *(image or [])])
        except SEAdapterRowsError as error:
            self.logger.error("Cannot read one intake record: %s.", type(error).__name__)
            raise SERequestIntakeRecordUnreadableError("Cannot read one intake record.") from error

    def _create_values(self, row: TableBase) -> Dict[str, JsonValue]:
        """Give the columns a new submission writes, without the progress columns.

        Args:
            row (TableBase): The request row, from the adapter.

        Returns:
            Dict[str, JsonValue]: The column values, leaving out ``PROGRESS``, which only ``update`` writes.
        """
        self.logger.debug("Leave out the progress columns of a new request.")
        return {name: value for name, value in self._values_of(row).items() if name not in self.PROGRESS}

    def _page(self, query: ListingQuery, statement: sqlalchemy.Select) -> sqlalchemy.Select:
        """Add the filters, the order and the page of a query to a selection.

        Args:
            query (ListingQuery): The query.
            statement (sqlalchemy.Select): The selection of the requests.

        Returns:
            sqlalchemy.Select: The selection, filtered, ordered and paged.
        """
        if query.view == ReadView.RECENTLY_CHANGED:
            order = [RequestTable.changed_at.desc(), RequestTable.submission_id]
        else:
            order = [RequestTable.submission_id]
        self.logger.debug("Read the page of %d requests from %d.", query.limit, query.offset)
        return statement.where(*self._conditions(query)).order_by(*order).offset(query.offset).limit(query.limit)

    async def _ticket_ids(self, rows: List[RequestTable]) -> Dict[int, int]:
        """Read the GitHub identifiers of the tickets the requests refer to, in one statement.

        Args:
            rows (List[RequestTable]): The request rows.

        Returns:
            Dict[int, int]: The GitHub identifier of each ticket number, empty when no row has a ticket.

        Notes:
            - Rows of the keys given: one per ticket number of the rows.
        """
        numbers = sorted({row.ticket_number for row in rows if row.ticket_number is not None})
        if not numbers:
            self.logger.debug("No request has a ticket.")
            return {}
        found = await self._all(
            sqlalchemy.select(UserTicketTable.number, UserTicketTable.github_id).where(
                UserTicketTable.number.in_(numbers)
            )
        )
        return {found_row["number"]: found_row["github_id"] for found_row in found}

    async def _screenshot(self, submission_id: str) -> Optional[List[TableBase]]:
        """Read the screenshot rows of a submission.

        Args:
            submission_id (str): The submission identifier.

        Returns:
            Optional[List[TableBase]]: The image row then the region rows, or ``None`` when there is no screenshot.
        """
        images = await self._records(
            RequestScreenshotTable,
            sqlalchemy.select(RequestScreenshotTable).where(RequestScreenshotTable.submission_id == submission_id),
        )
        if not images:
            self.logger.debug("The submission has no screenshot.")
            return None
        regions = await self._records(
            RequestScreenshotRegionTable,
            sqlalchemy.select(RequestScreenshotRegionTable)
            .where(RequestScreenshotRegionTable.submission_id == submission_id)
            .order_by(RequestScreenshotRegionTable.position),
        )
        return [*images, *regions]

    async def _models(self, statement: sqlalchemy.Select, with_screenshot: bool) -> List[IntakeRecord]:
        """Read the requests a selection gives, as records.

        Args:
            statement (sqlalchemy.Select): The selection of the whole request rows.
            with_screenshot (bool): Whether to read the screenshot of each record.

        Returns:
            List[IntakeRecord]: The records, in the order of the rows.

        Raises:
            SERequestIntakeRecordUnreadableError: If a stored row is not a valid record.
        """
        self.logger.debug("Read the requests of a selection, with the screenshot: %s.", with_screenshot)
        rows = await self._records(RequestTable, statement)
        ticket_ids = await self._ticket_ids(rows)
        records: List[IntakeRecord] = []
        for row in rows:
            image = await self._screenshot(row.submission_id) if with_screenshot else None
            records.append(self._record(row, ticket_ids, image))
        return records

    async def _complete(self, statement: sqlalchemy.Select) -> Optional[IntakeRecord]:
        """Read the first request a selection gives, with its screenshot.

        Args:
            statement (sqlalchemy.Select): The selection of the whole request rows.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is no row.
        """
        records = await self._models(statement, True)
        if not records:
            self.logger.debug("No request matches.")
            return None
        return records[0]

    async def _find(self, key: RecordId) -> Optional[IntakeRecord]:
        """Read one record with its screenshot, without logging a start line.

        Args:
            key (RecordId): The submission identifier.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is none.
        """
        self.logger.debug("Read one submission with its screenshot.")
        return await self._complete(self._select_records().where(RequestTable.submission_id == key.value))

    async def _read_counts(self, query: ListingQuery) -> ListingCounts:
        """Count the filtered rows, whatever the page, with their facets.

        Args:
            query (ListingQuery): The filters wanted.

        Returns:
            ListingCounts: The total and the facets state, company and kind.

        Notes:
            - The total and the facets are one statement, with grouping sets.
        """
        self.logger.debug("Start counting the intake records.")
        company, kind = RequestTable.company_id, RequestTable.kind
        sets = sqlalchemy.func.grouping_sets(sqlalchemy.tuple_(), sqlalchemy.tuple_(company), sqlalchemy.tuple_(kind))
        rows = await self._all(
            sqlalchemy.select(
                sqlalchemy.func.count().label("amount"),
                company.label("company"),
                kind.label("kind"),
                sqlalchemy.func.grouping(company).label("no_company"),
                sqlalchemy.func.grouping(kind).label("no_kind"),
            )
            .where(*self._conditions(query))
            .group_by(sets)
        )
        total = 0
        companies: Dict[str, int] = {}
        kinds: Dict[str, int] = {}
        for row in rows:
            if not row["no_company"]:
                companies[row["company"]] = row["amount"]
            elif not row["no_kind"]:
                kinds[row["kind"]] = row["amount"]
            else:
                total = row["amount"]
        states = {self.ACTIVE: total} if total else {}
        self.logger.info("Counted %d intake records.", total)
        return ListingCounts(total=total, facets={self.STATE: states, self.COMPANY: companies, self.KIND: kinds})

    async def _read_reported(self, request: int, company: CompanyId) -> Optional[IntakeRecord]:
        """Read the first public submission of a company for a ticket.

        Args:
            request (int): The number of the ticket.
            company (CompanyId): The company.

        Returns:
            Optional[IntakeRecord]: The submission with its screenshot, or ``None`` when there is none.

        Raises:
            SERequestIntakeRecordUnreadableError: If the stored row is not a valid record.
        """
        self.logger.debug("Start reading the reported request of a ticket.")
        return await self._complete(
            self._select_records()
            .where(
                RequestTable.ticket_number == request,
                RequestTable.company_id == company.value,
                RequestTable.security.is_(False),
            )
            .order_by(RequestTable.submission_id)
            .limit(1)
        )

    async def _list_reporters(self, request: int) -> List[IntakeRecord]:
        """List the public submissions of a ticket, without their screenshots.

        Args:
            request (int): The number of the ticket.

        Returns:
            List[IntakeRecord]: The submissions by submission id.

        Raises:
            SERequestIntakeRecordUnreadableError: If a stored row is not a valid record.

        Notes:
            - Rows of one parent: the submissions of one ticket, which are few.
        """
        self.logger.debug("Start listing the reporters of a ticket.")
        return await self._models(
            self._select_records()
            .where(RequestTable.ticket_number == request, RequestTable.security.is_(False))
            .order_by(RequestTable.submission_id),
            False,
        )

    async def _read_waiting(self) -> Optional[IntakeRecord]:
        """Read the first submission that is neither filed nor a security report.

        Returns:
            Optional[IntakeRecord]: The submission with its screenshot, or ``None`` when none waits.

        Raises:
            SERequestIntakeRecordUnreadableError: If the stored row is not a valid record.
        """
        self.logger.debug("Start reading the waiting intake record.")
        return await self._complete(
            self._select_records()
            .where(RequestTable.filed.is_(False), RequestTable.security.is_(False))
            .order_by(RequestTable.submission_id)
            .limit(1)
        )

    async def _list_ticket_filings(self, tickets: List[int]) -> List[IntakeFiling]:
        """Give, per ticket, its reporters and its first feature.

        Args:
            tickets (List[int]): The numbers of the tickets.

        Returns:
            List[IntakeFiling]: One filing per ticket that has a submission that is no security report.

        Notes:
            - Rows of the keys given: one per ticket asked for.
        """
        self.logger.debug("Start listing the filings of %d tickets.", len(tickets))
        if not tickets:
            return []
        feature = RequestTable.feature_number
        first_feature = sqlalchemy.func.array_agg(aggregate_order_by(feature, RequestTable.submission_id)).filter(
            feature.is_not(None)
        )
        rows = await self._all(
            sqlalchemy.select(
                RequestTable.ticket_number.label("ticket"),
                first_feature.label("features"),
                sqlalchemy.func.count().label("reporters"),
            )
            .where(RequestTable.ticket_number.in_(tickets), RequestTable.security.is_(False))
            .group_by(RequestTable.ticket_number)
            .order_by(RequestTable.ticket_number)
        )
        return [
            IntakeFiling(
                ticket=row["ticket"],
                feature=row["features"][0] if row["features"] else None,
                reporters=row["reporters"],
            )
            for row in rows
        ]

    async def _list_feature_filings(self, features: List[int]) -> List[IntakeFiling]:
        """Give, per feature, its first ticket.

        Args:
            features (List[int]): The numbers of the features.

        Returns:
            List[IntakeFiling]: One filing per feature that has a ticket, from a submission that is no security report.

        Notes:
            - Rows of the keys given: one per feature asked for.
        """
        self.logger.debug("Start listing the filings of %d features.", len(features))
        if not features:
            return []
        ticket = RequestTable.ticket_number
        first_ticket = sqlalchemy.func.array_agg(aggregate_order_by(ticket, RequestTable.submission_id)).filter(
            ticket.is_not(None)
        )
        rows = await self._all(
            sqlalchemy.select(RequestTable.feature_number.label("feature"), first_ticket.label("tickets"))
            .where(RequestTable.feature_number.in_(features), RequestTable.security.is_(False))
            .group_by(RequestTable.feature_number)
            .having(sqlalchemy.func.count(ticket) > 0)
            .order_by(RequestTable.feature_number)
        )
        return [IntakeFiling(ticket=row["tickets"][0], feature=row["feature"]) for row in rows]

    async def _list(self, query: ListingQuery) -> List[IntakeRecord]:
        """List one page of records, without their screenshots.

        Args:
            query (ListingQuery): The view, the filters and the page wanted.

        Returns:
            List[IntakeRecord]: The page, by submission id or last changed first.

        Raises:
            SERequestIntakeRecordUnreadableError: If a stored row is not a valid record.

        Notes:
            - A state that is not ``Active`` gives nothing.
        """
        self.logger.debug("Start listing the intake records.")
        records = await self._models(self._page(query, self._select_records()), False)
        self.logger.info("Listed %d intake records.", len(records))
        return records

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: IntakeRecord) -> IntakeRecord:
        """Write the submission, its image and its regions in one transaction.

        Args:
            payload (IntakeRecord): The record to store.

        Returns:
            IntakeRecord: The record as stored, which is the first one when the submission was already stored.

        Raises:
            SERequestIntakeRecordUnwritableError: If the record cannot be read back.
        """
        self.logger.info("Start creating one intake record.")
        key = payload.submission.submission_id
        async with self.database.transaction():
            rows = RequestAdapter().to_rows(payload)
            inserted = await self._run(
                insert(RequestTable)
                .values(self._create_values(rows[0]))
                .on_conflict_do_nothing(index_elements=[RequestTable.submission_id])
            )
            if inserted and len(rows) > 1:
                await self._add(rows[1:])
            stored = await self._find(key)
        if stored is None:
            self.logger.error("A created intake record cannot be read back.")
            raise SERequestIntakeRecordUnwritableError("Cannot read back the intake record just created.")
        self.logger.info("Created one intake record, %d new.", inserted)
        return stored

    @overload
    async def read(self, key: Optional[RecordId] = None) -> Optional[IntakeRecord]:
        """Read the record of a submission with its screenshot.

        Args:
            key (Optional[RecordId]): The submission identifier, where ``None`` reads nothing.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is none.
        """

    @overload
    async def read(
        self, key: None = None, *, record: Literal[RequestRecord.COUNTS], listing: ListingQuery
    ) -> ListingCounts:
        """Count the filtered submissions, whatever the page, with their facets.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestRecord.COUNTS]): The kind of record, here ``RequestRecord.COUNTS``.
            listing (ListingQuery): The filters wanted.

        Returns:
            ListingCounts: The total and the facets.
        """

    @overload
    async def read(
        self, key: None = None, *, record: Literal[RequestRecord.REPORTED], request: int, company: CompanyId
    ) -> Optional[IntakeRecord]:
        """Read the first public submission of a company for a ticket.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestRecord.REPORTED]): The kind of record, here ``RequestRecord.REPORTED``.
            request (int): The number of the ticket.
            company (CompanyId): The company.

        Returns:
            Optional[IntakeRecord]: The submission with its screenshot, or ``None`` when there is none.
        """

    @overload
    async def read(self, key: None = None, *, record: Literal[RequestRecord.WAITING]) -> Optional[IntakeRecord]:
        """Read the first submission that is neither filed nor a security report.

        Args:
            key (None): Not used, left at ``None``.
            record (Literal[RequestRecord.WAITING]): The kind of record, here ``RequestRecord.WAITING``.

        Returns:
            Optional[IntakeRecord]: The submission with its screenshot, or ``None`` when none waits.
        """

    @override
    async def read(
        self, key: Optional[RecordId] = None, **kwargs: Unpack[RequestReadOptions]
    ) -> Union[Optional[IntakeRecord], ListingCounts]:
        """Read the record of a submission with its screenshot, or another record the options name.

        Args:
            key (Optional[RecordId]): The submission identifier, where ``None`` and no record reads nothing.
            **kwargs (Unpack[RequestReadOptions]): The record wanted and what it needs.

        Returns:
            Union[Optional[IntakeRecord], ListingCounts]: The record, the counts, or ``None`` when there is none.

        Raises:
            SERequestIntakeRecordUnreadableError: If the stored row is not a valid record.

        Notes:
            - ``record`` is ``counts`` with ``listing``, ``reported`` with ``request`` and ``company``, or ``waiting``.
        """
        self.logger.info("Start reading the intake records.")
        match kwargs.get("record"):
            case None:
                self.logger.info("Read one intake record by its key.")
                if key is None:
                    return None
                return await self._find(key)
            case RequestRecord.COUNTS:
                self.logger.info("Read the counts of the intake records.")
                return await self._read_counts(kwargs["listing"])
            case RequestRecord.REPORTED:
                self.logger.info("Read the reported intake record of a ticket.")
                return await self._read_reported(kwargs["request"], kwargs["company"])
            case RequestRecord.WAITING:
                self.logger.info("Read the waiting intake record.")
                return await self._read_waiting()
        self.logger.warning("No intake record of this kind can be read.")
        return None

    async def update(self, key: RecordId, change: IntakeRecord) -> IntakeRecord:
        """Change the progress of a submission, never erasing a step already stored.

        Args:
            key (RecordId): The submission identifier.
            change (IntakeRecord): The record whose progress (feature, ticket, advisory, link, filed) is stored.

        Returns:
            IntakeRecord: The record as stored.

        Raises:
            SERequestIntakeRecordUnwritableError: If the submission is unknown, or the ticket number comes without
                its identifier.

        Notes:
            - A ticket number with its identifier adds the ticket, once, before the submission refers to it.
            - A step that ``change`` leaves empty keeps its stored value, and a flag is only ever set.
        """
        self.logger.info("Start updating one intake record.")
        if change.ticket_number is not None and change.ticket_id is None:
            self.logger.error("A ticket number comes without its identifier.")
            raise SERequestIntakeRecordUnwritableError("Cannot store a ticket number without its identifier.")
        statement = (
            sqlalchemy.update(RequestTable)
            .where(RequestTable.submission_id == key.value)
            .values(changed_at=sqlalchemy.func.now())
        )
        if change.feature_number is not None:
            statement = statement.values(feature_number=change.feature_number)
        if change.ticket_number is not None:
            statement = statement.values(ticket_number=change.ticket_number)
        if change.advisory_id is not None:
            statement = statement.values(advisory_id=change.advisory_id)
        if change.sub_issue_linked:
            statement = statement.values(linked_to_feature=True)
        if change.filed:
            statement = statement.values(filed=True)
        async with self.database.transaction():
            if change.ticket_number is not None:
                await self._run(
                    insert(UserTicketTable)
                    .values(number=change.ticket_number, github_id=change.ticket_id)
                    .on_conflict_do_nothing(index_elements=[UserTicketTable.number])
                )
            changed = await self._run(statement)
            if not changed:
                self.logger.error("The submission to update is unknown.")
                raise SERequestIntakeRecordUnwritableError("Cannot update an unknown submission.")
            stored = await self._find(key)
        if stored is None:
            self.logger.error("An updated intake record cannot be read back.")
            raise SERequestIntakeRecordUnwritableError("Cannot read back the intake record just updated.")
        self.logger.info("Updated one intake record.")
        return stored

    async def delete(self, key: RecordId) -> None:
        """Refuse: an intake record is kept.

        Args:
            key (RecordId): The submission identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting one intake record.")
        raise self._unsupported("delete")

    @overload
    async def list(self, query: Optional[ListingQuery] = None) -> List[IntakeRecord]:
        """List one page of submissions.

        Args:
            query (Optional[ListingQuery]): The view, the filters and the page wanted, where ``None`` lists nothing.

        Returns:
            List[IntakeRecord]: The submissions of the page.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestRecord.REPORTER], request: int
    ) -> List[IntakeRecord]:
        """List the public submissions of a ticket, without their screenshots.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestRecord.REPORTER]): The kind of record, here ``RequestRecord.REPORTER``.
            request (int): The number of the ticket.

        Returns:
            List[IntakeRecord]: The submissions by submission id.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestRecord.TICKET_FILING], tickets: List[int]
    ) -> List[IntakeFiling]:
        """Give, for each ticket, its reporters and its first feature.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestRecord.TICKET_FILING]): The kind of record, here ``RequestRecord.TICKET_FILING``.
            tickets (List[int]): The numbers of the tickets.

        Returns:
            List[IntakeFiling]: One filing for each ticket that has a submission that is no security report.
        """

    @overload
    async def list(
        self, query: None = None, *, record: Literal[RequestRecord.FEATURE_FILING], features: List[int]
    ) -> List[IntakeFiling]:
        """Give, for each feature, its first ticket.

        Args:
            query (None): Not used, left at ``None``.
            record (Literal[RequestRecord.FEATURE_FILING]): The kind of record, here ``RequestRecord.FEATURE_FILING``.
            features (List[int]): The numbers of the features.

        Returns:
            List[IntakeFiling]: One filing for each feature that has a ticket, from a submission that is no security
                report.
        """

    @override
    async def list(
        self, query: Optional[ListingQuery] = None, **kwargs: Unpack[RequestListOptions]
    ) -> Union[List[IntakeRecord], List[IntakeFiling]]:
        """List one page of records, or another list of records the options name.

        Args:
            query (Optional[ListingQuery]): The view, the filters and the page wanted, where ``None`` and no record
                lists nothing.
            **kwargs (Unpack[RequestListOptions]): The record wanted and what it needs.

        Returns:
            Union[List[IntakeRecord], List[IntakeFiling]]: The page, the reporters or the filings.

        Raises:
            SERequestIntakeRecordUnreadableError: If a stored row is not a valid record.

        Notes:
            - A state that is not ``Active`` gives nothing.
            - ``record`` is ``reporter`` with ``request``, ``ticket-filing`` with ``tickets`` or ``feature-filing``
              with ``features``.
        """
        self.logger.info("Start listing the intake records.")
        match kwargs.get("record"):
            case None:
                self.logger.info("List the intake records of a page.")
                if query is None:
                    return []
                return await self._list(query)
            case RequestRecord.REPORTER:
                self.logger.info("List the reporters of a ticket.")
                return await self._list_reporters(kwargs["request"])
            case RequestRecord.TICKET_FILING:
                self.logger.info("List the ticket filing of the tickets.")
                return await self._list_ticket_filings(kwargs["tickets"])
            case RequestRecord.FEATURE_FILING:
                self.logger.info("List the feature filing of the features.")
                return await self._list_feature_filings(kwargs["features"])
        self.logger.warning("No intake record of this kind can be listed.")
        return []
