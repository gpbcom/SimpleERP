from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.devops_agent_reads.devops_agent_read import DevopsAgentRead
from erp_devops.models.devops_agent_reads.exceptions.devops_agent_read_exceptions import (
    SEDevopsAgentReadInvalidReference,
)
from erp_devops.models.devops_agent_runs.devops_agent_run import DevopsAgentRun
from erp_devops.models.devops_agent_runs.enums import ReadTarget, WorkKind, WriteKind
from erp_devops.models.devops_agent_runs.exceptions.devops_agent_run_exceptions import (
    SEDevopsAgentRunInvalidCostUsd,
    SEDevopsAgentRunInvalidCustomerRef,
    SEDevopsAgentRunInvalidEndedAt,
    SEDevopsAgentRunInvalidInputTokens,
    SEDevopsAgentRunInvalidOutputTokens,
    SEDevopsAgentRunInvalidReads,
    SEDevopsAgentRunInvalidRepository,
    SEDevopsAgentRunInvalidRequest,
    SEDevopsAgentRunInvalidRunId,
    SEDevopsAgentRunInvalidStartedAt,
    SEDevopsAgentRunInvalidTurns,
    SEDevopsAgentRunInvalidWorkflow,
    SEDevopsAgentRunInvalidWrites,
    SEInvalidDevopsAgentRunException,
)
from erp_devops.models.devops_agent_writes.devops_agent_write import DevopsAgentWrite
from erp_devops.models.devops_agent_writes.exceptions.devops_agent_write_exceptions import SEDevopsAgentWriteInvalidKind


class TestDevopsAgentRun:
    def a_run(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-2026-12-01-0001",
            "repository": "gpbcom/SimpleERP",
            "request": 12,
            "workflow": "triage",
            "started_at": "2026-12-01T10:00:00+00:00",
            "ended_at": "2026-12-01T10:05:00+00:00",
            "turns": 4,
            "input_tokens": 1200,
            "output_tokens": 300,
            "cost_usd": "0.42",
        }

    def a_read(self) -> Dict[str, JsonValue]:
        return {"target": "repository", "reference": "gpbcom/SimpleERP@develop"}

    def a_write(self) -> Dict[str, JsonValue]:
        return {"kind": "pull_request", "reference": "gpbcom/SimpleERP#1006"}

    def test_defaults(self) -> None:
        run = DevopsAgentRun.model_validate(self.a_run())
        assert run.run_id == "run-2026-12-01-0001"
        assert run.repository == "gpbcom/SimpleERP"
        assert run.request == 12
        assert run.workflow == "triage"
        assert run.customer_ref is None
        assert run.started_at == datetime(2026, 12, 1, 10, 0, tzinfo=UTC)
        assert run.ended_at == datetime(2026, 12, 1, 10, 5, tzinfo=UTC)
        assert (run.turns, run.input_tokens, run.output_tokens) == (4, 1200, 300)
        assert run.cost_usd == Decimal("0.42")
        assert run.reads == []
        assert run.writes == []

    def test_full_valid_construction(self) -> None:
        run = DevopsAgentRun(
            run_id="run-9",
            repository="acme/app.v2",
            request=3,
            workflow="fix",
            customer_ref="cust-1",
            started_at=datetime(2026, 12, 1, 10, 0, tzinfo=UTC),
            ended_at=datetime(2026, 12, 1, 10, 0, tzinfo=UTC),
            turns=0,
            input_tokens=0,
            output_tokens=0,
            cost_usd=Decimal("0"),
            reads=[DevopsAgentRead(target=ReadTarget.SPECS, reference="docs/specs")],
            writes=[DevopsAgentWrite(kind=WriteKind.BRANCH, reference="agent/fix-3")],
        )
        assert run.customer_ref == "cust-1"
        assert run.reads[0].target is ReadTarget.SPECS
        assert run.writes[0].kind is WriteKind.BRANCH

    @pytest.mark.parametrize("field", ["customer_ref", "reads", "writes"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields = self.a_run()
        fields[field] = None
        run = DevopsAgentRun.model_validate(fields)
        assert getattr(run, field) == ([] if field != "customer_ref" else None)

    @pytest.mark.parametrize("value", ["0.42", 1, 0.5, Decimal("2.5"), "0"])
    def test_a_cost_is_accepted_as_a_number_or_a_numeric_string(self, value: JsonValue) -> None:
        fields = self.a_run()
        fields["cost_usd"] = value
        assert DevopsAgentRun.model_validate(fields).cost_usd == Decimal(str(value))

    def test_reads_and_writes_are_validated_from_dictionaries(self) -> None:
        fields = self.a_run()
        fields["reads"] = [self.a_read()]
        fields["writes"] = [self.a_write()]
        run = DevopsAgentRun.model_validate(fields)
        assert run.reads == [DevopsAgentRead.model_validate(self.a_read())]
        assert run.writes == [DevopsAgentWrite.model_validate(self.a_write())]

    @pytest.mark.parametrize(
        "field",
        [
            "run_id",
            "repository",
            "request",
            "workflow",
            "started_at",
            "ended_at",
            "turns",
            "input_tokens",
            "output_tokens",
            "cost_usd",
        ],
    )
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.a_run()
        del fields[field]
        with pytest.raises(ValidationError):
            DevopsAgentRun.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("run_id", None, SEDevopsAgentRunInvalidRunId),
            ("run_id", "", SEDevopsAgentRunInvalidRunId),
            ("run_id", "run 1", SEDevopsAgentRunInvalidRunId),
            ("run_id", "r" * 129, SEDevopsAgentRunInvalidRunId),
            ("run_id", 4, SEDevopsAgentRunInvalidRunId),
            ("repository", None, SEDevopsAgentRunInvalidRepository),
            ("repository", "", SEDevopsAgentRunInvalidRepository),
            ("repository", "SimpleERP", SEDevopsAgentRunInvalidRepository),
            ("repository", "a/b/c", SEDevopsAgentRunInvalidRepository),
            ("repository", "a b/c", SEDevopsAgentRunInvalidRepository),
            ("repository", 4, SEDevopsAgentRunInvalidRepository),
            ("request", None, SEDevopsAgentRunInvalidRequest),
            ("request", 0, SEDevopsAgentRunInvalidRequest),
            ("request", -1, SEDevopsAgentRunInvalidRequest),
            ("request", True, SEDevopsAgentRunInvalidRequest),
            ("request", "12", SEDevopsAgentRunInvalidRequest),
            ("workflow", None, SEDevopsAgentRunInvalidWorkflow),
            ("workflow", "", SEDevopsAgentRunInvalidWorkflow),
            ("workflow", "two words", SEDevopsAgentRunInvalidWorkflow),
            ("workflow", "w" * 129, SEDevopsAgentRunInvalidWorkflow),
            ("customer_ref", "", SEDevopsAgentRunInvalidCustomerRef),
            ("customer_ref", "Jane Doe", SEDevopsAgentRunInvalidCustomerRef),
            ("customer_ref", "c" * 129, SEDevopsAgentRunInvalidCustomerRef),
            ("customer_ref", True, SEDevopsAgentRunInvalidCustomerRef),
            ("started_at", None, SEDevopsAgentRunInvalidStartedAt),
            ("started_at", "yesterday", SEDevopsAgentRunInvalidStartedAt),
            ("started_at", "2026-12-01T10:00:00", SEDevopsAgentRunInvalidStartedAt),
            ("started_at", 5, SEDevopsAgentRunInvalidStartedAt),
            ("ended_at", None, SEDevopsAgentRunInvalidEndedAt),
            ("ended_at", "tomorrow", SEDevopsAgentRunInvalidEndedAt),
            ("ended_at", "2026-12-01T10:05:00", SEDevopsAgentRunInvalidEndedAt),
            ("ended_at", "2026-12-01T09:59:59+00:00", SEDevopsAgentRunInvalidEndedAt),
            ("turns", None, SEDevopsAgentRunInvalidTurns),
            ("turns", -1, SEDevopsAgentRunInvalidTurns),
            ("turns", True, SEDevopsAgentRunInvalidTurns),
            ("turns", "4", SEDevopsAgentRunInvalidTurns),
            ("turns", 1.5, SEDevopsAgentRunInvalidTurns),
            ("input_tokens", None, SEDevopsAgentRunInvalidInputTokens),
            ("input_tokens", -1, SEDevopsAgentRunInvalidInputTokens),
            ("input_tokens", False, SEDevopsAgentRunInvalidInputTokens),
            ("input_tokens", "1200", SEDevopsAgentRunInvalidInputTokens),
            ("output_tokens", None, SEDevopsAgentRunInvalidOutputTokens),
            ("output_tokens", -1, SEDevopsAgentRunInvalidOutputTokens),
            ("output_tokens", True, SEDevopsAgentRunInvalidOutputTokens),
            ("output_tokens", 2.5, SEDevopsAgentRunInvalidOutputTokens),
            ("cost_usd", None, SEDevopsAgentRunInvalidCostUsd),
            ("cost_usd", -0.01, SEDevopsAgentRunInvalidCostUsd),
            ("cost_usd", "-1", SEDevopsAgentRunInvalidCostUsd),
            ("cost_usd", "NaN", SEDevopsAgentRunInvalidCostUsd),
            ("cost_usd", float("nan"), SEDevopsAgentRunInvalidCostUsd),
            ("cost_usd", "abc", SEDevopsAgentRunInvalidCostUsd),
            ("cost_usd", True, SEDevopsAgentRunInvalidCostUsd),
            ("reads", "none", SEDevopsAgentRunInvalidReads),
            ("reads", {"target": "repository", "reference": "x"}, SEDevopsAgentRunInvalidReads),
            ("writes", "none", SEDevopsAgentRunInvalidWrites),
            ("writes", {"kind": "branch", "reference": "x"}, SEDevopsAgentRunInvalidWrites),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.a_run()
        fields[field] = value
        with pytest.raises(error):
            DevopsAgentRun.model_validate(fields)

    def test_an_end_equal_to_the_start_is_accepted(self) -> None:
        fields = self.a_run()
        fields["ended_at"] = fields["started_at"]
        assert DevopsAgentRun.model_validate(fields).ended_at == DevopsAgentRun.model_validate(fields).started_at

    def test_an_invalid_read_raises_the_read_own_exception(self) -> None:
        fields = self.a_run()
        fields["reads"] = [{"target": "repository", "reference": "free text here"}]
        with pytest.raises(SEDevopsAgentReadInvalidReference):
            DevopsAgentRun.model_validate(fields)

    def test_an_invalid_write_raises_the_write_own_exception(self) -> None:
        fields = self.a_run()
        fields["writes"] = [{"kind": "merge", "reference": "x"}]
        with pytest.raises(SEDevopsAgentWriteInvalidKind):
            DevopsAgentRun.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEDevopsAgentRunInvalidRunId,
            SEDevopsAgentRunInvalidRepository,
            SEDevopsAgentRunInvalidRequest,
            SEDevopsAgentRunInvalidWorkflow,
            SEDevopsAgentRunInvalidCustomerRef,
            SEDevopsAgentRunInvalidStartedAt,
            SEDevopsAgentRunInvalidEndedAt,
            SEDevopsAgentRunInvalidTurns,
            SEDevopsAgentRunInvalidInputTokens,
            SEDevopsAgentRunInvalidOutputTokens,
            SEDevopsAgentRunInvalidCostUsd,
            SEDevopsAgentRunInvalidReads,
            SEDevopsAgentRunInvalidWrites,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidDevopsAgentRunException)

    @pytest.mark.parametrize("key", ["content", "body", "message", "customer_name"])
    def test_rejects_unknown_keys(self, key: str) -> None:
        fields = self.a_run()
        fields[key] = "free text of a customer"
        with pytest.raises(ValidationError):
            DevopsAgentRun.model_validate(fields)

    KPI_DEFAULTS: Dict[str, JsonValue] = {
        "requested_at": None,
        "user_ticket_at": None,
        "released_at": None,
        "approved_first_time": None,
        "first_candidate_passed": None,
        "revision": None,
        "candidates_rejected": 0,
        "spec_checks_run": 0,
        "spec_checks_passed": 0,
        "work_kind": None,
    }

    def a_kpi_run(self) -> Dict[str, JsonValue]:
        fields = self.a_run()
        fields.update(
            {
                "requested_at": "2026-11-30T09:00:00+00:00",
                "user_ticket_at": "2026-11-30T15:00:00+00:00",
                "released_at": "2026-12-03T09:00:00+00:00",
                "approved_first_time": True,
                "first_candidate_passed": False,
                "revision": True,
                "candidates_rejected": 2,
                "spec_checks_run": 5,
                "spec_checks_passed": 4,
                "work_kind": "bug",
            }
        )
        return fields

    def test_a_record_without_the_quality_keys_still_loads_with_their_defaults(self) -> None:
        run = DevopsAgentRun.model_validate(self.a_run())
        assert {name: getattr(run, name) for name in self.KPI_DEFAULTS} == self.KPI_DEFAULTS

    def test_the_quality_facts_are_read_from_a_record(self) -> None:
        run = DevopsAgentRun.model_validate(self.a_kpi_run())
        assert run.requested_at == datetime(2026, 11, 30, 9, 0, tzinfo=UTC)
        assert run.user_ticket_at == datetime(2026, 11, 30, 15, 0, tzinfo=UTC)
        assert run.released_at == datetime(2026, 12, 3, 9, 0, tzinfo=UTC)
        assert run.approved_first_time is True
        assert run.first_candidate_passed is False
        assert run.revision is True
        assert (run.candidates_rejected, run.spec_checks_run, run.spec_checks_passed) == (2, 5, 4)
        assert run.work_kind is WorkKind.BUG

    def test_the_quality_facts_are_accepted_by_the_constructor(self) -> None:
        run = DevopsAgentRun(
            run_id="run-9",
            repository="acme/app",
            request=3,
            workflow="fix",
            started_at=datetime(2026, 12, 1, 10, 0, tzinfo=UTC),
            ended_at=datetime(2026, 12, 1, 10, 1, tzinfo=UTC),
            turns=1,
            input_tokens=1,
            output_tokens=1,
            cost_usd=Decimal("0.1"),
            requested_at=datetime(2026, 11, 30, 9, 0, tzinfo=UTC),
            spec_checks_run=2,
            spec_checks_passed=2,
            work_kind=WorkKind.FEATURE,
        )
        assert run.work_kind is WorkKind.FEATURE
        assert run.spec_checks_passed == 2

    @pytest.mark.parametrize("field", list(KPI_DEFAULTS))
    def test_none_becomes_the_default_of_a_quality_fact(self, field: str) -> None:
        fields = self.a_kpi_run()
        fields[field] = None
        if field == "spec_checks_run":
            fields["spec_checks_passed"] = 0
        assert getattr(DevopsAgentRun.model_validate(fields), field) == self.KPI_DEFAULTS[field]

    @pytest.mark.parametrize(
        ("field", "value"),
        [
            ("requested_at", "yesterday"),
            ("requested_at", "2026-11-30T09:00:00"),
            ("requested_at", 5),
            ("user_ticket_at", "2026-11-30T15:00:00"),
            ("user_ticket_at", "soon"),
            ("released_at", "2026-12-03T09:00:00"),
            ("released_at", 7),
            ("approved_first_time", "yes"),
            ("approved_first_time", 1),
            ("first_candidate_passed", "no"),
            ("first_candidate_passed", 0),
            ("revision", "true"),
            ("revision", 1),
            ("candidates_rejected", -1),
            ("candidates_rejected", True),
            ("candidates_rejected", "2"),
            ("candidates_rejected", 1.5),
            ("spec_checks_run", -1),
            ("spec_checks_run", False),
            ("spec_checks_run", "5"),
            ("spec_checks_passed", -1),
            ("spec_checks_passed", True),
            ("spec_checks_passed", 2.5),
            ("work_kind", "merge"),
            ("work_kind", ""),
            ("work_kind", "Bug"),
            ("work_kind", 3),
        ],
    )
    def test_a_bad_quality_fact_is_refused(self, field: str, value: JsonValue) -> None:
        fields = self.a_kpi_run()
        fields[field] = value
        with pytest.raises((ValidationError, SEInvalidDevopsAgentRunException)):
            DevopsAgentRun.model_validate(fields)

    @pytest.mark.parametrize("field", ["user_ticket_at", "released_at"])
    def test_a_time_before_the_request_is_refused(self, field: str) -> None:
        fields = self.a_kpi_run()
        fields[field] = "2026-11-30T08:59:59+00:00"
        with pytest.raises((ValidationError, SEInvalidDevopsAgentRunException)):
            DevopsAgentRun.model_validate(fields)

    @pytest.mark.parametrize("field", ["user_ticket_at", "released_at"])
    def test_a_time_equal_to_the_request_is_accepted(self, field: str) -> None:
        fields = self.a_kpi_run()
        fields[field] = fields["requested_at"]
        assert getattr(DevopsAgentRun.model_validate(fields), field) == datetime(2026, 11, 30, 9, 0, tzinfo=UTC)

    def test_passed_spec_checks_above_the_run_ones_are_refused(self) -> None:
        fields = self.a_kpi_run()
        fields["spec_checks_passed"] = 6
        with pytest.raises((ValidationError, SEInvalidDevopsAgentRunException)):
            DevopsAgentRun.model_validate(fields)

    def test_all_spec_checks_passing_is_accepted(self) -> None:
        fields = self.a_kpi_run()
        fields["spec_checks_passed"] = 5
        assert DevopsAgentRun.model_validate(fields).spec_checks_passed == 5

    def test_the_quality_facts_round_trip(self) -> None:
        run = DevopsAgentRun.model_validate(self.a_kpi_run())
        dumped = run.model_dump(mode="json")
        assert dumped["work_kind"] == "bug"
        assert dumped["spec_checks_passed"] == 4
        assert DevopsAgentRun.model_validate(dumped) == run
        assert DevopsAgentRun.model_validate_json(run.model_dump_json()) == run

    def test_it_is_frozen(self) -> None:
        run = DevopsAgentRun.model_validate(self.a_run())
        with pytest.raises(ValidationError):
            run.turns = 9

    def test_round_trip(self) -> None:
        fields = self.a_run()
        fields["customer_ref"] = "cust-1"
        fields["reads"] = [self.a_read()]
        fields["writes"] = [self.a_write()]
        run = DevopsAgentRun.model_validate(fields)
        dumped = run.model_dump(mode="json")
        assert dumped["reads"] == [
            {"target": "repository", "reference": "gpbcom/SimpleERP@develop", "customer_ref": None}
        ]
        assert dumped["writes"] == [{"kind": "pull_request", "reference": "gpbcom/SimpleERP#1006"}]
        assert DevopsAgentRun.model_validate(dumped) == run
        assert DevopsAgentRun.model_validate_json(run.model_dump_json()) == run
