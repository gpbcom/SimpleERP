from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal
from logging import Logger, getLogger
from typing import Dict, List, Optional, Tuple, Union

# Third-party imports
import sqlalchemy
from sqlalchemy import (
    BigInteger,
    Boolean,
    ColumnElement,
    Float,
    Numeric,
    RowMapping,
    Select,
    Subquery,
    case,
    cast,
    func,
    literal,
    null,
    select,
    type_coerce,
)
from sqlalchemy.dialects.postgresql import ARRAY, aggregate_order_by, array_agg, insert
from sqlalchemy.orm import InstrumentedAttribute

# First-party imports
from erp_devops.storage.agent.exceptions import SEDevOpsAgentRunAlreadyStoredError
from erp_devops.storage.bases.database import Database
from erp_devops.storage.bases.sql import SqlRepository
from erp_devops.storage.tables.agent.right import AgentRightTable
from erp_devops.storage.tables.agent.run.last_start import AgentRunRequestTable
from erp_devops.storage.tables.agent.run.read import AgentRunReadTable
from erp_devops.storage.tables.agent.run.run import AgentRunTable
from erp_devops.storage.tables.agent.run.write import AgentRunWriteTable
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WorkKind, WriteKind
from erp_models.records.agent.devops_agent.run.read import DevOpsAgentRead
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.devops_agent.run.write import DevOpsAgentWrite
from erp_models.records.agent.quality_totals import QualityTotals
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.records.spend.cost.run import RunCost
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission


class DevOpsAgentRepository(SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]):
    """Keep one record per agent run, and the rights of the agents, in PostgreSQL (E-F25-10, BR-F25-11, UC-F25-17).

    Attributes:
        COST_PLACES (Decimal): The quantum of a cost in euros, two decimals.
        SECONDS_PER_HOUR (int): The seconds in an hour.
        database (Database): The open database the statements run on.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the agent run, with what it read and wrote: its key is its run id, and a list is asked with
          a request number.
        - **A run is stored in one transaction:** the run, its reads, its writes and the last start of its request.
        - The reads and the writes of several runs are read with one statement each.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, a run is recorded once
          and the records stay for the audit.
        - A right is one row per repository and permission, and the last one saved wins.
        - **A record's content and the references of the reads and writes are never logged.**
        - The costs are converted at the rate given, then rounded to two decimals, half up, run by run.
        - The quality totals group, sum and take medians in the database, under the rules of
          ``EvaluationSetBuilder``.
    """

    COST_PLACES = Decimal("0.01")
    SECONDS_PER_HOUR = 3600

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

    def _run_values(self, run: DevOpsAgentRun) -> Dict[str, Union[str, int, bool, datetime, Decimal, None]]:
        """Give the columns of the row of one run.

        Args:
            run (DevOpsAgentRun): The run.

        Returns:
            Dict[str, Union[str, int, bool, datetime, Decimal, None]]: The value of each column the run sets.
        """
        self.logger.debug("Build the row of an agent run.")
        return {
            "run_id": run.run_id.value,
            "repository": run.repository,
            "request_number": run.request,
            "workflow": run.workflow,
            "customer_ref": run.customer_ref.value if run.customer_ref is not None else None,
            "started_at": run.started_at,
            "ended_at": run.ended_at,
            "turns": run.turns,
            "input_tokens": run.input_tokens,
            "output_tokens": run.output_tokens,
            "cost_usd": run.cost_usd,
            "requested_at": run.requested_at,
            "user_ticket_at": run.user_ticket_at,
            "released_at": run.released_at,
            "approved_first_time": run.approved_first_time,
            "first_candidate_passed": run.first_candidate_passed,
            "revision": run.revision,
            "candidates_rejected": run.candidates_rejected,
            "spec_checks_run": run.spec_checks_run,
            "spec_checks_passed": run.spec_checks_passed,
            "work_kind": run.work_kind.value if run.work_kind is not None else None,
        }

    def _read_values(self, run: DevOpsAgentRun) -> List[Dict[str, Union[str, int, None]]]:
        """Give the rows of the reads of one run.

        Args:
            run (DevOpsAgentRun): The run.

        Returns:
            List[Dict[str, Union[str, int, None]]]: One row per read, numbered from zero.
        """
        self.logger.debug("Build %d read rows.", len(run.reads))
        return [
            {
                "run_id": run.run_id.value,
                "position": position,
                "target": read.target.value,
                "reference": read.reference,
                "customer_ref": read.customer_ref.value if read.customer_ref is not None else None,
            }
            for position, read in enumerate(run.reads)
        ]

    def _write_values(self, run: DevOpsAgentRun) -> List[Dict[str, Union[str, int]]]:
        """Give the rows of the writes of one run.

        Args:
            run (DevOpsAgentRun): The run.

        Returns:
            List[Dict[str, Union[str, int]]]: One row per write, numbered from zero.
        """
        self.logger.debug("Build %d write rows.", len(run.writes))
        return [
            {"run_id": run.run_id.value, "position": position, "kind": write.kind.value, "reference": write.reference}
            for position, write in enumerate(run.writes)
        ]

    def _to_run(self, row: RowMapping, reads: List[DevOpsAgentRead], writes: List[DevOpsAgentWrite]) -> DevOpsAgentRun:
        """Build one run from its row, its reads and its writes.

        Args:
            row (RowMapping): The row of ``agent_run``.
            reads (List[DevOpsAgentRead]): The reads of the run, in order.
            writes (List[DevOpsAgentWrite]): The writes of the run, in order.

        Returns:
            DevOpsAgentRun: The run.
        """
        self.logger.debug("Build an agent run from its rows.")
        customer_ref = row["customer_ref"]
        work_kind = row["work_kind"]
        return DevOpsAgentRun(
            run_id=RecordId(value=row["run_id"]),
            repository=row["repository"],
            request=row["request_number"],
            workflow=row["workflow"],
            customer_ref=RecordId(value=customer_ref) if customer_ref is not None else None,
            started_at=row["started_at"],
            ended_at=row["ended_at"],
            turns=row["turns"],
            input_tokens=row["input_tokens"],
            output_tokens=row["output_tokens"],
            cost_usd=row["cost_usd"],
            reads=reads,
            writes=writes,
            requested_at=row["requested_at"],
            user_ticket_at=row["user_ticket_at"],
            released_at=row["released_at"],
            approved_first_time=row["approved_first_time"],
            first_candidate_passed=row["first_candidate_passed"],
            revision=row["revision"],
            candidates_rejected=row["candidates_rejected"],
            spec_checks_run=row["spec_checks_run"],
            spec_checks_passed=row["spec_checks_passed"],
            work_kind=WorkKind(work_kind) if work_kind is not None else None,
        )

    def _to_runs(
        self, rows: List[RowMapping], read_rows: List[RowMapping], write_rows: List[RowMapping]
    ) -> List[DevOpsAgentRun]:
        """Build the runs of some rows, with their reads and writes grouped by run.

        Args:
            rows (List[RowMapping]): The rows of ``agent_run``, in the order to keep.
            read_rows (List[RowMapping]): The rows of the reads of those runs, by run and position.
            write_rows (List[RowMapping]): The rows of the writes of those runs, by run and position.

        Returns:
            List[DevOpsAgentRun]: The runs, in the order of ``rows``.
        """
        reads: Dict[str, List[DevOpsAgentRead]] = {}
        for read in read_rows:
            customer_ref = read["customer_ref"]
            reads.setdefault(read["run_id"], []).append(
                DevOpsAgentRead(
                    target=ReadTarget(read["target"]),
                    reference=read["reference"],
                    customer_ref=RecordId(value=customer_ref) if customer_ref is not None else None,
                )
            )
        writes: Dict[str, List[DevOpsAgentWrite]] = {}
        for write in write_rows:
            writes.setdefault(write["run_id"], []).append(
                DevOpsAgentWrite(kind=WriteKind(write["kind"]), reference=write["reference"])
            )
        self.logger.debug("Built %d agent runs.", len(rows))
        return [self._to_run(row, reads.get(row["run_id"], []), writes.get(row["run_id"], [])) for row in rows]

    def _to_right(self, row: RowMapping) -> DevOpsAgentRight:
        """Build one right from its row.

        Args:
            row (RowMapping): The row of ``agent_right``.

        Returns:
            DevOpsAgentRight: The right.
        """
        self.logger.debug("Build an agent right from its row.")
        return DevOpsAgentRight(
            repository=row["repository"],
            permission=AgentPermission(row["permission"]),
            granted=row["granted"],
            changed_by=ActorRole(row["changed_by"]),
            changed_at=row["changed_at"],
        )

    def _cost_eur(self, rate: Decimal) -> ColumnElement[Decimal]:
        """Give the expression of the cost of a run in euros, rounded to two decimals.

        Args:
            rate (Decimal): The euros for one US dollar.

        Returns:
            ColumnElement[Decimal]: The rounded cost, half up since a cost is never negative.
        """
        self.logger.debug("Build the cost expression.")
        return func.round(AgentRunTable.cost_usd * cast(literal(rate), Numeric), 2)

    def _first[ValueT](self, column: InstrumentedAttribute[ValueT], stated: bool) -> ColumnElement[ValueT]:
        """Give the first value of a column among the runs of one case, in order of start.

        Args:
            column (InstrumentedAttribute[ValueT]): The column.
            stated (bool): Whether the runs that hold ``NULL`` are skipped.

        Returns:
            ColumnElement[ValueT]: The first value, ``NULL`` when no run states it.
        """
        self.logger.debug("Build the first value of a column.")
        aggregate = array_agg(
            aggregate_order_by(column, AgentRunTable.started_at, AgentRunTable.recorded_at, AgentRunTable.run_id)
        )
        source = aggregate.filter(column.is_not(None)) if stated else aggregate
        return type_coerce(source, ARRAY(column.type))[1]

    def _cases(self, period_from: datetime, period_to: datetime) -> Subquery:
        """Build the query that gives one row per repository and request of the period that has a request time.

        Args:
            period_from (datetime): The start of the period, included.
            period_to (datetime): The end of the period, excluded.

        Returns:
            Subquery: The query, one row per case, with its figures.
        """
        self.logger.debug("Build the query of the cases of a period.")
        run = AgentRunTable
        requested = self._first(run.requested_at, True)
        ticket = self._first(run.user_ticket_at, True)
        released = self._first(run.released_at, True)
        passed = self._first(run.first_candidate_passed, True)
        known = case((passed.is_not(None), True), else_=func.bool_or(run.candidates_rejected > 0))
        return (
            select(
                func.coalesce(self._first(run.work_kind, True), self._first(run.workflow, False)).label("kind"),
                literal(True).label("is_case"),
                self._first(run.approved_first_time, True).label("approved"),
                passed.label("passed"),
                (func.extract("epoch", ticket - requested) / self.SECONDS_PER_HOUR).label("triage_h"),
                (func.extract("epoch", released - requested) / self.SECONDS_PER_HOUR).label("ship_h"),
                known.label("rejected_known"),
                case((known, func.sum(run.candidates_rejected)), else_=null()).label("rejected_sum"),
                func.sum(run.spec_checks_run).label("checks_run"),
                func.sum(run.spec_checks_passed).label("checks_passed"),
                func.count().filter(run.revision.is_(True)).label("revision_runs"),
            )
            .where(run.started_at >= period_from, run.started_at < period_to)
            .group_by(run.repository, run.request_number)
            .having(func.count(run.requested_at) > 0)
            .subquery("cases")
        )

    def _case_rows(self, period_from: datetime, period_to: datetime) -> Select[Tuple[str, bool]]:
        """Build the query of the cases, typed to be joined with the runs by a union.

        Args:
            period_from (datetime): The start of the period, included.
            period_to (datetime): The end of the period, excluded.

        Returns:
            Select[Tuple[str, bool]]: The cases, under the columns of the union.
        """
        self.logger.debug("Build the case rows of a period.")
        cases = self._cases(period_from, period_to)
        return select(
            cases.c.kind,
            cases.c.is_case,
            cases.c.approved,
            cases.c.passed,
            cast(cases.c.triage_h, Float).label("triage_h"),
            cast(cases.c.ship_h, Float).label("ship_h"),
            cases.c.rejected_known,
            cast(cases.c.rejected_sum, BigInteger).label("rejected_sum"),
            cast(cases.c.checks_run, BigInteger).label("checks_run"),
            cast(cases.c.checks_passed, BigInteger).label("checks_passed"),
            cast(cases.c.revision_runs, BigInteger).label("revision_runs"),
        )

    def _run_rows(self, period_from: datetime, period_to: datetime) -> Select[Tuple[str, bool]]:
        """Build the query of the runs of a period, typed to be joined with the cases by a union.

        Args:
            period_from (datetime): The start of the period, included.
            period_to (datetime): The end of the period, excluded.

        Returns:
            Select[Tuple[str, bool]]: One row per run, under the columns of the union.
        """
        self.logger.debug("Build the run rows of a period.")
        run = AgentRunTable
        return select(
            func.coalesce(run.work_kind, run.workflow).label("kind"),
            literal(False).label("is_case"),
            cast(null(), Boolean).label("approved"),
            cast(null(), Boolean).label("passed"),
            cast(null(), Float).label("triage_h"),
            cast(null(), Float).label("ship_h"),
            cast(null(), Boolean).label("rejected_known"),
            cast(null(), BigInteger).label("rejected_sum"),
            cast(null(), BigInteger).label("checks_run"),
            cast(null(), BigInteger).label("checks_passed"),
            cast(null(), BigInteger).label("revision_runs"),
        ).where(run.started_at >= period_from, run.started_at < period_to)

    def _quality_query(self, period_from: datetime, period_to: datetime) -> Select[Tuple[str, int]]:
        """Build the query of the quality totals, the whole period and each kind.

        Args:
            period_from (datetime): The start of the period, included.
            period_to (datetime): The end of the period, excluded.

        Returns:
            Select[Tuple[str, int]]: One row for the whole period, with ``NULL`` as its kind, then one per kind.
        """
        self.logger.debug("Build the query of the quality totals.")
        union = self._run_rows(period_from, period_to).union_all(self._case_rows(period_from, period_to))
        rows = union.subquery("rows")
        c = rows.c
        return (
            select(
                c.kind.label("kind"),
                func.count().filter(c.is_case.is_(False)).label("run_count"),
                func.count().filter(c.is_case.is_(True)).label("case_count"),
                func.count(c.approved).label("approval_known"),
                func.count().filter(c.approved.is_(True)).label("approval_yes"),
                func.count(c.triage_h).label("triage_known"),
                func.percentile_cont(0.5).within_group(c.triage_h).label("triage_median_h"),
                func.count(c.ship_h).label("ship_known"),
                func.percentile_cont(0.5).within_group(c.ship_h).label("ship_median_h"),
                func.count().filter(c.rejected_known.is_(True)).label("rejected_known"),
                func.coalesce(func.sum(c.rejected_sum), 0).label("rejected_sum"),
                func.count(c.passed).label("first_known"),
                func.count().filter(c.passed.is_(True)).label("first_yes"),
                func.count().filter(c.checks_run > 0).label("checks_cases"),
                func.coalesce(func.sum(c.checks_run), 0).label("checks_run"),
                func.coalesce(func.sum(c.checks_passed), 0).label("checks_passed"),
                func.coalesce(func.sum(c.revision_runs), 0).label("revision_runs"),
            )
            .group_by(func.rollup(c.kind))
            .order_by(c.kind.asc().nulls_first())
        )

    def _to_totals(self, row: RowMapping) -> QualityTotals:
        """Build the totals of one kind from its row.

        Args:
            row (RowMapping): The row of the quality query.

        Returns:
            QualityTotals: The totals.
        """
        self.logger.debug("Build quality totals from a row.")
        return QualityTotals(
            kind=row["kind"],
            run_count=int(row["run_count"]),
            case_count=int(row["case_count"]),
            approval_known=int(row["approval_known"]),
            approval_yes=int(row["approval_yes"]),
            triage_known=int(row["triage_known"]),
            triage_median_h=row["triage_median_h"],
            ship_known=int(row["ship_known"]),
            ship_median_h=row["ship_median_h"],
            rejected_known=int(row["rejected_known"]),
            rejected_sum=int(row["rejected_sum"]),
            first_known=int(row["first_known"]),
            first_yes=int(row["first_yes"]),
            checks_cases=int(row["checks_cases"]),
            checks_run=int(row["checks_run"]),
            checks_passed=int(row["checks_passed"]),
            revision_runs=int(row["revision_runs"]),
        )

    async def _runs_of(self, statement: sqlalchemy.Executable) -> List[DevOpsAgentRun]:
        """Read some runs with their reads and their writes, in three statements whatever their number.

        Args:
            statement (sqlalchemy.Executable): The statement that selects the rows of ``agent_run`` in order.

        Returns:
            List[DevOpsAgentRun]: The runs, in the order of the statement.
        """
        self.logger.debug("Read agent runs with their reads and writes.")
        rows = await self._all(statement)
        if not rows:
            return []
        ids = [row["run_id"] for row in rows]
        reads = await self._all(
            select(AgentRunReadTable.__table__)
            .where(AgentRunReadTable.run_id.in_(ids))
            .order_by(AgentRunReadTable.run_id, AgentRunReadTable.position)
        )
        writes = await self._all(
            select(AgentRunWriteTable.__table__)
            .where(AgentRunWriteTable.run_id.in_(ids))
            .order_by(AgentRunWriteTable.run_id, AgentRunWriteTable.position)
        )
        return self._to_runs(rows, reads, writes)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: DevOpsAgentRun) -> DevOpsAgentRun:
        """Store one run with its reads and writes, and the last start of its request, in one transaction.

        Args:
            payload (DevOpsAgentRun): The run to store.

        Returns:
            DevOpsAgentRun: The run stored.

        Raises:
            SEDevOpsAgentRunAlreadyStoredError: If a run of the same run id is already stored.
        """
        self.logger.info("Start storing the agent run %s.", payload.run_id.value)
        async with self.database.transaction():
            stored = await self._one(
                insert(AgentRunTable)
                .values(self._run_values(payload))
                .on_conflict_do_nothing(index_elements=[AgentRunTable.run_id])
                .returning(AgentRunTable.run_id)
            )
            if stored is None:
                self.logger.error("Agent run %s is already stored.", payload.run_id.value)
                raise SEDevOpsAgentRunAlreadyStoredError(f"Agent run {payload.run_id.value!r} is already stored.")
            if payload.reads:
                await self._run(insert(AgentRunReadTable).values(self._read_values(payload)))
            if payload.writes:
                await self._run(insert(AgentRunWriteTable).values(self._write_values(payload)))
            request = insert(AgentRunRequestTable).values(
                request_number=payload.request, last_started_at=payload.started_at
            )
            await self._run(
                request.on_conflict_do_update(
                    index_elements=[AgentRunRequestTable.request_number],
                    set_={
                        "last_started_at": func.greatest(
                            AgentRunRequestTable.last_started_at, request.excluded.last_started_at
                        )
                    },
                )
            )
        self.logger.info("Stored agent run %s.", payload.run_id.value)
        return payload

    async def read(self, key: RecordId) -> Optional[DevOpsAgentRun]:
        """Find one run by its run id.

        Args:
            key (RecordId): The run identifier.

        Returns:
            Optional[DevOpsAgentRun]: The run, or ``None`` when there is none.
        """
        self.logger.info("Start reading the agent run %s.", key.value)
        runs = await self._runs_of(select(AgentRunTable.__table__).where(AgentRunTable.run_id == key.value))
        if not runs:
            self.logger.debug("No agent run %s.", key.value)
            return None
        return runs[0]

    async def update(self, key: RecordId, change: NoPayload) -> DevOpsAgentRun:
        """Refuse the change of a run: a run is recorded once.

        Args:
            key (RecordId): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            DevOpsAgentRun: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the update of the agent run %s.", key.value)
        raise self._unsupported("update")

    async def delete(self, key: RecordId) -> None:
        """Refuse the deletion of a run: the records stay for the audit.

        Args:
            key (RecordId): The run identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the deletion of the agent run %s.", key.value)
        raise self._unsupported("delete")

    async def list(self, query: int) -> List[DevOpsAgentRun]:
        """List the runs of one request, in recorded order.

        Args:
            query (int): The request number.

        Returns:
            List[DevOpsAgentRun]: The runs, empty when there are none.

        Notes:
            - Rows of one parent: the runs of one request, each with its reads and writes.
        """
        self.logger.info("Start listing the agent runs of the request %d.", query)
        runs = await self._runs_of(
            select(AgentRunTable.__table__)
            .where(AgentRunTable.request_number == query)
            .order_by(AgentRunTable.recorded_at, AgentRunTable.run_id)
        )
        self.logger.debug("Found %d agent runs for request %d.", len(runs), query)
        return runs

    async def create_right(self, right: DevOpsAgentRight) -> DevOpsAgentRight:
        """Save one right: the last saved for a repository and a permission wins.

        Args:
            right (DevOpsAgentRight): The right to save.

        Returns:
            DevOpsAgentRight: The right saved.
        """
        self.logger.info("Start saving the right %s of an agent repository.", right.permission.value)
        statement = insert(AgentRightTable).values(
            repository=right.repository,
            permission=right.permission.value,
            granted=right.granted,
            changed_by=right.changed_by.value,
            changed_at=right.changed_at,
        )
        await self._run(
            statement.on_conflict_do_update(
                index_elements=[AgentRightTable.repository, AgentRightTable.permission],
                set_={
                    "granted": statement.excluded.granted,
                    "changed_by": statement.excluded.changed_by,
                    "changed_at": statement.excluded.changed_at,
                },
            )
        )
        self.logger.info("Saved the right %s of an agent repository.", right.permission.value)
        return right

    async def read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]:
        """Find the right in force of one permission of one repository.

        Args:
            key (Tuple[str, AgentPermission]): The repository, as ``owner/name``, and the permission.

        Returns:
            Optional[DevOpsAgentRight]: The right, or ``None`` when none was saved.
        """
        self.logger.info("Start reading the right %s of an agent repository.", key[1].value)
        repository, permission = key
        row = await self._one(
            select(AgentRightTable.__table__).where(
                AgentRightTable.repository == repository, AgentRightTable.permission == permission.value
            )
        )
        if row is None:
            self.logger.debug("No right %s saved.", permission.value)
            return None
        return self._to_right(row)

    async def list_rights(self, repository: str) -> List[DevOpsAgentRight]:
        """List the right in force of each permission of one repository.

        Args:
            repository (str): The repository, as ``owner/name``.

        Returns:
            List[DevOpsAgentRight]: The rights, sorted by permission value, empty when there are none.

        Notes:
            - Rows of one parent: the rights of one repository, at most one per permission.
        """
        self.logger.info("Start listing the rights of an agent repository.")
        rows = await self._all(
            select(AgentRightTable.__table__)
            .where(AgentRightTable.repository == repository)
            .order_by(AgentRightTable.permission)
        )
        self.logger.debug("Found %d rights.", len(rows))
        return [self._to_right(row) for row in rows]

    async def list_request_numbers(self, offset: int, limit: int) -> List[int]:
        """List the request numbers by the start of their last run, the latest first.

        Args:
            offset (int): The number of requests to skip.
            limit (int): The most requests to give.

        Returns:
            List[int]: The request numbers of the page.
        """
        self.logger.info("Start listing the request numbers from %d, at most %d.", offset, limit)
        rows = await self._all(
            select(AgentRunRequestTable.request_number)
            .order_by(AgentRunRequestTable.last_started_at.desc(), AgentRunRequestTable.request_number.desc())
            .offset(offset)
            .limit(limit)
        )
        return [int(row["request_number"]) for row in rows]

    async def read_request_count(self) -> int:
        """Count the requests that have a run.

        Returns:
            int: The number of requests.
        """
        self.logger.info("Start counting the requests with a run.")
        row = await self._one(select(func.count().label("total")).select_from(AgentRunRequestTable))
        return int(row["total"]) if row is not None else 0

    async def list_costs(self, requests: List[int], eur_per_usd: Decimal) -> List[RunCost]:
        """List the cost of each run of some requests, in recorded order.

        Args:
            requests (List[int]): The request numbers.
            eur_per_usd (Decimal): The euros for one US dollar.

        Returns:
            List[RunCost]: The costs, each rounded to two decimals, half up.

        Notes:
            - Rows of the keys given: the runs of the requests given.
        """
        self.logger.info("Start listing the costs of %d requests.", len(requests))
        rows = await self._all(
            select(
                AgentRunTable.run_id,
                AgentRunTable.request_number,
                AgentRunTable.workflow,
                self._cost_eur(eur_per_usd).label("cost_eur"),
                AgentRunTable.turns,
            )
            .where(AgentRunTable.request_number.in_(requests))
            .order_by(AgentRunTable.recorded_at, AgentRunTable.run_id)
        )
        self.logger.debug("Found %d run costs.", len(rows))
        return [
            RunCost(
                run_id=RecordId(value=row["run_id"]),
                request_id=row["request_number"],
                kind=row["workflow"],
                cost_eur=row["cost_eur"],
                turns=row["turns"],
            )
            for row in rows
        ]

    async def read_cost_total(self, request: int, eur_per_usd: Decimal) -> Decimal:
        """Add the rounded costs of the runs of one request.

        Args:
            request (int): The request number.
            eur_per_usd (Decimal): The euros for one US dollar.

        Returns:
            Decimal: The sum of the runs, each rounded to two decimals, ``0.00`` without a run.
        """
        self.logger.info("Start reading the cost total of the request %d.", request)
        row = await self._one(
            select(func.sum(self._cost_eur(eur_per_usd)).label("total")).where(AgentRunTable.request_number == request)
        )
        total = row["total"] if row is not None else None
        return Decimal(total if total is not None else 0).quantize(self.COST_PLACES)

    async def list_quality_totals(self, period_from: datetime, period_to: datetime) -> List[QualityTotals]:
        """Count the runs and the cases of a period, for the whole period then for each kind.

        Args:
            period_from (datetime): The start of the period, included.
            period_to (datetime): The end of the period, excluded.

        Returns:
            List[QualityTotals]: The whole period first, with no kind, then each kind by name.

        Notes:
            - Aggregated rows: one row for the whole period and one per kind of work or workflow.
            - A run is counted under its work kind, else its workflow.
            - One case is one repository and request, read in order of start: the first run that states a fact gives
              it, and a request without a request time is left out of the cases.
            - The rejected candidates are known when a run states whether its first candidate passed or rejected one.
        """
        self.logger.info("Start listing the quality totals of a period.")
        rows = await self._all(self._quality_query(period_from, period_to))
        self.logger.debug("Found %d quality totals.", len(rows))
        return [self._to_totals(row) for row in rows]
