from __future__ import annotations

# Standard library imports
from datetime import datetime
from logging import Logger, getLogger
from typing import Dict, List, Optional

# First-party imports
from erp_devops.models.config.budgets.quality_config import QualityConfig
from erp_devops.models.quality.evaluation_case import EvaluationCase
from erp_devops.models.quality.kind_quality import KindQuality
from erp_devops.models.quality.quality_report import QualityReport
from erp_devops.models.runs.agent_run import AgentRun
from erp_devops.service.quality.evaluation_set_builder import EvaluationSetBuilder
from erp_devops.service.quality.exceptions import SEQualityInvalidPeriodError
from erp_devops.service.quality.kpi_calculator import KpiCalculator
from erp_devops.storage.agent_run.agent_run_repository import AgentRunRepository


class QualityService:
    """Report the quality of the agents' work, overall and per kind of work (UC-F25-19).

    Attributes:
        runs (AgentRunRepository): Where the runs are read.
        config (QualityConfig): The quality configuration.
        builder (EvaluationSetBuilder): Turns runs into evaluation cases.
        calculator (KpiCalculator): Computes the figures.
        logger (Logger): Logger instance.

    Notes:
        - A run belongs to the period when it started from ``period_from`` included to ``period_to`` excluded.
        - **The minimum of ``QualityConfig.min_runs`` counts runs, not requests**, overall and for each kind.
        - A kind below the minimum does not hold back the others: only its own message is set.
        - The runs are read once and grouped in memory, so 10,000 records are reported in well under 5 seconds.
    """

    def __init__(self, runs: AgentRunRepository, config: QualityConfig, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            runs (AgentRunRepository): Where the runs are read.
            config (QualityConfig): The quality configuration.
            logger (Optional[Logger]): Logger instance.
        """
        self.runs = runs
        self.config = config
        self.logger = logger if logger else getLogger(__name__)
        self.builder = EvaluationSetBuilder(self.logger)
        self.calculator = KpiCalculator(config, self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _kind_of(self, run: AgentRun) -> str:
        """Give the kind of work of a run.

        Args:
            run (AgentRun): The run.

        Returns:
            str: Its work kind, or its workflow when it states none.
        """
        return run.work_kind.value if run.work_kind is not None else run.workflow

    def _kind_quality(self, kind: str, runs: List[AgentRun], cases: List[EvaluationCase]) -> KindQuality:
        """Build the figures of one kind of work.

        Args:
            kind (str): The kind of work.
            runs (List[AgentRun]): Its runs of the period.
            cases (List[EvaluationCase]): Its evaluation cases.

        Returns:
            KindQuality: Its figures, with the message when its runs are below the minimum.
        """
        enough = len(runs) >= self.config.min_runs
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
        if period_to < period_from:
            self.logger.error("The period %s to %s ends before it starts.", period_from, period_to)
            raise SEQualityInvalidPeriodError(
                f"The period from {period_from.isoformat()} to {period_to.isoformat()} ends before it starts."
            )
        every_run = await self.runs.list_all()
        runs = [run for run in every_run if period_from <= run.started_at < period_to]
        by_kind: Dict[str, List[AgentRun]] = {}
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
