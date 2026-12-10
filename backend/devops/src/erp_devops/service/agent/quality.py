from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

# First-party imports
from erp_devops.service.agent.evaluation_set_builder import EvaluationSetBuilder
from erp_devops.service.agent.exceptions import SEQualityInvalidPeriodError
from erp_devops.service.agent.kpi_calculator import KpiCalculator
from erp_devops.service.bases.base import BaseService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.configuration.platform.store import StoreConfig
from erp_models.paging.list_page import ListPage
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.evaluation_case import EvaluationCase
from erp_models.schema.responses.agent.quality.kind import KindQuality
from erp_models.schema.responses.agent.quality.report import QualityReport


class QualityService(BaseService[QualityReport, None, NoPayload, NoPayload, NoPayload]):
    """Report the quality of the agents' work, overall and per kind of work (UC-F25-19).

    Attributes:
        config (QualityConfig): The quality configuration.
        store (StoreConfig): Where the runs and the rights are stored.
        devops_agent_repository (DevOpsAgentRepository): Where the runs are read.
        builder (EvaluationSetBuilder): Turns runs into evaluation cases.
        calculator (KpiCalculator): Computes the figures.
        logger (Logger): Logger instance.

    Notes:
        - ``report`` is the one command, so ``create``, ``get``, ``update``, ``delete`` and ``list`` raise
          ``SEOperationNotSupportedError``.
        - A run belongs to the period when it started from ``period_from`` included to ``period_to`` excluded.
        - **The minimum of ``QualityConfig.min_runs`` counts runs, not requests**, overall and for each kind.
        - A kind below the minimum does not hold back the others: only its own message is set.
        - The runs are read once and grouped in memory, so 10,000 records are reported in well under 5 seconds.
    """

    def __init__(
        self,
        config: QualityConfig,
        store: StoreConfig,
        devops_agent_repository: Optional[DevOpsAgentRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            config (QualityConfig): The quality configuration.
            store (StoreConfig): Where the runs and the rights are stored.
            devops_agent_repository (Optional[DevOpsAgentRepository]): Where the runs are read. By default, one on the
                runs and rights files of the store.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.store = store
        self.devops_agent_repository = (
            devops_agent_repository
            if devops_agent_repository
            else DevOpsAgentRepository(Path(store.runs_path), Path(store.rights_path))
        )
        self.logger = logger if logger else getLogger(__name__)
        self.builder = EvaluationSetBuilder()
        self.calculator = KpiCalculator(config)

    ############################
    # Internal Helpers Methods #
    ############################

    def _kind_of(self, run: DevOpsAgentRun) -> str:
        """Give the kind of work of a run.

        Args:
            run (DevOpsAgentRun): The run.

        Returns:
            str: Its work kind, or its workflow when it states none.
        """
        return run.work_kind.value if run.work_kind is not None else run.workflow

    def _kind_quality(self, kind: str, runs: List[DevOpsAgentRun], cases: List[EvaluationCase]) -> KindQuality:
        """Build the figures of one kind of work.

        Args:
            kind (str): The kind of work.
            runs (List[DevOpsAgentRun]): Its runs of the period.
            cases (List[EvaluationCase]): Its evaluation cases.

        Returns:
            KindQuality: Its figures, with the message when its runs are below the minimum.
        """
        enough = len(runs) >= self.config.min_runs
        self.logger.debug("Kind %s has %d runs and is enough: %s.", kind, len(runs), enough)
        return KindQuality(
            kind=kind,
            run_count=len(runs),
            figures=self.calculator.figures(cases),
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
        every_run = await self.devops_agent_repository.list(None)
        runs = [run for run in every_run if period_from <= run.started_at < period_to]
        by_kind: Dict[str, List[DevOpsAgentRun]] = {}
        for run in runs:
            by_kind.setdefault(self._kind_of(run), []).append(run)
        cases = self.builder.build(runs)
        cases_by_kind: Dict[str, List[EvaluationCase]] = {}
        for case in cases:
            cases_by_kind.setdefault(case.kind, []).append(case)
        per_kind = [self._kind_quality(kind, by_kind[kind], cases_by_kind.get(kind, [])) for kind in sorted(by_kind)]
        enough = len(runs) >= self.config.min_runs
        report = QualityReport(
            period_from=period_from,
            period_to=period_to,
            overall=self.calculator.figures(cases),
            per_kind=per_kind,
            enough=enough,
            message=None if enough else QualityReport.NOT_ENOUGH_MESSAGE,
        )
        self.logger.info("Reported the quality of %d runs in %d cases.", len(runs), len(cases))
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
