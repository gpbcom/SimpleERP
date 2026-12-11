from __future__ import annotations

# Standard library imports
import base64
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional

# Third-party imports
import sqlalchemy
from pydantic import ValidationError
from sqlalchemy import RowMapping
from sqlalchemy.dialects.postgresql import aggregate_order_by, insert

# First-party imports
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.request.exceptions import (
    SERequestIntakeRecordUnreadableError,
    SERequestIntakeRecordUnwritableError,
)
from erp_devops.storage.tables.request.submission.request import RequestTable
from erp_devops.storage.tables.request.submission.screenshot.region import RequestScreenshotRegionTable
from erp_devops.storage.tables.request.submission.screenshot.screenshot import RequestScreenshotTable
from erp_devops.storage.tables.request.ticket.ticket import UserTicketTable
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_counts import ListingCounts
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.enums import RequestKind
from erp_models.records.request.intake.bug_or_feature_request import BugOrFeatureRequest
from erp_models.records.request.intake.filing import IntakeFiling
from erp_models.records.request.intake.record import IntakeRecord
from erp_models.records.request.screenshot.mask_region import MaskRegion
from erp_models.records.request.screenshot.masked import MaskedScreenshot
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission


class RequestRepository(SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]):
    """Keep the intake submissions in the tables of the request (UC-F25-01, UC-F25-02, BR-F25-02).

    Attributes:
        ACTIVE (ClassVar[str]): The only state a stored submission has.
        STATE (ClassVar[str]): The name of the state filter and facet.
        COMPANY (ClassVar[str]): The name of the company filter and facet.
        KIND (ClassVar[str]): The name of the kind filter and facet.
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
        """Build the selection of the requests with the identifier of their ticket.

        Returns:
            sqlalchemy.Select: The selection, to which conditions, an order and a page are added.
        """
        self.logger.debug("Select the requests with the identifier of their ticket.")
        joined = sqlalchemy.join(
            RequestTable, UserTicketTable, RequestTable.ticket_number == UserTicketTable.number, isouter=True
        )
        return sqlalchemy.select(*RequestTable.__table__.c, UserTicketTable.github_id.label("ticket_id")).select_from(
            joined
        )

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

    def _record(self, row: RowMapping, screenshot: Optional[MaskedScreenshot]) -> IntakeRecord:
        """Build a record from a row.

        Args:
            row (RowMapping): The row of the request, with ``ticket_id``.
            screenshot (Optional[MaskedScreenshot]): The masked screenshot, if it was read.

        Returns:
            IntakeRecord: The record.

        Raises:
            SERequestIntakeRecordUnreadableError: If the row is not a valid record.
        """
        try:
            submission = IntakeSubmission(
                submission_id=RecordId(value=row["submission_id"]),
                request=BugOrFeatureRequest(
                    company=CompanyId(value=row["company_id"]),
                    reporter=row["reporter"],
                    kind=RequestKind(row["kind"]),
                    text=row["text"],
                ),
                examples=list(row["examples"]),
                security=row["security"],
                company_sectors=list(row["company_sectors"]),
                screenshot=screenshot,
            )
            return IntakeRecord(
                submission=submission,
                route=IntakeRoute(row["route"]),
                feature_number=row["feature_number"],
                ticket_number=row["ticket_number"],
                ticket_id=row["ticket_id"],
                sub_issue_linked=row["linked_to_feature"],
                advisory_id=row["advisory_id"],
                filed=row["filed"],
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot read one intake record: %s.", type(error).__name__)
            raise SERequestIntakeRecordUnreadableError("Cannot read one intake record.") from error

    def _records(self, rows: List[RowMapping]) -> List[IntakeRecord]:
        """Build records without a screenshot from rows.

        Args:
            rows (List[RowMapping]): The rows of the requests.

        Returns:
            List[IntakeRecord]: The records, in the order of the rows.
        """
        return [self._record(row, None) for row in rows]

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

    async def _screenshot(self, submission_id: str) -> Optional[MaskedScreenshot]:
        """Read the masked screenshot of a submission.

        Args:
            submission_id (str): The submission identifier.

        Returns:
            Optional[MaskedScreenshot]: The screenshot with its regions, or ``None`` when there is none.
        """
        image = await self._one(
            sqlalchemy.select(RequestScreenshotTable.png).where(RequestScreenshotTable.submission_id == submission_id)
        )
        if image is None:
            self.logger.debug("The submission has no screenshot.")
            return None
        rows = await self._all(
            sqlalchemy.select(RequestScreenshotRegionTable)
            .where(RequestScreenshotRegionTable.submission_id == submission_id)
            .order_by(RequestScreenshotRegionTable.position)
        )
        regions = [
            MaskRegion(x_px=row["x_px"], y_px=row["y_px"], width_px=row["width_px"], height_px=row["height_px"])
            for row in rows
        ]
        return MaskedScreenshot(png_base64=base64.b64encode(bytes(image["png"])).decode("ascii"), regions=regions)

    async def _complete(self, row: Optional[RowMapping]) -> Optional[IntakeRecord]:
        """Build a record from a row, with its screenshot.

        Args:
            row (Optional[RowMapping]): The row of the request, or ``None``.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is no row.
        """
        if row is None:
            self.logger.debug("No request matches.")
            return None
        return self._record(row, await self._screenshot(row["submission_id"]))

    async def _find(self, key: RecordId) -> Optional[IntakeRecord]:
        """Read one record with its screenshot, without logging a start line.

        Args:
            key (RecordId): The submission identifier.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is none.
        """
        self.logger.debug("Read one submission with its screenshot.")
        row = await self._one(self._select_records().where(RequestTable.submission_id == key.value))
        return await self._complete(row)

    async def _insert_screenshot(self, key: RecordId, screenshot: MaskedScreenshot) -> None:
        """Write the image of a submission and its regions.

        Args:
            key (RecordId): The submission identifier.
            screenshot (MaskedScreenshot): The masked screenshot.
        """
        await self._run(insert(RequestScreenshotTable).values(submission_id=key.value, png=screenshot.png_bytes))
        if not screenshot.regions:
            self.logger.debug("The screenshot has no region.")
            return
        await self._run(
            insert(RequestScreenshotRegionTable).values(
                [
                    {
                        "submission_id": key.value,
                        "position": position,
                        "x_px": region.x_px,
                        "y_px": region.y_px,
                        "width_px": region.width_px,
                        "height_px": region.height_px,
                    }
                    for position, region in enumerate(screenshot.regions)
                ]
            )
        )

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
        submission = payload.submission
        key = submission.submission_id
        async with self.database.transaction():
            inserted = await self._run(
                insert(RequestTable)
                .values(
                    submission_id=key.value,
                    company_id=submission.request.company.value,
                    reporter=submission.request.reporter,
                    kind=submission.request.kind.value,
                    text=submission.request.text,
                    examples=submission.examples,
                    security=submission.security,
                    company_sectors=submission.company_sectors,
                    route=payload.route.value,
                )
                .on_conflict_do_nothing(index_elements=[RequestTable.submission_id])
            )
            if inserted and submission.screenshot is not None:
                await self._insert_screenshot(key, submission.screenshot)
            stored = await self._find(key)
        if stored is None:
            self.logger.error("A created intake record cannot be read back.")
            raise SERequestIntakeRecordUnwritableError("Cannot read back the intake record just created.")
        self.logger.info("Created one intake record, %d new.", inserted)
        return stored

    async def read(self, key: RecordId) -> Optional[IntakeRecord]:
        """Read the record of a submission, with its screenshot.

        Args:
            key (RecordId): The submission identifier.

        Returns:
            Optional[IntakeRecord]: The record, or ``None`` when there is none.

        Raises:
            SERequestIntakeRecordUnreadableError: If the stored row is not a valid record.
        """
        self.logger.info("Start reading one intake record.")
        return await self._find(key)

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

    async def list(self, query: ListingQuery) -> List[IntakeRecord]:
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
        self.logger.info("Start listing the intake records.")
        rows = await self._all(self._page(query, self._select_records()))
        self.logger.info("Listed %d intake records.", len(rows))
        return self._records(rows)

    async def read_counts(self, query: ListingQuery) -> ListingCounts:
        """Count the filtered rows, whatever the page, with their facets.

        Args:
            query (ListingQuery): The filters wanted.

        Returns:
            ListingCounts: The total and the facets state, company and kind.

        Notes:
            - The total and the facets are one statement, with grouping sets.
        """
        self.logger.info("Start counting the intake records.")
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

    async def read_reported(self, request: int, company: CompanyId) -> Optional[IntakeRecord]:
        """Read the first public submission of a company for a ticket.

        Args:
            request (int): The number of the ticket.
            company (CompanyId): The company.

        Returns:
            Optional[IntakeRecord]: The submission with its screenshot, or ``None`` when there is none.

        Raises:
            SERequestIntakeRecordUnreadableError: If the stored row is not a valid record.
        """
        self.logger.info("Start reading the reported request of a ticket.")
        row = await self._one(
            self._select_records()
            .where(
                RequestTable.ticket_number == request,
                RequestTable.company_id == company.value,
                RequestTable.security.is_(False),
            )
            .order_by(RequestTable.submission_id)
            .limit(1)
        )
        return await self._complete(row)

    async def list_reporters(self, request: int) -> List[IntakeRecord]:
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
        self.logger.info("Start listing the reporters of a ticket.")
        rows = await self._all(
            self._select_records()
            .where(RequestTable.ticket_number == request, RequestTable.security.is_(False))
            .order_by(RequestTable.submission_id)
        )
        return self._records(rows)

    async def read_waiting(self) -> Optional[IntakeRecord]:
        """Read the first submission that is neither filed nor a security report.

        Returns:
            Optional[IntakeRecord]: The submission with its screenshot, or ``None`` when none waits.

        Raises:
            SERequestIntakeRecordUnreadableError: If the stored row is not a valid record.
        """
        self.logger.info("Start reading the waiting intake record.")
        row = await self._one(
            self._select_records()
            .where(RequestTable.filed.is_(False), RequestTable.security.is_(False))
            .order_by(RequestTable.submission_id)
            .limit(1)
        )
        return await self._complete(row)

    async def list_ticket_filings(self, tickets: List[int]) -> List[IntakeFiling]:
        """Give, per ticket, its reporters and its first feature.

        Args:
            tickets (List[int]): The numbers of the tickets.

        Returns:
            List[IntakeFiling]: One filing per ticket that has a submission that is no security report.

        Notes:
            - Rows of the keys given: one per ticket asked for.
        """
        self.logger.info("Start listing the filings of %d tickets.", len(tickets))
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

    async def list_feature_filings(self, features: List[int]) -> List[IntakeFiling]:
        """Give, per feature, its first ticket.

        Args:
            features (List[int]): The numbers of the features.

        Returns:
            List[IntakeFiling]: One filing per feature that has a ticket, from a submission that is no security report.

        Notes:
            - Rows of the keys given: one per feature asked for.
        """
        self.logger.info("Start listing the filings of %d features.", len(features))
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
