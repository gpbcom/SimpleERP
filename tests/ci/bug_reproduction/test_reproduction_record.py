from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

import pytest
from pydantic import JsonValue

from tests.ci.bug_reproduction.helpers import COMMIT, SOURCE, SPEC, a_cause, a_reproduction, run_record


class TestReproductionRecord:
    def test_a_reproduced_bug_with_a_found_cause_is_recorded_with_its_request(self, tmp_path: Path) -> None:
        reproduction = a_reproduction()
        cause = a_cause()
        result, record = run_record(tmp_path, reproduction, cause)
        assert result.returncode == 0, result.stderr
        assert record == {
            "request": 42,
            "commit": COMMIT,
            "outcome": "reproduced",
            "steps": reproduction["steps"],
            "evidence": reproduction["evidence"],
            "cause": cause,
        }

    @pytest.mark.parametrize("field", ["steps", "evidence"])
    def test_a_reproduction_without_steps_or_evidence_is_refused(self, tmp_path: Path, field: str) -> None:
        reproduction = a_reproduction()
        reproduction[field] = []
        result, record = run_record(tmp_path, reproduction)
        assert result.returncode == 1
        assert record is None
        assert len(result.stderr.strip().splitlines()) == 1

    @pytest.mark.parametrize(
        ("path", "line", "spec"),
        [
            ("backend/missing.py", 1, SPEC),
            (SOURCE, 0, SPEC),
            (SOURCE, 13, SPEC),
            (SOURCE, 3, "docs/specs/missing.md"),
        ],
        ids=["missing path", "line zero", "line past the end", "missing spec page"],
    )
    def test_a_found_cause_that_cannot_be_located_is_refused(
        self, tmp_path: Path, path: str, line: int, spec: str
    ) -> None:
        result, record = run_record(tmp_path, a_reproduction(), a_cause(path=path, line=line, spec=spec))
        assert result.returncode == 1
        assert record is None
        assert result.stderr.strip()

    def test_several_located_causes_are_kept_in_order(self, tmp_path: Path) -> None:
        cause = a_cause()
        causes: List[JsonValue] = [
            {"path": SOURCE, "line": 9, "explanation": "Second in the file, first found."},
            {"path": SOURCE, "line": 2, "explanation": "First in the file, second found."},
        ]
        cause["causes"] = causes
        result, record = run_record(tmp_path, a_reproduction(), cause)
        assert result.returncode == 0, result.stderr
        assert record is not None
        recorded = record["cause"]
        assert isinstance(recorded, dict)
        assert recorded["causes"] == causes

    @pytest.mark.parametrize("given", [False, True], ids=["no cause file", "status unknown"])
    def test_a_reproduced_bug_without_a_found_cause_records_an_unknown_cause(self, tmp_path: Path, given: bool) -> None:
        cause: Dict[str, JsonValue] = {"status": "unknown", "causes": [], "specs": []}
        result, record = run_record(tmp_path, a_reproduction(), cause if given else None)
        assert result.returncode == 0, result.stderr
        assert record is not None
        recorded = record["cause"]
        assert isinstance(recorded, dict)
        assert recorded["status"] == "unknown"

    def test_a_bug_not_reproduced_has_no_cause_and_may_have_no_steps(self, tmp_path: Path) -> None:
        result, record = run_record(tmp_path, a_reproduction("not_reproduced"))
        assert result.returncode == 0, result.stderr
        assert record is not None
        assert record["outcome"] == "not_reproduced"
        assert record["cause"] is None
        assert record["steps"] == []
        assert record["evidence"] == []

    def test_health_data_excluded_records_no_cause_and_nothing_else(self, tmp_path: Path) -> None:
        result, record = run_record(tmp_path, a_reproduction("excluded_health_data"))
        assert result.returncode == 0, result.stderr
        assert record is not None
        assert record["cause"] is None
        assert record["steps"] == []
        assert record["evidence"] == []

    @pytest.mark.parametrize("field", ["steps", "evidence"])
    def test_health_data_excluded_with_steps_or_evidence_is_refused(self, tmp_path: Path, field: str) -> None:
        reproduction = a_reproduction("excluded_health_data")
        reproduction[field] = ["Patient record of the company."]
        result, record = run_record(tmp_path, reproduction)
        assert result.returncode == 1
        assert record is None
        assert result.stderr.strip()

    @pytest.mark.parametrize(
        ("key", "value"),
        [
            ("outcome", "fixed"),
            ("outcome", None),
            ("steps", None),
            ("evidence", None),
            ("surprise", 1),
        ],
        ids=["unknown outcome", "missing outcome", "missing steps", "missing evidence", "unknown key"],
    )
    def test_an_invalid_reproduction_file_is_refused(
        self, tmp_path: Path, key: str, value: Optional[JsonValue]
    ) -> None:
        reproduction = a_reproduction()
        if value is None:
            del reproduction[key]
        else:
            reproduction[key] = value
        result, record = run_record(tmp_path, reproduction, a_cause())
        assert result.returncode == 1
        assert record is None
        assert result.stderr.strip()

    @pytest.mark.parametrize("request_number", ["0", "-3", "abc", "1.5"])
    def test_a_request_that_is_not_a_positive_integer_is_refused(self, tmp_path: Path, request_number: str) -> None:
        result, record = run_record(tmp_path, a_reproduction(), a_cause(), request=request_number)
        assert result.returncode == 1
        assert record is None

    @pytest.mark.parametrize("outcome", ["not_reproduced", "excluded_health_data"])
    def test_a_cause_file_with_an_outcome_other_than_reproduced_is_refused(self, tmp_path: Path, outcome: str) -> None:
        result, record = run_record(tmp_path, a_reproduction(outcome), a_cause())
        assert result.returncode == 1
        assert record is None
        assert result.stderr.strip()

    def test_an_unknown_key_in_the_cause_file_is_refused(self, tmp_path: Path) -> None:
        cause = a_cause()
        cause["surprise"] = 1
        result, record = run_record(tmp_path, a_reproduction(), cause)
        assert result.returncode == 1
        assert record is None
