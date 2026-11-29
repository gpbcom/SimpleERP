from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import ROOT, every_uses, jobs, runs, steps, triggers, workflow


class TestSpecChecksWorkflow:
    NAME: ClassVar[str] = "spec-checks.yml"
    TOOLS: ClassVar[str] = "python3 .github/scripts/spec_checks/tool_checks.py"
    STATEMENTS: ClassVar[str] = "python3 .github/scripts/spec_checks/new_statements.py"
    REPORT: ClassVar[str] = "python3 .github/scripts/spec_checks/report.py"
    MARKER: ClassVar[str] = "<!-- spec-check-report -->"
    BACK: ClassVar[str] = "back to the agent"
    INJECTABLE: ClassVar[List[str]] = ["${{ github.event", "${{ inputs.", "${{ github.head_ref"]

    def needs(self, job: str) -> List[str]:
        value = jobs(self.NAME)[job].get("needs")
        if isinstance(value, str):
            return [value]
        return [str(item) for item in cast(List[JsonValue], value or [])]

    def prompt(self, job: str) -> str:
        with_ = cast(Dict[str, JsonValue], jobs(self.NAME)[job].get("with", {}))
        return str(with_.get("prompt", ""))

    def uploads(self, job: str) -> List[Dict[str, JsonValue]]:
        return [
            cast(Dict[str, JsonValue], step.get("with", {}))
            for step in steps(self.NAME, job)
            if str(step.get("uses", "")).startswith("actions/upload-artifact@")
        ]

    def script_step(self, job: str, script: str) -> Dict[str, JsonValue]:
        for step in steps(self.NAME, job):
            if script in str(step.get("run", "")):
                return step
        raise AssertionError(f"No step of {job} runs {script}.")

    def test_it_runs_on_spec_pull_requests_opened_pushed_or_reopened(self) -> None:
        block = triggers(self.NAME)["pull_request"]
        assert sorted(cast(List[str], block["types"])) == ["opened", "reopened", "synchronize"]
        assert block["paths"] == ["docs/specs/**"]

    @pytest.mark.parametrize(
        "condition",
        [
            "github.event.pull_request.head.repo.full_name == github.repository",
            "startsWith(github.event.pull_request.head.ref, 'feature/specs-')",
            "github.event.pull_request.user.login == vars.AGENTS_APP_LOGIN",
        ],
    )
    def test_only_the_agents_own_spec_pull_requests_are_checked(self, condition: str) -> None:
        assert condition in str(jobs(self.NAME)["tools"].get("if", ""))

    def test_the_workflow_level_permissions_are_read_only(self) -> None:
        assert workflow(self.NAME).get("permissions") == {"contents": "read"}

    def test_it_has_the_four_jobs(self) -> None:
        assert sorted(jobs(self.NAME)) == ["ai-checker", "report", "revise", "tools"]

    @pytest.mark.parametrize(
        ("job", "needed"),
        [("ai-checker", ["tools"]), ("report", ["ai-checker", "tools"]), ("revise", ["report"])],
    )
    def test_each_job_waits_for_the_ones_it_reads(self, job: str, needed: List[str]) -> None:
        assert sorted(self.needs(job)) == needed

    def test_the_tools_job_never_runs_for_a_fork_or_a_branch_that_is_not_the_agents(self) -> None:
        condition = str(jobs(self.NAME)["tools"].get("if", ""))
        assert "github.event.pull_request.head.repo.full_name == github.repository" in condition
        assert "feature/specs-" in condition
        assert "head" in condition

    def test_the_tools_job_checks_out_the_whole_history(self) -> None:
        checkouts = [
            step for step in steps(self.NAME, "tools") if str(step.get("uses", "")).startswith("actions/checkout@")
        ]
        assert checkouts
        assert cast(Dict[str, JsonValue], checkouts[0].get("with", {})).get("fetch-depth") == 0

    @pytest.mark.parametrize("script", [TOOLS, STATEMENTS])
    def test_each_script_gets_the_base_and_the_head_through_env(self, script: str) -> None:
        step = self.script_step("tools", script)
        run = str(step["run"])
        assert "--base" in run
        assert "--head" in run
        assert "${{" not in run
        assert cast(Dict[str, JsonValue], step.get("env"))

    def test_the_tools_job_uploads_its_json_as_an_artifact(self) -> None:
        assert self.uploads("tools")

    def test_the_ai_checker_calls_a_local_reusable_workflow_that_exists(self) -> None:
        uses = str(jobs(self.NAME)["ai-checker"].get("uses", ""))
        assert uses.startswith("./.github/workflows/")
        assert (ROOT / uses.removeprefix("./")).is_file()

    @pytest.mark.parametrize("mention", ["decided", "(Proposed)", "findings"])
    def test_the_ai_checker_prompt_mentions(self, mention: str) -> None:
        assert mention in self.prompt("ai-checker")

    def test_the_report_job_runs_even_when_a_job_before_it_failed(self) -> None:
        assert "always()" in str(jobs(self.NAME)["report"].get("if", ""))

    def test_the_report_job_may_write_to_the_pull_request(self) -> None:
        permissions = cast(Dict[str, str], jobs(self.NAME)["report"].get("permissions"))
        assert permissions.get("pull-requests") == "write"

    def test_the_report_job_runs_the_report_script(self) -> None:
        assert self.REPORT in runs(self.NAME, "report")

    def test_the_report_job_uploads_the_spec_check_report_artifact(self) -> None:
        assert [upload.get("name") for upload in self.uploads("report")] == ["spec-check-report"]

    def test_the_report_job_keeps_one_comment_carrying_the_marker(self) -> None:
        text = (ROOT / ".github" / "workflows" / self.NAME).read_text(encoding="utf-8")
        assert self.MARKER in text

    def test_the_report_job_marks_the_pull_request_ready_when_the_checks_passed(self) -> None:
        assert "gh pr ready" in runs(self.NAME, "report")

    def test_the_report_job_puts_the_pull_request_back_to_draft_on_back_to_the_agent(self) -> None:
        assert "gh pr ready --undo" in runs(self.NAME, "report")

    def test_the_report_job_exposes_a_result_output(self) -> None:
        assert "result" in cast(Dict[str, JsonValue], jobs(self.NAME)["report"].get("outputs", {}))

    def test_the_report_job_fails_when_the_result_is_back_to_the_agent(self) -> None:
        assert "exit 1" in runs(self.NAME, "report")
        assert self.BACK in runs(self.NAME, "report")

    def test_the_revise_job_runs_only_on_back_to_the_agent(self) -> None:
        condition = str(jobs(self.NAME)["revise"].get("if", ""))
        assert "needs.report.outputs.result" in condition
        assert self.BACK in condition

    def test_the_revise_job_calls_the_same_reusable_workflow(self) -> None:
        assert jobs(self.NAME)["revise"].get("uses") == jobs(self.NAME)["ai-checker"].get("uses")

    def test_the_revise_prompt_names_the_report_the_branch_and_the_merge_ban(self) -> None:
        prompt = self.prompt("revise")
        assert "spec-check-report" in prompt
        assert "head" in prompt
        assert "never merge" in prompt.lower()

    @pytest.mark.parametrize("job", ["tools", "ai-checker", "report", "revise"])
    def test_no_run_interpolates_an_untrusted_value(self, job: str) -> None:
        for fragment in self.INJECTABLE:
            assert fragment not in runs(self.NAME, job)

    def test_the_workflow_uses_at_least_one_action(self) -> None:
        assert every_uses(self.NAME)
