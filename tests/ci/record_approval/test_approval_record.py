from __future__ import annotations

from pathlib import Path

from tests.ci.record_approval.helpers import (
    COMMENT_URL,
    DECIDED_AT,
    ISSUE,
    MAINTAINER,
    PULL_REQUEST,
    a_world,
    run_record_approval,
)


class TestApprovalRecord:
    def test_an_approval_posts_one_record_with_every_field(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "approve")
        assert after.result.returncode == 0, after.result.stderr
        assert len(after.posted()) == 1
        assert after.records() == [
            {
                "ticket": f"#{ISSUE}",
                "maintainer": MAINTAINER,
                "decision": "approved",
                "reason": "-",
                "decided_at": DECIDED_AT,
                "comment": COMMENT_URL,
            }
        ]

    def test_the_marker_sits_on_its_own_line_beside_a_sentence_for_people(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "approve")
        lines = after.posted()[0].splitlines()
        assert any(line.startswith("<!-- simpleerp-approval: ") and line.endswith(" -->") for line in lines)
        assert any(line.strip() and not line.startswith("<!--") for line in lines)

    def test_an_approval_with_a_reason_keeps_it_in_the_record(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "approve", reason="Fits the roadmap")
        assert after.records()[0]["reason"] == "Fits the roadmap"

    def test_an_approval_changes_nothing_else(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "approve")
        assert after.state(ISSUE) == "open"
        assert not after.patches()
        assert len(after.writes()) == 1
        joined = after.commands()
        for forbidden in ("DELETE", "label", "merge", "project", "lock", "transfer"):
            assert forbidden not in joined

    def test_an_approval_of_a_pull_request_does_not_merge_or_close_it(self, tmp_path: Path) -> None:
        after = run_record_approval(tmp_path, a_world(), "approve", kind="pull_request")
        assert after.state(PULL_REQUEST) == "open"
        assert not after.patches()
        assert len(after.records()) == 1

    def test_running_again_with_the_same_comment_posts_nothing_more(self, tmp_path: Path) -> None:
        first = run_record_approval(tmp_path, a_world(), "approve")
        second = run_record_approval(tmp_path, first.world, "approve")
        assert second.result.returncode == 0, second.result.stderr
        assert not second.posted()
        assert len([body for body in second.bodies(ISSUE) if "simpleerp-approval" in body]) == 1
