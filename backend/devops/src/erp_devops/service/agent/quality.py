from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.service.agent.exceptions import SEQualityInvalidPeriodError
from erp_devops.service.agent.kpi_calculator import KpiCalculator
from erp_devops.service.bases.base import BaseService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.paging.list_page import ListPage
from erp_models.records.agent.quality_totals import QualityTotals
from erp_models.schema.responses.agent.quality.kind import KindQuality
from erp_models.schema.responses.agent.quality.report import QualityReport


class QualityService(BaseService[QualityReport, None, NoPayload, NoPayload, NoPayload]):
    """Report the quality of the agents' work, overall and per kind of work (UC-F25-19).

    Attributes:
        config (QualityConfig): The quality configuration.
        database (Database): The database the runs are stored in.
        devops_agent_repository (DevOpsAgentRepository): Where the runs are read.
        calculator (KpiCalculator): Computes the figures.
        logger (Logger): Logger instance.

    Notes:
        - ``report`` is the one command, so ``create``, ``get``, ``update``, ``delete`` and ``list`` raise
          ``SEOperationNotSupportedError``.
        - A run belongs to the period when it started from ``period_from`` included to ``period_to`` excluded.
        - **The minimum of ``QualityConfig.min_runs`` counts runs, not requests**, overall and for each kind.
        - A kind below the minimum does not hold back the others: only its own message is set.
        - The database counts and sums the runs and the cases, so no run is read to report: 10,000 records are
          reported in well under 5 seconds.
    """

    def __init__(
        self,
        config: QualityConfig,
        database: Database,
        devops_agent_repository: Optional[DevOpsAgentRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            config (QualityConfig): The quality configuration.
            database (Database): The database the runs are stored in.
            devops_agent_repository (Optional[DevOpsAgentRepository]): Where the runs are read. By default, one on the
                runs and rights files of the store.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.database = database
        self.devops_agent_repository = (
            devops_agent_repository if devops_agent_repository else DevOpsAgentRepository(database)
        )
        self.logger = logger if logger else getLogger(__name__)
        self.calculator = KpiCalculator(config)

    ############################
    # Internal Helpers Methods #
    ############################

    def _kind_quality(self, totals: QualityTotals) -> KindQuality:
        """Build the figures of one kind of work.

        Args:
            totals (QualityTotals): Its totals of the period.

        Returns:
            KindQuality: Its figures, with the message when its runs are below the minimum.
        """
        enough = totals.run_count >= self.config.min_runs
        self.logger.debug("Kind %s has %d runs and is enough: %s.", totals.kind, totals.run_count, enough)
        return KindQuality(
            kind=str(totals.kind),
            run_count=totals.run_count,
            figures=self.calculator.figures(totals),
            message=None if enough else QualityReport.NOT_ENOUGH_MESSAGE,
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def report(self, period_from: datetime, period_to: datetime) -> QualityReport:
        """Build the quality report of a period.

        Args:
            period_from (datetime): The start of the period, included.
            period_to (datetime): The end of the period, excluded.

        Returns:
            QualityReport: The figures overall and per kind, and ``enough`` with its message.

        Raises:
            SEQualityInvalidPeriodError: If the period ends before it starts.
        """
        self.logger.info("Start reporting the quality from %s to %s.", period_from, period_to)
        if period_to < period_from:
            self.logger.error("The period %s to %s ends before it starts.", period_from, period_to)
            raise SEQualityInvalidPeriodError(
                f"The period from {period_from.isoformat()} to {period_to.isoformat()} ends before it starts."
            )
        totals = await self.devops_agent_repository.list(
            record=AgentRecord.QUALITY_TOTALS, period_from=period_from, period_to=period_to
        )
        overall = totals[0] if totals else QualityTotals()
        per_kind = [self._kind_quality(kind_totals) for kind_totals in totals[1:]]
        enough = overall.run_count >= self.config.min_runs
        report = QualityReport(
            period_from=period_from,
            period_to=period_to,
            overall=self.calculator.figures(overall),
            per_kind=per_kind,
            enough=enough,
            message=None if enough else QualityReport.NOT_ENOUGH_MESSAGE,
        )
        self.logger.info("Reported the quality of %d runs in %d cases.", overall.run_count, overall.case_count)
        return report

    async def create(self, payload: NoPayload) -> QualityReport:
        """Refuse the operation ``create``.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            QualityReport: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation create.")
        raise self._unsupported("create")

    async def get(self, key: None) -> Optional[QualityReport]:
        """Refuse the operation ``get``: a report is built by ``report`` for a period.

        Args:
            key (None): Unused.

        Returns:
            Optional[QualityReport]: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation get.")
        raise self._unsupported("get")

    async def update(self, key: None, change: NoPayload) -> QualityReport:
        """Refuse the operation ``update``.

        Args:
            key (None): Unused.
            change (NoPayload): Nothing.

        Returns:
            QualityReport: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation update.")
        raise self._unsupported("update")

    async def delete(self, key: None) -> None:
        """Refuse the operation ``delete``.

        Args:
            key (None): Unused.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation delete.")
        raise self._unsupported("delete")

    async def list(self, query: NoPayload) -> ListPage:
        """Refuse the operation ``list``.

        Args:
            query (NoPayload): Nothing.

        Returns:
            ListPage: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the operation list.")
        raise self._unsupported("list")
