from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

import pytest
from pydantic import JsonValue

from tests.ci.triage.links.helpers import decision, run_links, triage_world
from tests.ci.triage.verdict.helpers import an_answer, read_decision, run_verdict

SET = {"severity": "high", "priority": 2}
PROPOSAL = "Proposed triage: severity high, priority 2. A maintainer sets it."


class TestTriageLinks:
    def test_a_duplicate_is_linked_as_a_new_voice_and_closed(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(), decision("duplicate", duplicate_of=5))
        assert after.result.returncode == 0, after.result.stderr
        assert after.comments(7)[0].splitlines()[:2] == ["<!-- simpleerp-triage:duplicate:7 -->", "Duplicate of #5"]
        voice = after.comments(5)
        assert len(voice) == 1
        assert voice[0].splitlines()[0] == "<!-- simpleerp-triage:voice:7 -->"
        assert "#7" in voice[0]
        assert after.state(7) == "CLOSED"
        assert after.state(5) == "OPEN"

    def test_a_duplicate_already_closed_is_not_closed_again(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(request_state="CLOSED"), decision("duplicate", duplicate_of=5))
        assert after.result.returncode == 0, after.result.stderr
        assert not [call for call in after.calls if call[:2] == ["issue", "close"]]

    def test_a_filed_request_stays_open_with_only_its_proposal_comment(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(), decision("filed", triage=SET))
        assert after.result.returncode == 0, after.result.stderr
        assert after.state(7) == "OPEN"
        assert len(after.comments(7)) == 1
        assert after.comments(7)[0].splitlines()[0] == "<!-- simpleerp-triage:proposal:7 -->"
        assert not any("Duplicate of" in body for body in after.comments(7))
        assert after.comments(5) == []

    def test_a_filed_request_without_a_triage_is_not_written_to(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(), decision("filed"))
        assert after.result.returncode == 0, after.result.stderr
        assert not after.writes()

    def test_an_unsure_request_is_left_to_the_maintainer_and_stays_open(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(), decision("unsure", duplicate_of=5))
        assert after.result.returncode == 0, after.result.stderr
        assert after.state(7) == "OPEN"
        assert after.comments(5) == []
        assert len(after.comments(7)) == 1
        body = after.comments(7)[0]
        assert body.splitlines()[0] == "<!-- simpleerp-triage:unsure:7 -->"
        assert "#5" in body
        assert "maintainer" in body

    def test_an_unsure_request_without_a_candidate_names_no_other_issue(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(), decision("unsure"))
        assert after.result.returncode == 0, after.result.stderr
        assert after.state(7) == "OPEN"
        assert "#5" not in after.comments(7)[0]

    def test_the_proposal_comment_holds_the_severity_and_the_priority(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(), decision("filed", triage=SET))
        assert PROPOSAL in after.comments(7)[0].splitlines()

    def test_a_priority_above_five_is_posted(self, tmp_path: Path) -> None:
        verdict = decision("filed", triage={"severity": "normal", "priority": 6})
        after = run_links(tmp_path, triage_world(), verdict)
        assert after.result.returncode == 0, after.result.stderr
        assert "Proposed triage: severity normal, priority 6. A maintainer sets it." in after.comments(7)[0]

    def test_the_decision_file_of_verdict_py_is_accepted(self, tmp_path: Path) -> None:
        answer = an_answer(severity="critical", priority=12)
        produced = run_verdict(tmp_path, json.dumps(answer))
        assert produced.returncode == 0, produced.stderr
        written = read_decision(tmp_path)
        assert written["issue"] == 7
        after = run_links(tmp_path, triage_world(), written)
        assert after.result.returncode == 0, after.result.stderr
        assert "Proposed triage: severity critical, priority 12." in after.comments(7)[0]

    def test_a_duplicate_with_a_triage_also_gets_its_proposal(self, tmp_path: Path) -> None:
        verdict = decision("duplicate", duplicate_of=5, triage={"severity": "low", "priority": 9})
        after = run_links(tmp_path, triage_world(), verdict)
        assert any("Proposed triage: severity low, priority 9." in body for body in after.comments(7))

    @pytest.mark.parametrize(
        "verdict",
        [
            decision("duplicate", duplicate_of=5, triage=SET),
            decision("unsure", duplicate_of=5, triage=SET),
            decision("filed", triage=SET),
        ],
    )
    def test_a_run_again_does_nothing_twice(self, tmp_path: Path, verdict: Dict[str, JsonValue]) -> None:
        first = run_links(tmp_path, triage_world(), verdict)
        assert first.result.returncode == 0, first.result.stderr
        second = run_links(tmp_path, triage_world(), verdict, keep=True)
        assert second.result.returncode == 0, second.result.stderr
        assert not second.writes()
        assert second.world == first.world

    @pytest.mark.parametrize(
        "verdict",
        [
            decision("duplicate", duplicate_of=5, triage=SET),
            decision("unsure", duplicate_of=5, triage=SET),
            decision("filed", triage=SET),
        ],
    )
    def test_labels_are_never_touched(self, tmp_path: Path, verdict: Dict[str, JsonValue]) -> None:
        after = run_links(tmp_path, triage_world(), verdict)
        assert after.result.returncode == 0, after.result.stderr
        assert after.calls
        for call in after.calls:
            assert call[:2] in (["issue", "view"], ["issue", "comment"], ["issue", "close"])
            assert "--add-label" not in call
            assert "--remove-label" not in call
            assert "needs-maintainer-approval" not in call

    @pytest.mark.parametrize(
        ("verdict", "written"),
        [
            (decision("duplicate", duplicate_of=5, triage=SET), ["5", "7"]),
            (decision("unsure", duplicate_of=5), ["7"]),
            (decision("filed", triage=SET), ["7"]),
        ],
    )
    def test_only_the_request_and_its_original_are_written(
        self, tmp_path: Path, verdict: Dict[str, JsonValue], written: List[str]
    ) -> None:
        after = run_links(tmp_path, triage_world(), verdict)
        assert after.result.returncode == 0, after.result.stderr
        assert after.written_issues() == written
        assert after.comments(9) == []
        assert after.state(9) == "OPEN"

    @pytest.mark.parametrize(
        "verdict",
        [
            decision("merge", duplicate_of=5),
            decision("duplicate", duplicate_of=5, number="seven"),
            decision("duplicate", duplicate_of=5, number=7.5),
            decision("duplicate", duplicate_of=5, number=True),
            decision("duplicate", duplicate_of="five"),
            decision("duplicate"),
            decision("filed", triage={"severity": "urgent", "priority": 2}),
            decision("filed", triage={"severity": "high", "priority": "soon"}),
            decision("filed", triage={"severity": "major", "priority": 2}),
            decision("filed", triage={"severity": "minor", "priority": 2}),
            decision("filed", triage={"severity": "high", "priority": 0}),
            decision("filed", triage={"severity": "high", "priority": True}),
            decision("filed", triage={"severity": "high", "priority": "2"}),
            decision("filed", triage={"severity": "high; rm -rf", "priority": 2}),
        ],
    )
    def test_a_malformed_decision_writes_nothing(self, tmp_path: Path, verdict: Dict[str, JsonValue]) -> None:
        after = run_links(tmp_path, triage_world(), verdict)
        assert after.result.returncode != 0
        assert not after.writes()

    def test_a_decision_with_missing_keys_writes_nothing(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(), {"issue": 7})
        assert after.result.returncode != 0
        assert not after.writes()

    def test_a_failing_gh_call_exits_non_zero(self, tmp_path: Path) -> None:
        after = run_links(tmp_path, triage_world(numbers=[9]), decision("filed", triage=SET))
        assert after.result.returncode != 0
