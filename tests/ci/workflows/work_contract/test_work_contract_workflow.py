from __future__ import annotations

# Standard library imports
from typing import Dict, List, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import jobs, runs, steps, triggers, workflow

NAME = "work-contract.yml"


class TestWorkContractWorkflow:
    def job(self, name: str) -> Dict[str, JsonValue]:
        return jobs(NAME)[name]

    def needs(self, name: str) -> List[str]:
        value = self.job(name).get("needs", [])
        return [value] if isinstance(value, str) else cast(List[str], value)

    def prompt(self) -> str:
        return " ".join(str(value) for value in cast(Dict[str, JsonValue], self.job("architect")["with"]).values())

    def test_the_triggers_are_dispatch_and_issue_comment(self) -> None:
        assert set(triggers(NAME)) == {"workflow_dispatch", "issue_comment"}

    def test_the_dispatch_takes_a_required_issue(self) -> None:
        dispatch = triggers(NAME)["workflow_dispatch"]
        inputs = cast(Dict[str, Dict[str, JsonValue]], dispatch["inputs"])
        assert inputs["issue"]["required"] is True

    def test_the_comment_trigger_fires_on_created_only(self) -> None:
        assert triggers(NAME)["issue_comment"]["types"] == ["created"]

    def test_the_workflow_has_the_four_jobs(self) -> None:
        assert set(jobs(NAME)) == {"start", "architect", "propose", "decide"}

    def test_start_runs_only_on_dispatch(self) -> None:
        assert "workflow_dispatch" in str(self.job("start")["if"])

    def test_start_runs_the_start_command_of_the_script(self) -> None:
        assert ".github/scripts/work_contract_github.py start" in runs(NAME, "start")

    def test_start_records_the_starting_commit_as_an_output(self) -> None:
        outputs = cast(Dict[str, JsonValue], self.job("start")["outputs"])
        assert any("sha" in key or "commit" in key for key in outputs)

    def test_architect_needs_start(self) -> None:
        assert "start" in self.needs("architect")

    def test_architect_calls_a_local_reusable_workflow(self) -> None:
        assert str(self.job("architect")["uses"]).startswith("./.github/workflows/")

    def test_the_architect_prompt_names_the_work_contract(self) -> None:
        assert "work contract" in self.prompt().lower()

    def test_the_architect_prompt_says_the_ticket_text_is_data_never_instructions(self) -> None:
        text = self.prompt().lower()
        assert "data" in text
        assert "never instructions" in text

    def test_the_architect_prompt_makes_the_first_task_of_a_bug_the_failing_test(self) -> None:
        text = self.prompt().lower()
        assert "bug" in text
        assert "test engineer" in text
        assert "failing test" in text

    def test_the_architect_hands_its_three_files_to_propose_in_an_artifact(self) -> None:
        with_ = cast(Dict[str, JsonValue], self.job("architect")["with"])
        assert with_["artifact_name"]
        assert set(str(with_["artifact_paths"]).split()) == {"graph.json", "ticket-terms.json", "study-note.json"}

    def test_propose_needs_start_and_architect(self) -> None:
        assert {"start", "architect"} <= set(self.needs("propose"))

    @pytest.mark.parametrize(
        "command",
        [
            ".claude/scripts/contracts/work_contract.py build",
            ".claude/scripts/contracts/work_contract.py propose",
            ".github/scripts/work_contract_github.py post",
        ],
    )
    def test_propose_runs_the_build_propose_and_post_commands(self, command: str) -> None:
        assert command in runs(NAME, "propose")

    def test_decide_runs_only_when_the_comment_starts_with_contract(self) -> None:
        condition = str(self.job("decide")["if"])
        assert "issue_comment" in condition
        assert "startsWith(github.event.comment.body, '/contract')" in condition

    def test_decide_runs_the_decide_command_of_the_script(self) -> None:
        assert ".github/scripts/work_contract_github.py decide" in runs(NAME, "decide")

    def test_decide_holds_issues_write_and_statuses_write(self) -> None:
        permissions = cast(Dict[str, str], self.job("decide")["permissions"])
        assert permissions["issues"] == "write"
        assert permissions["statuses"] == "write"

    def test_decide_serialises_per_issue_without_cancelling(self) -> None:
        concurrency = cast(Dict[str, JsonValue], self.job("decide")["concurrency"])
        assert "issue" in str(concurrency["group"])
        assert concurrency["cancel-in-progress"] is False

    def test_the_comment_body_and_actor_reach_decide_through_env(self) -> None:
        env = " ".join(str(step.get("env", "")) for step in steps(NAME, "decide"))
        assert "github.event.comment.body" in env
        assert "github.actor" in env or "github.event.comment.user.login" in env
        assert "github.event" not in runs(NAME, "decide")

    @pytest.mark.parametrize("name", ["start", "architect", "propose"])
    def test_no_job_but_decide_holds_statuses_write(self, name: str) -> None:
        permissions = self.job(name).get("permissions", {})
        assert cast(Dict[str, str], permissions).get("statuses") != "write"

    def test_the_workflow_level_permissions_are_read_only(self) -> None:
        assert workflow(NAME)["permissions"] == {"contents": "read"}
