from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import ROOT, jobs, runs, steps, triggers, workflow


class TestAgentDraftPullRequestWorkflow:
    NAME: ClassVar[str] = "agent-draft-pull-request.yml"
    INPUTS: ClassVar[Dict[str, Dict[str, JsonValue]]] = {
        "issue": {"type": "number", "required": True},
        "branch": {"type": "string", "required": True},
        "base": {"type": "string", "required": False, "default": "develop"},
        "run": {"type": "string", "required": True},
        "frontend": {"type": "boolean", "required": False, "default": False},
        "screenshots": {"type": "string", "required": False, "default": ""},
        "artifact": {"type": "string", "required": True},
        "runs-on": {"type": "string", "required": True},
        "app-login": {"type": "string", "required": True},
    }
    FORBIDDEN: ClassVar[List[str]] = [
        "automerge",
        "gh pr merge",
        "gh pr ready",
        "gh pr review",
        "git commit",
        "git push",
    ]

    def call_trigger(self) -> Dict[str, JsonValue]:
        return cast(Dict[str, JsonValue], triggers(self.NAME)["workflow_call"])

    def draft_steps(self) -> List[Dict[str, JsonValue]]:
        return steps(self.NAME, "draft")

    def index_of(self, needle: str) -> int:
        for position, step in enumerate(self.draft_steps()):
            if needle in str(step.get("uses", "")) + str(step.get("run", "")):
                return position
        raise AssertionError(f"No step of {self.NAME} holds {needle}.")

    def test_the_only_trigger_is_workflow_call(self) -> None:
        assert list(triggers(self.NAME)) == ["workflow_call"]

    @pytest.mark.parametrize("name", list(INPUTS))
    def test_each_input_has_its_type_requirement_and_default(self, name: str) -> None:
        inputs = cast(Dict[str, Dict[str, JsonValue]], self.call_trigger()["inputs"])
        declared = inputs[name]
        for key, expected in self.INPUTS[name].items():
            assert declared.get(key, False if key == "required" else None) == expected, name

    def test_there_are_no_other_inputs(self) -> None:
        inputs = cast(Dict[str, JsonValue], self.call_trigger()["inputs"])
        assert sorted(inputs) == sorted(self.INPUTS)

    def test_the_agent_token_secret_is_required(self) -> None:
        secrets = cast(Dict[str, Dict[str, JsonValue]], self.call_trigger()["secrets"])
        assert secrets["agent-token"]["required"] is True

    def test_the_workflow_permissions_are_read_only(self) -> None:
        assert workflow(self.NAME)["permissions"] == {"contents": "read"}

    def test_it_has_one_job_named_draft(self) -> None:
        assert list(jobs(self.NAME)) == ["draft"]

    def test_the_draft_job_is_limited_to_ten_minutes(self) -> None:
        assert jobs(self.NAME)["draft"]["timeout-minutes"] == 10

    def test_the_draft_job_permissions_are_exactly_those_it_needs(self) -> None:
        assert jobs(self.NAME)["draft"]["permissions"] == {
            "contents": "read",
            "pull-requests": "write",
            "issues": "write",
        }

    def test_the_checkout_is_pinned_with_full_history_and_no_credentials(self) -> None:
        step = self.draft_steps()[self.index_of("actions/checkout@")]
        assert re.search(r"@[0-9a-f]{40}$", str(step["uses"]))
        assert cast(Dict[str, JsonValue], step["with"])["fetch-depth"] == 0
        assert cast(Dict[str, JsonValue], step["with"])["persist-credentials"] is False

    def test_the_artifact_download_is_pinned(self) -> None:
        step = self.draft_steps()[self.index_of("actions/download-artifact@")]
        assert re.search(r"@[0-9a-f]{40}$", str(step["uses"]))

    def test_the_steps_run_in_the_contract_order(self) -> None:
        order = [
            self.index_of("actions/checkout@"),
            self.index_of("actions/download-artifact@"),
            self.index_of("run_checkpoint.py load"),
            self.index_of("draft_pull_request.py"),
            self.index_of("run_checkpoint.py mark"),
        ]
        assert order == sorted(order)
        assert len(set(order)) == 5

    def test_the_checkpoint_is_loaded_outside_the_tracked_files(self) -> None:
        assert '--out "$RUNNER_TEMP/' in runs(self.NAME, "draft")

    def test_the_body_is_read_from_outside_the_tracked_files(self) -> None:
        text = runs(self.NAME, "draft")
        assert '--body-file "$RUNNER_TEMP/' in text
        assert "--checkpoint" in text

    def test_the_run_is_marked_finished_at_pull_request_open(self) -> None:
        text = runs(self.NAME, "draft")
        assert "--stage pull_request_open" in text
        assert "--state finished" in text

    def test_the_token_comes_from_the_agent_token_secret(self) -> None:
        tokens = [
            cast(Dict[str, JsonValue], step["env"])["GH_TOKEN"]
            for step in self.draft_steps()
            if "GH_TOKEN" in cast(Dict[str, JsonValue], step.get("env", {}))
        ]
        assert tokens
        assert all("secrets.agent-token" in str(token) for token in tokens)

    def test_every_checkpoint_step_passes_the_app_login(self) -> None:
        checkpoint_steps = [step for step in self.draft_steps() if "run_checkpoint.py" in str(step.get("run", ""))]
        assert len(checkpoint_steps) == 2
        for step in checkpoint_steps:
            env = cast(Dict[str, JsonValue], step["env"])
            assert env["AGENT_APP_LOGIN"] == "${{ inputs.app-login }}"

    def test_no_run_interpolates_an_input(self) -> None:
        assert "${{ inputs." not in runs(self.NAME, "draft")

    @pytest.mark.parametrize("word", FORBIDDEN)
    def test_the_text_never_holds_a_merge_a_commit_or_a_push(self, word: str) -> None:
        assert word not in (ROOT / ".github/workflows" / self.NAME).read_text(encoding="utf-8")
