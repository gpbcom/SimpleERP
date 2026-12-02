from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional

import pytest
from pydantic import JsonValue

from tests.ci.bug_comment.helpers import COMMIT, REPO, SPEC_FIRST, SPEC_SECOND, a_cause, a_record, run_bug_comment
from tests.ci.bug_reproduction.helpers import SOURCE, a_reproduction, run_record
from tests.ci.bug_reproduction.helpers import a_cause as a_found_cause


class TestBugComment:
    def test_the_comment_is_posted_once_on_the_user_issue(self, tmp_path: Path) -> None:
        result, calls, _ = run_bug_comment(tmp_path, a_record(cause=a_cause()))
        assert result.returncode == 0, result.stderr
        assert len(calls) == 1
        assert calls[0][:3] == ["issue", "comment", "77"]
        assert calls[0][calls[0].index("--repo") + 1] == REPO

    def test_a_reproduced_bug_lists_the_numbered_steps_and_the_evidence(self, tmp_path: Path) -> None:
        _, _, body = run_bug_comment(tmp_path, a_record(cause=a_cause()))
        assert "1. Open the quotes list" in body
        assert "2. Click Export" in body
        assert "screenshots/export-500.png" in body

    def test_a_located_cause_is_linked_to_the_commit_with_its_explanation_and_specs(self, tmp_path: Path) -> None:
        _, _, body = run_bug_comment(tmp_path, a_record(cause=a_cause()))
        base = f"https://github.com/{REPO}/blob/{COMMIT}"
        assert f"{base}/backend/sales/src/erp_sales/service/export.py#L42" in body
        assert f"{base}/backend/sales/src/erp_sales/api/export.py#L7" in body
        assert "Divides by zero." in body
        assert "Skips the check." in body
        assert SPEC_FIRST in body
        assert SPEC_SECOND in body

    def test_a_cause_found_by_the_record_script_is_linked_at_the_commit(self, tmp_path: Path) -> None:
        recorded, record = run_record(tmp_path, a_reproduction(), a_found_cause(line=3))
        assert recorded.returncode == 0, recorded.stderr
        assert record is not None
        comment = tmp_path / "comment"
        comment.mkdir()
        result, _, body = run_bug_comment(comment, record)
        assert result.returncode == 0, result.stderr
        assert f"[{SOURCE}:3](https://github.com/{REPO}/blob/{COMMIT}/{SOURCE}#L3)" in body
        assert "cause is unknown" not in body

    @pytest.mark.parametrize("cause", [None, {"status": "unknown", "causes": [], "specs": []}])
    def test_an_unknown_cause_tells_the_maintainer_with_steps_and_evidence(
        self, tmp_path: Path, cause: Optional[Dict[str, JsonValue]]
    ) -> None:
        result, _, body = run_bug_comment(tmp_path, a_record(cause=cause))
        assert result.returncode == 0, result.stderr
        assert "SimpleERP maintainer" in body
        assert "cause is unknown" in body
        assert "1. Open the quotes list" in body
        assert "screenshots/export-500.png" in body
        assert "/blob/" not in body

    def test_a_bug_that_did_not_reproduce_asks_the_maintainer_and_the_hosting_engineer(self, tmp_path: Path) -> None:
        result, _, body = run_bug_comment(tmp_path, a_record(outcome="not_reproduced", steps=[], evidence=[]))
        assert result.returncode == 0, result.stderr
        assert "SimpleERP maintainer" in body
        assert "hosting engineer" in body
        assert "did not reproduce" in body
        assert "more information" in body

    def test_a_company_with_health_data_goes_to_a_person_without_steps_or_evidence(self, tmp_path: Path) -> None:
        result, _, body = run_bug_comment(tmp_path, a_record(outcome="excluded_health_data"))
        assert result.returncode == 0, result.stderr
        assert "out of the agents' reach" in body
        assert "person" in body
        assert "Open the quotes list" not in body
        assert "screenshots/export-500.png" not in body

    @pytest.mark.parametrize("outcome", ["reproduced", "not_reproduced", "excluded_health_data"])
    def test_every_comment_says_it_was_written_by_the_devops_agents(self, tmp_path: Path, outcome: str) -> None:
        _, _, body = run_bug_comment(tmp_path, a_record(outcome=outcome))
        assert "DevOps agents" in body

    @pytest.mark.parametrize("raw", ["{not json", "[]", ""])
    def test_a_record_that_does_not_parse_posts_nothing(self, tmp_path: Path, raw: str) -> None:
        result, calls, _ = run_bug_comment(tmp_path, None, raw=raw)
        assert result.returncode == 1
        assert calls == []

    def test_an_unknown_outcome_posts_nothing(self, tmp_path: Path) -> None:
        result, calls, _ = run_bug_comment(tmp_path, a_record(outcome="fixed"))
        assert result.returncode == 1
        assert calls == []

    def test_a_failing_gh_exits_one_with_its_message_on_stderr(self, tmp_path: Path) -> None:
        result, _, _ = run_bug_comment(tmp_path, a_record(), gh_fails="gh: issue 77 not found")
        assert result.returncode == 1
        assert "gh: issue 77 not found" in result.stderr
