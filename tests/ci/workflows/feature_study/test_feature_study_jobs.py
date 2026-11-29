from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import jobs, runs, steps, triggers


class TestFeatureStudyJobs:
    NAME: ClassVar[str] = "feature-study.yml"
    SCRIPT: ClassVar[str] = ".github/scripts/feature_study/study_note.py"
    LABEL: ClassVar[str] = "USER-FEATURE-REQUEST"
    WRITERS: ClassVar[List[str]] = ["note", "answer"]
    WRITE_SCOPES: ClassVar[List[str]] = ["issues", "pull-requests", "contents"]
    PINNED: ClassVar[re.Pattern[str]] = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")
    PINNED_ACTIONS: ClassVar[List[str]] = ["actions/checkout", "actions/download-artifact"]

    def permissions(self, job: str) -> Dict[str, JsonValue]:
        value = jobs(self.NAME)[job].get("permissions")
        assert isinstance(value, dict), f"{job} has no permissions block."
        return cast(Dict[str, JsonValue], value)

    def needs(self, job: str) -> List[str]:
        value = jobs(self.NAME)[job].get("needs")
        if isinstance(value, str):
            return [value]
        return [str(item) for item in cast(List[JsonValue], value or [])]

    def position(self, text: str, needle: str, start: int = 0) -> int:
        found = text.find(needle, start)
        assert found >= 0, f"{needle!r} is missing after offset {start}."
        return found

    def test_the_only_trigger_is_an_issue_being_labelled(self) -> None:
        assert triggers(self.NAME) == {"issues": {"types": ["labeled"]}}

    def test_the_study_job_runs_only_for_the_feature_request_label(self) -> None:
        condition = str(jobs(self.NAME)["study"].get("if", ""))
        assert "github.event.label.name == '" + self.LABEL + "'" in condition

    def test_the_note_job_needs_the_study_job(self) -> None:
        assert "study" in self.needs("note")

    def test_the_note_job_may_write_issues_and_only_read_contents(self) -> None:
        permissions = self.permissions("note")
        assert permissions.get("issues") == "write"
        assert permissions.get("contents") == "read"
        others = {scope: level for scope, level in permissions.items() if scope not in ("issues", "contents")}
        assert "write" not in others.values()

    def test_the_note_job_checks_then_reads_the_outcome_then_renders_then_comments(self) -> None:
        text = runs(self.NAME, "note")
        check = self.position(text, self.SCRIPT + " check")
        outcome = self.position(text, self.SCRIPT + " outcome", check)
        render = self.position(text, self.SCRIPT + " render", outcome)
        comment = self.position(text, "gh issue comment", render)
        assert "--body-file" in text[comment:]

    def test_the_note_check_takes_the_issue_from_an_environment_variable(self) -> None:
        text = runs(self.NAME, "note")
        check_line = next(line for line in text.splitlines() if self.SCRIPT + " check" in line)
        assert "${{" not in check_line
        assert re.search(r"--issue\s+\"?\$\{?[A-Z_]+", check_line)

    @pytest.mark.parametrize("job", WRITERS)
    def test_no_run_step_interpolates_the_event(self, job: str) -> None:
        for step in steps(self.NAME, job):
            assert "${{ github.event" not in str(step.get("run", "")), f"{job}: {step.get('name')}"

    def test_the_note_job_exposes_the_outcome_as_an_output(self) -> None:
        outputs = jobs(self.NAME)["note"].get("outputs")
        assert isinstance(outputs, dict)
        assert "outcome" in outputs

    def test_an_unknown_area_is_tested_before_the_note_is_rendered(self) -> None:
        text = runs(self.NAME, "note")
        outcome = self.position(text, self.SCRIPT + " outcome")
        unknown = self.position(text, "unknown-area", outcome)
        render = self.position(text, self.SCRIPT + " render", outcome)
        assert unknown < render

    def test_an_unknown_area_comments_for_the_maintainers_and_exits_non_zero(self) -> None:
        text = runs(self.NAME, "note")
        outcome = self.position(text, self.SCRIPT + " outcome")
        unknown = self.position(text, "unknown-area", outcome)
        render = self.position(text, self.SCRIPT + " render", outcome)
        branch = text[unknown:render]
        assert "gh issue comment" in branch
        assert re.search(r"exit\s+[1-9]", branch)
        assert self.SCRIPT + " render" not in branch

    def test_the_answer_job_needs_the_note_job(self) -> None:
        assert "note" in self.needs("answer")

    def test_the_answer_job_runs_only_when_the_request_is_already_met(self) -> None:
        condition = str(jobs(self.NAME)["answer"].get("if", ""))
        assert "needs.note.outputs.outcome == 'already-met'" in condition

    def test_the_answer_job_may_write_issues(self) -> None:
        assert self.permissions("answer").get("issues") == "write"

    def test_the_answer_comments_before_it_closes_the_issue_as_not_planned(self) -> None:
        text = runs(self.NAME, "answer")
        answer = self.position(text, self.SCRIPT + " answer")
        comment = self.position(text, "gh issue comment", answer)
        close = self.position(text, "gh issue close", comment)
        assert re.search(r"--reason\s+[\"']not planned[\"']", text[close:])

    @pytest.mark.parametrize("scope", WRITE_SCOPES)
    def test_no_other_job_than_note_and_answer_is_granted_a_write_scope(self, scope: str) -> None:
        for job, body in jobs(self.NAME).items():
            if job in self.WRITERS:
                continue
            permissions = body.get("permissions")
            if isinstance(permissions, dict):
                assert permissions.get(scope) != "write", f"{job} is granted {scope}: write."
            assert permissions != "write-all", job

    @pytest.mark.parametrize("job", WRITERS)
    @pytest.mark.parametrize("action", PINNED_ACTIONS)
    def test_every_checkout_and_download_of_a_writing_job_is_pinned(self, job: str, action: str) -> None:
        for step in steps(self.NAME, job):
            uses = str(step.get("uses", ""))
            if uses.startswith(action + "@"):
                assert self.PINNED.match(uses), f"{job}: {uses} is not pinned to a full commit SHA."
