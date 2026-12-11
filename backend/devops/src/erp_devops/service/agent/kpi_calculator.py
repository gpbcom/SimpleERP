from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.records.agent.quality_totals import QualityTotals
from erp_models.schema.responses.agent.quality.enums import KpiName
from erp_models.schema.responses.agent.quality.kpi_figure import KpiFigure


class KpiCalculator:
    """Compute the quality figures of the agents' work from the totals of the database (UC-F25-19, BR-F25-16).

    Attributes:
        SECONDS_PER_HOUR (float): The seconds in one hour.
        PERCENT (float): The factor of a percentage.
        config (QualityConfig): The minimum runs a figure needs.
        logger (Logger): Logger instance.

    Notes:
        - The database sums the cases and takes the medians: this class only divides them.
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

    def _share(self, known: int, yes: int) -> Tuple[Optional[float], int]:
        """Give the percentage of true flags.

        Args:
            known (int): The cases that carry the fact.
            yes (int): The cases whose flag is true.

        Returns:
            Tuple[Optional[float], int]: The percentage, or ``None`` when empty, and the sample size.
        """
        if known == 0:
            self.logger.debug("No flag to share.")
            return None, 0
        return self.PERCENT * yes / known, known

    def _mean(self, total: int, known: int) -> Tuple[Optional[float], int]:
        """Give the mean of counts.

        Args:
            total (int): The sum of the counts.
            known (int): The cases that carry the fact.

        Returns:
            Tuple[Optional[float], int]: The mean, or ``None`` when empty, and the sample size.
        """
        return (total / known if known > 0 else None), known

    def _median(self, median_h: Optional[float], known: int) -> Tuple[Optional[float], int]:
        """Give the median of durations.

        Args:
            median_h (Optional[float]): The median in hours, taken by the database.
            known (int): The cases that carry the fact.

        Returns:
            Tuple[Optional[float], int]: The median, or ``None`` when empty, and the sample size.
        """
        if known == 0 or median_h is None:
            self.logger.debug("No duration to take the median of.")
            return None, known
        return float(median_h), known

    def _spec_checks(self, totals: QualityTotals) -> Tuple[Optional[float], int]:
        """Give the spec check pass rate.

        Args:
            totals (QualityTotals): The totals.

        Returns:
            Tuple[Optional[float], int]: The percentage, or ``None`` when no check ran, and the cases that ran any.
        """
        if totals.checks_run == 0:
            self.logger.debug("No spec check ran on %d cases.", totals.case_count)
            return None, 0
        return self.PERCENT * totals.checks_passed / totals.checks_run, totals.checks_cases

    ############################
    # Publicly Exposed Methods #
    ############################

    def figures(self, totals: QualityTotals) -> List[KpiFigure]:
        """Compute every figure, in the order of ``KpiName``.

        Args:
            totals (QualityTotals): The totals of the evaluation cases.

        Returns:
            List[KpiFigure]: One figure per key figure.
        """
        result = [
            self._figure(KpiName.APPROVAL_RATE, "percent", self._share(totals.approval_known, totals.approval_yes)),
            self._figure(KpiName.TIME_TO_TRIAGE, "hours", self._median(totals.triage_median_h, totals.triage_known)),
            self._figure(KpiName.TIME_TO_SHIP, "hours", self._median(totals.ship_median_h, totals.ship_known)),
            self._figure(
                KpiName.REPAIR_CYCLES, "cycles_per_ticket", self._mean(totals.rejected_sum, totals.rejected_known)
            ),
            self._figure(KpiName.FIRST_PASS_VERIFICATION, "percent", self._share(totals.first_known, totals.first_yes)),
            self._figure(KpiName.SPEC_CHECK_PASS_RATE, "percent", self._spec_checks(totals)),
            self._figure(KpiName.REWORK, "cycles_per_ticket", self._mean(totals.revision_runs, totals.case_count)),
        ]
        self.logger.debug("Computed %d figures on %d cases.", len(result), totals.case_count)
        return result
