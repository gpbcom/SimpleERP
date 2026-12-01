from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import WORKFLOWS, jobs, runs, steps, triggers, workflow_paths

NAME = "revisions.yml"


class TestRevisionsWorkflow:
    OUTPUTS: ClassVar[List[str]] = [
        "decision",
        "number",
        "kind",
        "maintainer",
        "decided_at",
        "reason",
        "request",
        "branch",
        "pull_request",
        "head_sha",
        "comment_url",
    ]
    FORBIDDEN: ClassVar[List[str]] = [
        "gh pr merge",
        "automerge",
        "--admin",
        "needs-maintainer-approval",
    ]
    FORBIDDEN_PATTERNS: ClassVar[List[str]] = [
        r"pulls/[^\s/]+/merge",
        r"gh\s+pr\s+review[^\n]*--approve",
    ]

    def job(self, name: str) -> Dict[str, JsonValue]:
        return dict(jobs(NAME)[name])

    def text(self) -> str:
        return (WORKFLOWS / NAME).read_text(encoding="utf-8")

    def needs(self, name: str) -> List[str]:
        value = self.job(name).get("needs", [])
        if isinstance(value, str):
            return [value]
        if isinstance(value, list):
            return [str(item) for item in value]
        return []

    def reusable(self) -> str:
        uses = str(self.job("revise")["uses"])
        assert re.fullmatch(r"\./\.github/workflows/[\w.-]+\.yml", uses), uses
        return uses.rsplit("/", 1)[1]

    def test_the_only_trigger_is_a_created_issue_comment(self) -> None:
        assert triggers(NAME) == {"issue_comment": {"types": ["created"]}}

    def test_the_gate_runs_on_a_github_hosted_runner(self) -> None:
        runner = str(self.job("gate")["runs-on"])
        assert runner.startswith("ubuntu-")
        assert "self-hosted" not in runner

    def test_the_gate_checks_out_the_default_branch(self) -> None:
        checkout = [step for step in steps(NAME, "gate") if str(step.get("uses", "")).startswith("actions/checkout@")]
        assert checkout
        assert "github.event.repository.default_branch" in str(checkout[0].get("with", {}))

    def test_the_gate_runs_the_maintainer_comment_script(self) -> None:
        run = runs(NAME, "gate")
        assert ".github/scripts/revisions/maintainer_comment.py" in run
        assert "--event" in run
        assert "--output" in run

    @pytest.mark.parametrize("output", OUTPUTS)
    def test_the_gate_exposes_each_output(self, output: str) -> None:
        outputs = self.job("gate")["outputs"]
        assert isinstance(outputs, dict)
        assert output in outputs

    def test_the_gate_permissions_are_read_only(self) -> None:
        permissions = self.job("gate").get("permissions")
        assert isinstance(permissions, dict)
        assert permissions
        assert all(value == "read" for value in permissions.values())

    def test_the_record_job_needs_the_gate(self) -> None:
        assert "gate" in self.needs("record")

    def test_the_record_job_runs_for_approve_and_refuse(self) -> None:
        condition = str(self.job("record")["if"])
        assert "approve" in condition
        assert "refuse" in condition

    def test_the_record_job_runs_the_record_approval_script(self) -> None:
        assert ".github/scripts/revisions/record_approval.py" in runs(NAME, "record")

    def test_the_revise_job_needs_the_gate(self) -> None:
        assert "gate" in self.needs("revise")

    def test_the_revise_job_runs_only_for_the_revise_decision(self) -> None:
        condition = str(self.job("revise")["if"])
        assert "decision == 'revise'" in condition
        assert "approve" not in condition
        assert "refuse" not in condition

    def test_the_revise_job_calls_a_local_reusable_workflow_that_exists(self) -> None:
        assert (WORKFLOWS / self.reusable()).is_file()

    def test_the_reusable_workflow_declares_a_prompt_input(self) -> None:
        inputs = triggers(self.reusable())["workflow_call"]["inputs"]
        assert isinstance(inputs, dict)
        assert "prompt" in inputs

    def test_every_key_passed_to_the_reusable_workflow_is_a_declared_input(self) -> None:
        inputs = triggers(self.reusable())["workflow_call"]["inputs"]
        given = self.job("revise").get("with", {})
        assert isinstance(inputs, dict)
        assert isinstance(given, dict)
        assert set(given) <= set(inputs)

    def test_the_revise_job_works_on_the_branch_the_gate_found(self) -> None:
        given = self.job("revise").get("with", {})
        assert isinstance(given, dict)
        assert any("needs.gate.outputs.branch" in str(value) for value in given.values())

    def test_the_revise_job_permissions_are_exactly_contents_read_and_id_token_write(self) -> None:
        assert self.job("revise").get("permissions") == {"contents": "read", "id-token": "write"}

    def test_the_revise_job_passes_only_the_app_private_key(self) -> None:
        secrets = self.job("revise").get("secrets")
        assert secrets != "inherit"
        assert isinstance(secrets, dict)
        assert set(secrets) == {"AGENTS_APP_PRIVATE_KEY"}

    def test_the_revise_job_allows_git_commit_and_push(self) -> None:
        given = self.job("revise").get("with", {})
        assert isinstance(given, dict)
        tools = str(given.get("extra_allowed_tools", ""))
        assert "Bash(git commit:*)" in tools
        assert "Bash(git push:*)" in tools

    def test_the_revise_job_allows_neither_merge_nor_gh(self) -> None:
        given = self.job("revise").get("with", {})
        assert isinstance(given, dict)
        tools = str(given.get("extra_allowed_tools", ""))
        assert "merge" not in tools
        assert "gh" not in tools

    def test_the_revise_prompt_names_the_branch_and_forbids_other_pushes(self) -> None:
        given = self.job("revise").get("with", {})
        assert isinstance(given, dict)
        prompt = str(given.get("stable_prompt", ""))
        assert "needs.gate.outputs.branch" in prompt
        assert "never to another one" in prompt

    def test_the_report_job_needs_the_gate_and_the_revise_job(self) -> None:
        assert {"gate", "revise"} <= set(self.needs("report"))

    def test_the_report_job_runs_always_for_revise_and_stuck(self) -> None:
        condition = str(self.job("report")["if"])
        assert "always()" in condition
        assert "revise" in condition
        assert "stuck" in condition

    def test_the_report_job_runs_the_report_revision_script(self) -> None:
        assert ".github/scripts/revisions/report_revision.py" in runs(NAME, "report")

    @pytest.mark.parametrize("forbidden", FORBIDDEN)
    def test_the_workflow_never_merges_or_approves_with(self, forbidden: str) -> None:
        assert forbidden not in self.text()

    @pytest.mark.parametrize("pattern", FORBIDDEN_PATTERNS)
    def test_the_workflow_never_calls_a_merge_or_an_approval(self, pattern: str) -> None:
        assert re.search(pattern, self.text()) is None

    def test_no_run_holds_a_gate_output_directly(self) -> None:
        for job in jobs(NAME):
            assert "${{ needs.gate.outputs." not in runs(NAME, job), job

    @pytest.mark.parametrize("job", ["record", "report"])
    def test_the_gate_outputs_reach_the_scripts_through_env(self, job: str) -> None:
        used = [step for step in steps(NAME, job) if "needs.gate.outputs." in str(step.get("env", {}))]
        assert used

    @pytest.mark.parametrize("pattern", ["feature/**", "bugfix/**"])
    def test_the_ci_push_trigger_covers_agent_branches(self, pattern: str) -> None:
        branches = triggers("ci.yml")["push"]["branches"]
        assert isinstance(branches, list)
        assert pattern in branches

    def test_the_workflow_is_among_the_workflows(self) -> None:
        assert NAME in [path.name for path in workflow_paths()]
