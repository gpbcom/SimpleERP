from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from statistics import fmean, median
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_models.configuration.agent.quality_config.quality_config import QualityConfig
from erp_models.records.agent.evaluation_case.evaluation_case import EvaluationCase
from erp_models.schema.responses.agent.kpi_figure.kpi_figure import KpiFigure
from erp_models.schema.responses.agent.quality_report.enums import KpiName


class KpiCalculator:
    """Compute the quality figures of the agents' work from evaluation cases (UC-F25-19, BR-F25-16).

    Attributes:
        SECONDS_PER_HOUR (float): The seconds in one hour.
        PERCENT (float): The factor of a percentage.
        config (QualityConfig): The minimum runs a figure needs.
        logger (Logger): Logger instance.

    Notes:
        - Each figure is computed on the cases that carry its fact only, and its sample size is their number.
        - The times to triage and to ship are medians, in hours. The repair cycles and the rework are means.
        - The spec check pass rate is the checks passed over the checks run, on the cases that ran any.
        - **A figure is ``enough`` only when its sample reaches ``QualityConfig.min_runs``.**
    """

    SECONDS_PER_HOUR: ClassVar[float] = 3600.0
    PERCENT: ClassVar[float] = 100.0

    def __init__(self, config: QualityConfig, logger: Optional[Logger] = None) -> None:
        """Initialise the calculator.

        Args:
            config (QualityConfig): The quality configuration.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _figure(self, name: KpiName, unit: str, measure: Tuple[Optional[float], int]) -> KpiFigure:
        """Wrap one measure in its figure.

        Args:
            name (KpiName): Which figure it is.
            unit (str): Its unit.
            measure (Tuple[Optional[float], int]): The value, or ``None`` with an empty sample, and the sample size.

        Returns:
            KpiFigure: The figure, ``enough`` when the sample reaches the minimum runs.
        """
        value, sample_size = measure
        enough = value is not None and sample_size >= self.config.min_runs
        self.logger.debug("Figure %s has %d samples and is enough: %s.", name, sample_size, enough)
        return KpiFigure(name=name, value=value, unit=unit, sample_size=sample_size, enough=enough)

    def _share(self, flags: List[bool]) -> Tuple[Optional[float], int]:
        """Give the percentage of true flags.

        Args:
            flags (List[bool]): The flags of the cases that carry the fact.

        Returns:
            Tuple[Optional[float], int]: The percentage, or ``None`` when empty, and the sample size.
        """
        if not flags:
            self.logger.debug("No flag to share.")
            return None, 0
        return self.PERCENT * sum(1 for flag in flags if flag) / len(flags), len(flags)

    def _mean(self, values: List[int]) -> Tuple[Optional[float], int]:
        """Give the mean of counts.

        Args:
            values (List[int]): The counts of the cases that carry the fact.

        Returns:
            Tuple[Optional[float], int]: The mean, or ``None`` when empty, and the sample size.
        """
        return (fmean(values) if values else None), len(values)

    def _median(self, values: List[float]) -> Tuple[Optional[float], int]:
        """Give the median of durations.

        Args:
            values (List[float]): The durations of the cases that carry the fact.

        Returns:
            Tuple[Optional[float], int]: The median, or ``None`` when empty, and the sample size.
        """
        return (float(median(values)) if values else None), len(values)

    def _hours(self, cases: List[EvaluationCase], triage: bool) -> List[float]:
        """Give the hours from the request to the user ticket or to the release.

        Args:
            cases (List[EvaluationCase]): The cases.
            triage (bool): True for the user ticket, False for the release.

        Returns:
            List[float]: The hours of the cases that carry the end date.
        """
        hours: List[float] = []
        for case in cases:
            end = case.user_ticket_at if triage else case.released_at
            if end is not None:
                hours.append((end - case.requested_at).total_seconds() / self.SECONDS_PER_HOUR)
        self.logger.debug("Measured %d hours on %d cases, for the triage: %s.", len(hours), len(cases), triage)
        return hours

    def _spec_checks(self, cases: List[EvaluationCase]) -> Tuple[Optional[float], int]:
        """Give the spec check pass rate.

        Args:
            cases (List[EvaluationCase]): The cases.

        Returns:
            Tuple[Optional[float], int]: The percentage, or ``None`` when no check ran, and the cases that ran any.
        """
        with_checks = [case for case in cases if case.spec_checks_run > 0]
        run = sum(case.spec_checks_run for case in with_checks)
        if run == 0:
            self.logger.debug("No spec check ran on %d cases.", len(cases))
            return None, 0
        return self.PERCENT * sum(case.spec_checks_passed for case in with_checks) / run, len(with_checks)

    ############################
    # Publicly Exposed Methods #
    ############################

    def figures(self, cases: List[EvaluationCase]) -> List[KpiFigure]:
        """Compute every figure, in the order of ``KpiName``.

        Args:
            cases (List[EvaluationCase]): The evaluation cases.

        Returns:
            List[KpiFigure]: One figure per key figure.
        """
        approval = [case.approved_first_time for case in cases if case.approved_first_time is not None]
        rejected = [case.candidate_commits_rejected for case in cases if case.candidate_commits_rejected is not None]
        first_pass = [case.first_candidate_passed for case in cases if case.first_candidate_passed is not None]
        result = [
            self._figure(KpiName.APPROVAL_RATE, "percent", self._share(approval)),
            self._figure(KpiName.TIME_TO_TRIAGE, "hours", self._median(self._hours(cases, True))),
            self._figure(KpiName.TIME_TO_SHIP, "hours", self._median(self._hours(cases, False))),
            self._figure(KpiName.REPAIR_CYCLES, "cycles_per_ticket", self._mean(rejected)),
            self._figure(KpiName.FIRST_PASS_VERIFICATION, "percent", self._share(first_pass)),
            self._figure(KpiName.SPEC_CHECK_PASS_RATE, "percent", self._spec_checks(cases)),
            self._figure(KpiName.REWORK, "cycles_per_ticket", self._mean([case.revision_runs for case in cases])),
        ]
        self.logger.debug("Computed %d figures on %d cases.", len(result), len(cases))
        return result
