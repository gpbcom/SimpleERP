from __future__ import annotations

from typing import List

import pytest

from erp_devops.service.agent.kpi_calculator import KpiCalculator
from erp_models.records.agent.evaluation_case.evaluation_case import EvaluationCase
from erp_models.schema.responses.agent.quality_report.enums import KpiName
from tests.service.agent.quality.helpers import a_case, figure_of, hours_after_request


class TestKpiCalculator:
    def test_there_is_one_figure_per_kpi_in_the_order_of_the_enum(self, calculator: KpiCalculator) -> None:
        figures = calculator.figures([a_case()])
        assert [figure.name for figure in figures] == list(KpiName)

    @pytest.mark.parametrize("name", list(KpiName))
    def test_no_case_gives_no_value_and_not_enough_for_every_kpi(
        self, calculator: KpiCalculator, name: KpiName
    ) -> None:
        figure = figure_of(calculator.figures([]), name)
        assert figure.value is None
        assert figure.sample_size == 0
        assert figure.enough is False

    def test_71_tickets_of_100_approved_first_time_give_71_percent(self, calculator: KpiCalculator) -> None:
        cases = [a_case(request_id=index, approved_first_time=index <= 71) for index in range(1, 101)]
        figure = figure_of(calculator.figures(cases), KpiName.APPROVAL_RATE)
        assert figure.value == pytest.approx(71)
        assert figure.unit == "percent"
        assert figure.sample_size == 100
        assert figure.enough is True

    def test_a_case_without_the_approval_fact_is_left_out_of_that_sample_only(self, calculator: KpiCalculator) -> None:
        cases = [a_case(request_id=index, approved_first_time=index <= 3) for index in range(1, 5)]
        cases += [a_case(request_id=index, released_at=hours_after_request(10)) for index in range(5, 11)]
        figures = calculator.figures(cases)
        approval = figure_of(figures, KpiName.APPROVAL_RATE)
        assert approval.value == pytest.approx(75)
        assert approval.sample_size == 4
        assert figure_of(figures, KpiName.TIME_TO_SHIP).sample_size == 6

    @pytest.mark.parametrize(
        ("hours", "median"),
        [([1.0, 3.0, 10.0], 3.0), ([2.0, 4.0], 3.0), ([5.0], 5.0), ([10.0, 1.0, 1.0, 100.0, 1.0], 1.0)],
    )
    def test_the_time_to_triage_is_the_median_in_hours(
        self, calculator: KpiCalculator, hours: List[float], median: float
    ) -> None:
        cases = [
            a_case(request_id=index, user_ticket_at=hours_after_request(value)) for index, value in enumerate(hours, 1)
        ]
        figure = figure_of(calculator.figures(cases), KpiName.TIME_TO_TRIAGE)
        assert figure.value == pytest.approx(median)
        assert figure.unit == "hours"
        assert figure.sample_size == len(hours)

    def test_a_request_not_yet_shipped_is_left_out_of_the_time_to_ship(self, calculator: KpiCalculator) -> None:
        cases = [
            a_case(request_id=1, released_at=hours_after_request(24)),
            a_case(request_id=2, released_at=hours_after_request(72)),
            a_case(request_id=3, released_at=hours_after_request(48)),
            a_case(request_id=4),
        ]
        figure = figure_of(calculator.figures(cases), KpiName.TIME_TO_SHIP)
        assert figure.value == pytest.approx(48)
        assert figure.unit == "hours"
        assert figure.sample_size == 3

    def test_the_repair_cycles_are_the_mean_of_the_rejected_candidates_per_ticket(
        self, calculator: KpiCalculator
    ) -> None:
        cases = [a_case(request_id=index, candidate_commits_rejected=value) for index, value in enumerate([0, 2, 4], 1)]
        cases.append(a_case(request_id=4))
        figure = figure_of(calculator.figures(cases), KpiName.REPAIR_CYCLES)
        assert figure.value == pytest.approx(2.0)
        assert figure.unit == "cycles_per_ticket"
        assert figure.sample_size == 3

    def test_the_first_pass_verification_is_the_share_of_first_candidates_that_pass(
        self, calculator: KpiCalculator
    ) -> None:
        cases = [a_case(request_id=index, first_candidate_passed=index <= 3) for index in range(1, 9)]
        cases.append(a_case(request_id=9))
        figure = figure_of(calculator.figures(cases), KpiName.FIRST_PASS_VERIFICATION)
        assert figure.value == pytest.approx(37.5)
        assert figure.unit == "percent"
        assert figure.sample_size == 8

    def test_the_spec_check_pass_rate_is_the_checks_passed_over_the_checks_run(self, calculator: KpiCalculator) -> None:
        cases = [
            a_case(request_id=1, spec_checks_run=5, spec_checks_passed=4),
            a_case(request_id=2, spec_checks_run=5, spec_checks_passed=4),
            a_case(request_id=3),
        ]
        figure = figure_of(calculator.figures(cases), KpiName.SPEC_CHECK_PASS_RATE)
        assert figure.value == pytest.approx(80)
        assert figure.unit == "percent"

    def test_without_any_spec_check_the_pass_rate_has_no_value(self, calculator: KpiCalculator) -> None:
        cases = [a_case(request_id=1), a_case(request_id=2)]
        figure = figure_of(calculator.figures(cases), KpiName.SPEC_CHECK_PASS_RATE)
        assert figure.value is None
        assert figure.enough is False

    def test_the_rework_is_the_revision_runs_per_request(self, calculator: KpiCalculator) -> None:
        cases = [a_case(request_id=index, revision_runs=value) for index, value in enumerate([0, 1, 2, 5], 1)]
        figure = figure_of(calculator.figures(cases), KpiName.REWORK)
        assert figure.value == pytest.approx(2.0)
        assert figure.sample_size == 4

    def test_a_sample_below_the_minimum_runs_is_not_enough(self, calculator: KpiCalculator) -> None:
        cases = [a_case(request_id=index, approved_first_time=True) for index in range(1, 4)]
        figure = figure_of(calculator.figures(cases), KpiName.APPROVAL_RATE)
        assert figure.value == pytest.approx(100)
        assert figure.enough is False

    def test_a_single_refused_ticket_gives_zero_percent(self, calculator: KpiCalculator) -> None:
        cases: List[EvaluationCase] = [a_case(request_id=1, approved_first_time=False)]
        assert figure_of(calculator.figures(cases), KpiName.APPROVAL_RATE).value == pytest.approx(0)
