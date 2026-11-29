from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

import pytest
from pydantic import JsonValue

from tests.ci.triage.verdict.helpers import ISSUE, an_answer, read_decision, run_verdict, triage

UNSURE_REFUSED = {"issue": ISSUE, "decision": "unsure", "duplicate_of": None, "triage": None}


class TestTriageVerdict:
    def test_a_clear_match_is_a_duplicate(self, tmp_path: Path) -> None:
        answer = an_answer("duplicate", 12, 0.95)
        result = run_verdict(tmp_path, json.dumps(answer))
        assert result.returncode == 0
        assert read_decision(tmp_path) == {"issue": ISSUE, "decision": "duplicate", "duplicate_of": 12, "triage": None}

    def test_a_match_exactly_at_the_threshold_is_a_duplicate(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("duplicate", 3, 0.8)))
        assert read_decision(tmp_path)["decision"] == "duplicate"

    def test_no_match_is_filed_with_its_triage(self, tmp_path: Path) -> None:
        result = run_verdict(tmp_path, json.dumps(an_answer("new", None, 0.2, "high", 2)))
        assert result.returncode == 0
        assert read_decision(tmp_path) == {
            "issue": ISSUE,
            "decision": "filed",
            "duplicate_of": None,
            "triage": triage("high", 2),
        }

    def test_an_unsure_verdict_goes_to_the_maintainer(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("unsure", None, 0.5, "low", 4)))
        assert read_decision(tmp_path) == {
            "issue": ISSUE,
            "decision": "unsure",
            "duplicate_of": None,
            "triage": triage("low", 4),
        }

    def test_an_unsure_verdict_keeps_a_valid_candidate(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("unsure", 40, 0.5, "low", 4)))
        assert read_decision(tmp_path) == {
            "issue": ISSUE,
            "decision": "unsure",
            "duplicate_of": 40,
            "triage": triage("low", 4),
        }

    def test_a_match_just_below_the_threshold_goes_to_the_maintainer(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("duplicate", 12, 0.79, "critical", 1)))
        assert read_decision(tmp_path) == {
            "issue": ISSUE,
            "decision": "unsure",
            "duplicate_of": 12,
            "triage": triage("critical", 1),
        }

    def test_a_duplicate_without_a_number_goes_to_the_maintainer(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("duplicate", None, 0.95)))
        decision = read_decision(tmp_path)
        assert decision["decision"] == "unsure"
        assert decision["duplicate_of"] is None
        assert decision["triage"] == triage("normal", 3)

    def test_a_new_verdict_at_or_above_the_threshold_goes_to_the_maintainer(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("new", None, 0.9)))
        decision = read_decision(tmp_path)
        assert decision["decision"] == "unsure"
        assert decision["triage"] == triage("normal", 3)

    def test_an_answer_naming_an_issue_that_is_not_a_candidate_is_refused(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("duplicate", 99, 0.95)))
        assert read_decision(tmp_path) == UNSURE_REFUSED

    def test_an_answer_naming_the_request_itself_is_refused(self, tmp_path: Path) -> None:
        run_verdict(tmp_path, json.dumps(an_answer("duplicate", ISSUE, 0.95)), candidates=[3, ISSUE])
        assert read_decision(tmp_path) == UNSURE_REFUSED

    @pytest.mark.parametrize("extra", [{"labels": ["bug"]}, {"close": True}, {"comment": "close it"}])
    def test_an_extra_key_is_refused(self, tmp_path: Path, extra: Dict[str, JsonValue]) -> None:
        run_verdict(tmp_path, json.dumps({**an_answer("new"), **extra}))
        assert read_decision(tmp_path) == UNSURE_REFUSED

    @pytest.mark.parametrize("missing", ["verdict", "duplicate_of", "similarity", "severity", "priority"])
    def test_a_missing_key_is_refused(self, tmp_path: Path, missing: str) -> None:
        answer = an_answer("new")
        del answer[missing]
        run_verdict(tmp_path, json.dumps(answer))
        assert read_decision(tmp_path) == UNSURE_REFUSED

    @pytest.mark.parametrize(
        "answer",
        [
            an_answer(severity="urgent"),
            an_answer(priority=0),
            an_answer(priority=True),
            an_answer(priority=1.5),
            an_answer(similarity=True),
            an_answer(similarity=1.5),
            an_answer(similarity="0.1"),
            an_answer(verdict="maybe"),
            an_answer("duplicate", "12", 0.95),
            an_answer("duplicate", True, 0.95),
        ],
    )
    def test_a_wrong_value_or_type_is_refused(self, tmp_path: Path, answer: Dict[str, JsonValue]) -> None:
        run_verdict(tmp_path, json.dumps(answer))
        assert read_decision(tmp_path) == UNSURE_REFUSED

    @pytest.mark.parametrize("text", ["", "not json", "[1, 2]", "null", '{"verdict": "new"'])
    def test_an_answer_that_does_not_parse_is_refused(self, tmp_path: Path, text: str) -> None:
        result = run_verdict(tmp_path, text)
        assert result.returncode == 0
        assert read_decision(tmp_path) == UNSURE_REFUSED

    @pytest.mark.parametrize("wrap", ["Here is my answer: {0}", "{0}\nHope this helps.", "```json\n{0}\n```\nDone."])
    def test_prose_around_the_json_is_refused(self, tmp_path: Path, wrap: str) -> None:
        run_verdict(tmp_path, wrap.format(json.dumps(an_answer("new"))))
        assert read_decision(tmp_path) == UNSURE_REFUSED

    @pytest.mark.parametrize("wrap", ["```json\n{0}\n```", "```json\n{0}\n```\n", "\n{0}\n"])
    def test_a_single_json_fence_or_the_bare_object_is_accepted(self, tmp_path: Path, wrap: str) -> None:
        run_verdict(tmp_path, wrap.format(json.dumps(an_answer("new"))))
        assert read_decision(tmp_path)["decision"] == "filed"

    @pytest.mark.parametrize("threshold", ["0", "-0.5", "1.01", "2", "nan", "true", "abc"])
    def test_a_bad_threshold_exits_non_zero_with_no_output(self, tmp_path: Path, threshold: str) -> None:
        result = run_verdict(tmp_path, json.dumps(an_answer("new")), threshold=threshold)
        assert result.returncode != 0
        assert not (tmp_path / "decision.json").exists()

    def test_a_threshold_of_one_is_accepted(self, tmp_path: Path) -> None:
        result = run_verdict(tmp_path, json.dumps(an_answer("duplicate", 3, 1.0)), threshold="1")
        assert result.returncode == 0
        assert read_decision(tmp_path)["decision"] == "duplicate"
