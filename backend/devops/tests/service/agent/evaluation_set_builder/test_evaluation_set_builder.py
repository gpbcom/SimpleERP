from __future__ import annotations

from datetime import timedelta
from typing import List

from erp_devops.service.agent.evaluation_set_builder import EvaluationSetBuilder
from erp_models.records.agent.devops_agent_run.enums import WorkKind
from erp_models.records.agent.evaluation_case.evaluation_case import EvaluationCase
from tests.service.agent.quality.helpers import REQUESTED_AT, STARTED_AT, a_run, hours_after_request


class TestEvaluationSetBuilder:
    def case_of(self, cases: List[EvaluationCase], request_id: int) -> EvaluationCase:
        return next(case for case in cases if case.request_id == request_id)

    def test_no_run_gives_no_case(self, builder: EvaluationSetBuilder) -> None:
        assert builder.build([]) == []

    def test_the_runs_of_one_request_give_one_case(self, builder: EvaluationSetBuilder) -> None:
        runs = [a_run("run-1", 7), a_run("run-2", 7), a_run("run-3", 8), a_run("run-4", 9), a_run("run-5", 9)]
        cases = builder.build(runs)
        assert sorted(case.request_id for case in cases) == [7, 8, 9]

    def test_a_case_carries_the_times_and_the_kind_of_its_request(self, builder: EvaluationSetBuilder) -> None:
        run = a_run(
            "run-1",
            7,
            work_kind=WorkKind.FEATURE,
            user_ticket_at=hours_after_request(6),
            released_at=hours_after_request(72),
        )
        case = self.case_of(builder.build([run]), 7)
        assert case.kind == "feature"
        assert case.requested_at == REQUESTED_AT
        assert case.user_ticket_at == hours_after_request(6)
        assert case.released_at == hours_after_request(72)

    def test_a_request_not_yet_shipped_has_no_release_time(self, builder: EvaluationSetBuilder) -> None:
        case = self.case_of(builder.build([a_run("run-1", 7)]), 7)
        assert case.released_at is None
        assert case.user_ticket_at is None

    def test_a_fact_held_by_one_run_of_the_request_reaches_its_case(self, builder: EvaluationSetBuilder) -> None:
        runs = [
            a_run("run-1", 7, started_at=STARTED_AT),
            a_run(
                "run-2",
                7,
                started_at=STARTED_AT + timedelta(hours=1),
                approved_first_time=True,
                first_candidate_passed=False,
                released_at=hours_after_request(48),
            ),
        ]
        case = self.case_of(builder.build(runs), 7)
        assert case.approved_first_time is True
        assert case.first_candidate_passed is False
        assert case.released_at == hours_after_request(48)

    def test_a_request_with_no_such_fact_leaves_it_empty(self, builder: EvaluationSetBuilder) -> None:
        case = self.case_of(builder.build([a_run("run-1", 7)]), 7)
        assert case.approved_first_time is None
        assert case.first_candidate_passed is None

    def test_the_rejected_candidates_of_the_runs_are_added(self, builder: EvaluationSetBuilder) -> None:
        runs = [
            a_run("run-1", 7, first_candidate_passed=False, candidates_rejected=1),
            a_run("run-2", 7, started_at=STARTED_AT + timedelta(hours=1), candidates_rejected=2),
        ]
        assert self.case_of(builder.build(runs), 7).candidate_commits_rejected == 3

    def test_the_spec_checks_of_the_runs_are_added(self, builder: EvaluationSetBuilder) -> None:
        runs = [
            a_run("run-1", 7, spec_checks_run=5, spec_checks_passed=4),
            a_run("run-2", 7, started_at=STARTED_AT + timedelta(hours=1), spec_checks_run=3, spec_checks_passed=3),
        ]
        case = self.case_of(builder.build(runs), 7)
        assert (case.spec_checks_run, case.spec_checks_passed) == (8, 7)

    def test_the_revision_runs_of_a_request_are_counted(self, builder: EvaluationSetBuilder) -> None:
        runs = [
            a_run("run-1", 7, revision=False),
            a_run("run-2", 7, revision=True),
            a_run("run-3", 7, revision=True),
            a_run("run-4", 7),
        ]
        assert self.case_of(builder.build(runs), 7).revision_runs == 2

    def test_a_request_without_revision_has_none(self, builder: EvaluationSetBuilder) -> None:
        assert self.case_of(builder.build([a_run("run-1", 7)]), 7).revision_runs == 0

    def test_a_request_without_a_request_time_is_left_out(self, builder: EvaluationSetBuilder) -> None:
        runs = [a_run("run-1", 7, requested_at=None), a_run("run-2", 8)]
        assert [case.request_id for case in builder.build(runs)] == [8]

    def test_each_case_is_an_evaluation_case(self, builder: EvaluationSetBuilder) -> None:
        assert all(isinstance(case, EvaluationCase) for case in builder.build([a_run("run-1", 7)]))
