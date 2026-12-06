from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.records.agent.evaluation_case.evaluation_case import EvaluationCase


class TestEvaluationCase:
    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {"request_id": 7, "kind": "bug", "requested_at": "2026-12-01T10:00:00+00:00"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request_id": 7,
            "kind": "feature",
            "requested_at": "2026-12-01T10:00:00+00:00",
            "user_ticket_at": "2026-12-01T12:00:00+00:00",
            "released_at": "2026-12-03T10:00:00+00:00",
            "approved_first_time": True,
            "candidate_commits_rejected": 2,
            "first_candidate_passed": False,
            "spec_checks_run": 5,
            "spec_checks_passed": 4,
            "revision_runs": 1,
        }

    def test_an_evaluation_case_is_a_pydantic_model(self) -> None:
        assert issubclass(EvaluationCase, BaseModel)

    def test_defaults(self) -> None:
        built = EvaluationCase.model_validate(self.minimal_fields())
        assert built.requested_at == datetime(2026, 12, 1, 10, tzinfo=UTC)
        assert built.user_ticket_at is None
        assert built.released_at is None
        assert built.approved_first_time is None
        assert built.candidate_commits_rejected is None
        assert built.first_candidate_passed is None
        assert (built.spec_checks_run, built.spec_checks_passed, built.revision_runs) == (0, 0, 0)

    def test_full_valid_construction(self) -> None:
        built = EvaluationCase.model_validate(self.valid_fields())
        assert built.request_id == 7
        assert built.kind == "feature"
        assert built.user_ticket_at == datetime(2026, 12, 1, 12, tzinfo=UTC)
        assert built.released_at == datetime(2026, 12, 3, 10, tzinfo=UTC)
        assert built.approved_first_time is True
        assert built.candidate_commits_rejected == 2
        assert built.first_candidate_passed is False
        assert (built.spec_checks_run, built.spec_checks_passed, built.revision_runs) == (5, 4, 1)

    @pytest.mark.parametrize(
        ("name", "default"),
        [
            ("user_ticket_at", None),
            ("released_at", None),
            ("approved_first_time", None),
            ("candidate_commits_rejected", None),
            ("first_candidate_passed", None),
            ("spec_checks_run", 0),
            ("spec_checks_passed", 0),
            ("revision_runs", 0),
        ],
    )
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.minimal_fields()
        values[name] = None
        assert getattr(EvaluationCase.model_validate(values), name) == default

    @pytest.mark.parametrize(
        ("name", "value"),
        [
            ("request_id", 0),
            ("request_id", True),
            ("request_id", "7"),
            ("request_id", None),
            ("kind", ""),
            ("kind", None),
            ("kind", 5),
            ("requested_at", "yesterday"),
            ("requested_at", "2026-12-01T10:00:00"),
            ("requested_at", None),
            ("user_ticket_at", "soon"),
            ("released_at", "later"),
            ("approved_first_time", "yes"),
            ("candidate_commits_rejected", -1),
            ("candidate_commits_rejected", True),
            ("first_candidate_passed", "yes"),
            ("spec_checks_run", -1),
            ("spec_checks_run", True),
            ("spec_checks_passed", -1),
            ("revision_runs", -1),
            ("revision_runs", True),
            ("revision_runs", "1"),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(Exception):  # noqa: B017, PT011
            EvaluationCase.model_validate(values)

    def test_a_user_ticket_before_the_request_is_refused(self) -> None:
        values = self.valid_fields()
        values["user_ticket_at"] = "2026-12-01T09:59:59+00:00"
        with pytest.raises(Exception):  # noqa: B017, PT011
            EvaluationCase.model_validate(values)

    def test_a_user_ticket_at_the_time_of_the_request_is_accepted(self) -> None:
        values = self.valid_fields()
        values["user_ticket_at"] = values["requested_at"]
        assert EvaluationCase.model_validate(values).user_ticket_at == datetime(2026, 12, 1, 10, tzinfo=UTC)

    def test_a_release_before_the_request_is_refused(self) -> None:
        values = self.valid_fields()
        values["released_at"] = "2026-11-30T10:00:00+00:00"
        with pytest.raises(Exception):  # noqa: B017, PT011
            EvaluationCase.model_validate(values)

    def test_a_request_not_yet_released_is_accepted(self) -> None:
        values = self.valid_fields()
        del values["released_at"]
        assert EvaluationCase.model_validate(values).released_at is None

    def test_spec_checks_passed_greater_than_run_is_refused(self) -> None:
        values = self.valid_fields()
        values["spec_checks_run"] = 3
        values["spec_checks_passed"] = 4
        with pytest.raises(Exception):  # noqa: B017, PT011
            EvaluationCase.model_validate(values)

    def test_spec_checks_all_passed_are_accepted(self) -> None:
        values = self.valid_fields()
        values["spec_checks_run"] = 4
        values["spec_checks_passed"] = 4
        assert EvaluationCase.model_validate(values).spec_checks_passed == 4

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            EvaluationCase.model_validate(values)

    def test_the_case_is_frozen(self) -> None:
        built = EvaluationCase.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.revision_runs = 9

    def test_round_trip(self) -> None:
        built = EvaluationCase.model_validate(self.valid_fields())
        assert EvaluationCase.model_validate(built.model_dump()) == built
        assert EvaluationCase.model_validate(built.model_dump(mode="json")) == built
        assert EvaluationCase.model_validate_json(built.model_dump_json()) == built
