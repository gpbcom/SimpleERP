from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.record_approval.helpers import ISSUE, MAINTAINER, PULL_REQUEST, a_world, run_record_approval


class TestRefusal:
    def test_a_refused_issue_gets_its_record_then_is_closed_as_not_planned(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "refuse", reason="Out of scope")
        assert after.result.returncode == 0, after.result.stderr
        records = after.records()
        assert len(records) == 1
        assert records[0]["decision"] == "refused"
        assert records[0]["reason"] == "Out of scope"
        assert after.state(ISSUE) == "closed"
        assert after.item(ISSUE)["state_reason"] == "not_planned"
        post = next(i for i, call in enumerate(after.calls) if any(a.startswith("body=") for a in call))
        close = next(i for i, call in enumerate(after.calls) if "PATCH" in call)
        assert post < close
        assert "state_reason=not_planned" in after.closing_patches()[0]

    def test_a_refused_issue_stays_public(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "refuse", reason="Out of scope")
        joined = after.commands()
        for forbidden in ("lock", "DELETE", "transfer", "label"):
            assert forbidden not in joined
        assert len(after.patches()) == 1

    def test_a_refused_pull_request_gets_its_record_and_is_closed_never_merged(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "refuse", kind="pull_request", reason="Wrong approach")
        assert len(after.records()) == 1
        assert after.state(PULL_REQUEST) == "closed"
        assert any("repos/gpbcom/SimpleERP/pulls/315" in " ".join(call) for call in after.closing_patches())
        joined = after.commands()
        for forbidden in ("merge", "DELETE", "git/refs", "branches"):
            assert forbidden not in joined

    @pytest.mark.parametrize("reason", ["", "   ", "\t\n"])
    @pytest.mark.parametrize("kind", ["issue", "pull_request"])
    def test_a_refusal_without_a_reason_records_nothing_and_asks_for_it(
        self, tmp_path: Path, reason: str, kind: str
    ) -> None:
        after = run_record_approval(tmp_path, a_world(), "refuse", kind=kind, reason=reason)
        number = ISSUE if kind == "issue" else PULL_REQUEST
        assert after.result.returncode == 0, after.result.stderr
        assert not after.records()
        assert not after.patches()
        assert after.state(number) == "open"
        assert len(after.posted()) == 1
        assert f"@{MAINTAINER}" in after.posted()[0]
