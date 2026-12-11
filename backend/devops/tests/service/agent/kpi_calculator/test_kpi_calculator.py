from __future__ import annotations

import pytest

from erp_devops.service.agent.kpi_calculator import KpiCalculator
from erp_models.schema.responses.agent.quality.enums import KpiName
from tests.service.agent.kpi_calculator.helpers import a_totals
from tests.service.agent.quality.helpers import figure_of


class TestKpiCalculator:
    """The tests of how the KPI calculator turns the totals of a period into figures."""

    def test_there_is_one_figure_per_kpi_in_the_order_of_the_enum(self, calculator: KpiCalculator) -> None:
        """Check that the calculator returns one figure per KPI, in the order of ``KpiName``.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        figures = calculator.figures(a_totals(run_count=1, case_count=1))
        assert [figure.name for figure in figures] == list(KpiName)

    @pytest.mark.parametrize("name", list(KpiName))
    def test_no_case_gives_no_value_and_not_enough_for_every_kpi(
        self, calculator: KpiCalculator, name: KpiName
    ) -> None:
        """Check that totals with no request give every KPI no value, a sample of zero and not enough data.

        Args:
            calculator (KpiCalculator): The calculator under test.
            name (KpiName): The KPI to check.
        """
        figure = figure_of(calculator.figures(a_totals()), name)
        assert figure.value is None
        assert figure.sample_size == 0
        assert figure.enough is False

    def test_71_tickets_of_100_approved_first_time_give_71_percent(self, calculator: KpiCalculator) -> None:
        """Check that 71 approvals in 100 requests give an approval rate of 71 percent over a sample of 100.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(run_count=100, case_count=100, approval_known=100, approval_yes=71)
        figure = figure_of(calculator.figures(totals), KpiName.APPROVAL_RATE)
        assert figure.value == pytest.approx(71)
        assert figure.unit == "percent"
        assert figure.sample_size == 100
        assert figure.enough is True

    def test_a_case_without_the_approval_fact_is_left_out_of_that_sample_only(self, calculator: KpiCalculator) -> None:
        """Check that requests with no approval fact leave the approval sample only, and not the time to ship sample.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(case_count=10, approval_known=4, approval_yes=3, ship_known=6, ship_median_h=10.0)
        figures = calculator.figures(totals)
        approval = figure_of(figures, KpiName.APPROVAL_RATE)
        assert approval.value == pytest.approx(75)
        assert approval.sample_size == 4
        assert figure_of(figures, KpiName.TIME_TO_SHIP).sample_size == 6

    @pytest.mark.parametrize(("known", "median"), [(3, 3.0), (2, 3.0), (1, 5.0), (5, 1.0)])
    def test_the_time_to_triage_is_the_median_in_hours(
        self, calculator: KpiCalculator, known: int, median: float
    ) -> None:
        """Check that the time to triage is the median given, in hours, over the requests whose time is known.

        Args:
            calculator (KpiCalculator): The calculator under test.
            known (int): The requests whose time to triage is known.
            median (float): The median time in hours.
        """
        totals = a_totals(case_count=known, triage_known=known, triage_median_h=median)
        figure = figure_of(calculator.figures(totals), KpiName.TIME_TO_TRIAGE)
        assert figure.value == pytest.approx(median)
        assert figure.unit == "hours"
        assert figure.sample_size == known

    def test_a_request_not_yet_shipped_is_left_out_of_the_time_to_ship(self, calculator: KpiCalculator) -> None:
        """Check that the time to ship is the median over the shipped requests only.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(case_count=4, ship_known=3, ship_median_h=48.0)
        figure = figure_of(calculator.figures(totals), KpiName.TIME_TO_SHIP)
        assert figure.value == pytest.approx(48)
        assert figure.unit == "hours"
        assert figure.sample_size == 3

    def test_the_repair_cycles_are_the_mean_of_the_rejected_candidates_per_ticket(
        self, calculator: KpiCalculator
    ) -> None:
        """Check that the repair cycles are the rejected candidates divided by the requests that report them.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(case_count=4, rejected_known=3, rejected_sum=6)
        figure = figure_of(calculator.figures(totals), KpiName.REPAIR_CYCLES)
        assert figure.value == pytest.approx(2.0)
        assert figure.unit == "cycles_per_ticket"
        assert figure.sample_size == 3

    def test_the_first_pass_verification_is_the_share_of_first_candidates_that_pass(
        self, calculator: KpiCalculator
    ) -> None:
        """Check that the first-pass verification is the share of first candidates that passed, 3 in 8 being 37.5.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(case_count=9, first_known=8, first_yes=3)
        figure = figure_of(calculator.figures(totals), KpiName.FIRST_PASS_VERIFICATION)
        assert figure.value == pytest.approx(37.5)
        assert figure.unit == "percent"
        assert figure.sample_size == 8

    def test_the_spec_check_pass_rate_is_the_checks_passed_over_the_checks_run(self, calculator: KpiCalculator) -> None:
        """Check that the spec check pass rate is the checks passed over the checks run, over the requests with checks.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(case_count=3, checks_cases=2, checks_run=10, checks_passed=8)
        figure = figure_of(calculator.figures(totals), KpiName.SPEC_CHECK_PASS_RATE)
        assert figure.value == pytest.approx(80)
        assert figure.unit == "percent"
        assert figure.sample_size == 2

    def test_without_any_spec_check_the_pass_rate_has_no_value(self, calculator: KpiCalculator) -> None:
        """Check that the spec check pass rate has no value and is not enough when no check was run.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        figure = figure_of(calculator.figures(a_totals(case_count=2)), KpiName.SPEC_CHECK_PASS_RATE)
        assert figure.value is None
        assert figure.enough is False

    def test_the_rework_is_the_revision_runs_per_request(self, calculator: KpiCalculator) -> None:
        """Check that the rework is the revision runs divided by the requests, 8 over 4 giving 2.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(run_count=12, case_count=4, revision_runs=8)
        figure = figure_of(calculator.figures(totals), KpiName.REWORK)
        assert figure.value == pytest.approx(2.0)
        assert figure.unit == "cycles_per_ticket"
        assert figure.sample_size == 4

    def test_a_sample_below_the_minimum_runs_is_not_enough(self, calculator: KpiCalculator) -> None:
        """Check that a figure over fewer runs than the minimum keeps its value but is marked as not enough.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(case_count=3, approval_known=3, approval_yes=3)
        figure = figure_of(calculator.figures(totals), KpiName.APPROVAL_RATE)
        assert figure.value == pytest.approx(100)
        assert figure.enough is False

    def test_a_single_refused_ticket_gives_zero_percent(self, calculator: KpiCalculator) -> None:
        """Check that one request that was not approved gives an approval rate of zero percent.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        totals = a_totals(case_count=1, approval_known=1, approval_yes=0)
        assert figure_of(calculator.figures(totals), KpiName.APPROVAL_RATE).value == pytest.approx(0)

    def test_the_totals_of_one_kind_give_the_same_figures_as_the_whole_period(self, calculator: KpiCalculator) -> None:
        """Check that totals of one kind give the same figures as the same totals of the whole period.

        Args:
            calculator (KpiCalculator): The calculator under test.
        """
        whole = a_totals(case_count=10, approval_known=10, approval_yes=5)
        kind = a_totals(kind="bug", case_count=10, approval_known=10, approval_yes=5)
        assert calculator.figures(kind) == calculator.figures(whole)
