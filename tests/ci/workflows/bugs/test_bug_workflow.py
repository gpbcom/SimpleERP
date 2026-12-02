from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, Set

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import ROOT, WORKFLOWS, jobs, runs, steps, triggers, workflow, workflow_paths

NAME = "bug.yml"


class TestBugWorkflow:
    LABEL: ClassVar[str] = "USER-REPORTED-BUG"
    AGENTS: ClassVar[str] = ".github/prompts/bugs"
    SCRIPTS: ClassVar[List[str]] = [
        ".github/scripts/bugs/reproduction_record.py",
        ".github/scripts/bugs/bug_comment.py",
    ]
    FILES: ClassVar[List[str]] = [
        "reproduce.md",
        "root-cause.md",
        "masked-copy.mcp.json",
        "reproduction.schema.json",
        "cause.schema.json",
    ]
    FORBIDDEN_TOOLS: ClassVar[List[str]] = [
        "Bash",
        "Edit",
        "Write",
        "MultiEdit",
        "NotebookEdit",
        "WebFetch",
        "WebSearch",
    ]
    READ_TOOLS: ClassVar[Set[str]] = {"Read", "Grep", "Glob"}
    MASKED_COPY: ClassVar[str] = "mcp__masked-copy"
    INJECTABLE: ClassVar[List[str]] = ["${{ github.event", "${{ inputs.", "${{ needs.", "${{ vars.", "${{ secrets."]

    def job(self, name: str) -> Dict[str, JsonValue]:
        return dict(jobs(NAME)[name])

    def reusable(self) -> str:
        """Return the file name of T1.04's reusable workflow, found by what it is and what it runs."""
        found: List[str] = []
        for path in workflow_paths():
            text = path.read_text(encoding="utf-8")
            if "workflow_call" in triggers(path.name) and "anthropics/claude-code-action" in text:
                found.append(path.name)
        assert len(found) == 1, f"Expected one reusable agent workflow, found {found}."
        return found[0]

    def offered(self) -> Dict[str, Dict[str, JsonValue]]:
        inputs = triggers(self.reusable())["workflow_call"]["inputs"]
        assert isinstance(inputs, dict)
        return {str(key): dict(value) for key, value in inputs.items() if isinstance(value, dict)}

    def passed(self, name: str) -> Dict[str, JsonValue]:
        given = self.job(name).get("with", {})
        assert isinstance(given, dict)
        return dict(given)

    def needs(self, name: str) -> Set[str]:
        given = self.job(name).get("needs", [])
        if isinstance(given, str):
            return {given}
        assert isinstance(given, list)
        return {str(item) for item in given}

    def given_text(self, name: str) -> str:
        return "\n".join(str(value) for value in self.passed(name).values())

    def tool_lists(self, name: str) -> List[List[str]]:
        """Return each comma separated list of tools the job restricts the agent to."""
        values: List[str] = []
        for key, value in self.passed(name).items():
            if "tool" in key.lower() and key != "extra_allowed_tools":
                values.append(str(value))
        values += re.findall(r'--(?:allowedTools|tools)\s+"([^"]*)"', self.given_text(name))
        return [[tool.strip() for tool in value.split(",") if tool.strip()] for value in values]

    def every_tool(self, name: str) -> List[str]:
        tools = [tool for given in self.tool_lists(name) for tool in given]
        extra = str(self.passed(name).get("extra_allowed_tools", ""))
        return tools + [tool.strip() for tool in extra.split(",") if tool.strip()]

    def test_the_only_trigger_is_an_issue_being_labelled(self) -> None:
        assert triggers(NAME) == {"issues": {"types": ["labeled"]}}

    def test_prepare_is_the_first_job_and_runs_only_for_the_bug_label(self) -> None:
        assert next(iter(jobs(NAME))) == "prepare"
        condition = str(self.job("prepare").get("if"))
        assert "github.event.label.name" in condition
        assert self.LABEL in condition

    def test_the_jobs_are_prepare_reproduce_root_cause_and_report(self) -> None:
        assert list(jobs(NAME)) == ["prepare", "reproduce", "root-cause", "report"]

    @pytest.mark.parametrize("name", ["reproduce", "root-cause", "report"])
    def test_every_other_job_needs_prepare_directly_or_through_another_job(self, name: str) -> None:
        reached: Set[str] = set()
        pending = [name]
        while pending:
            for needed in self.needs(pending.pop()):
                if needed not in reached:
                    reached.add(needed)
                    pending.append(needed)
        assert "prepare" in reached

    def test_the_workflow_level_permissions_are_read_only(self) -> None:
        assert workflow(NAME).get("permissions") == {"contents": "read"}

    @pytest.mark.parametrize("name", ["prepare", "reproduce", "root-cause", "report"])
    def test_no_job_has_contents_write(self, name: str) -> None:
        permissions = self.job(name).get("permissions", {})
        assert permissions != "write-all"
        if isinstance(permissions, dict):
            assert permissions.get("contents") != "write"

    @pytest.mark.parametrize("name", ["prepare", "reproduce", "root-cause"])
    def test_only_the_report_job_has_issues_write(self, name: str) -> None:
        permissions = self.job(name).get("permissions", {})
        assert permissions != "write-all"
        if isinstance(permissions, dict):
            assert permissions.get("issues") != "write"

    def test_the_report_job_has_issues_write(self) -> None:
        permissions = self.job("report").get("permissions")
        assert isinstance(permissions, dict)
        assert permissions.get("issues") == "write"

    @pytest.mark.parametrize("name", ["reproduce", "root-cause"])
    def test_the_agent_jobs_call_the_reusable_agent_workflow_of_the_pipeline(self, name: str) -> None:
        assert self.job(name).get("uses") == f"./.github/workflows/{self.reusable()}"
        assert "steps" not in self.job(name)

    @pytest.mark.parametrize("name", ["reproduce", "root-cause"])
    def test_the_agent_jobs_pass_only_inputs_the_reusable_workflow_declares(self, name: str) -> None:
        extra = set(self.passed(name)) - set(self.offered())
        assert not extra, f"The reusable workflow declares no input {sorted(extra)}."

    @pytest.mark.parametrize("name", ["reproduce", "root-cause"])
    def test_the_agent_jobs_pass_every_required_input(self, name: str) -> None:
        required = {key for key, body in self.offered().items() if body.get("required") is True}
        missing = required - set(self.passed(name))
        assert not missing, f"The {name} job does not pass {sorted(missing)}."

    @pytest.mark.parametrize(
        ("name", "prompt", "schema"),
        [
            ("reproduce", "reproduce.md", "reproduction.schema.json"),
            ("root-cause", "root-cause.md", "cause.schema.json"),
        ],
    )
    def test_each_agent_job_gives_its_prompt_and_its_result_schema(self, name: str, prompt: str, schema: str) -> None:
        text = str(self.job(name))
        assert f"{self.AGENTS}/{prompt}" in text
        assert f"{self.AGENTS}/{schema}" in text

    def test_reproduce_gives_the_masked_copy_mcp_config(self) -> None:
        text = self.given_text("reproduce")
        assert re.search(rf"--mcp-config\s+\S*{re.escape(self.AGENTS)}/masked-copy\.mcp\.json", text)

    def test_root_cause_has_no_mcp_config(self) -> None:
        assert "--mcp-config" not in str(self.job("root-cause"))
        assert "mcp.json" not in str(self.job("root-cause"))

    def test_reproduce_allows_only_the_masked_copy_and_the_read_only_tools(self) -> None:
        assert self.tool_lists("reproduce"), "The reproduce job must restrict its tools."
        assert set(self.every_tool("reproduce")) == {self.MASKED_COPY} | self.READ_TOOLS

    def test_root_cause_allows_only_the_read_only_tools(self) -> None:
        assert self.tool_lists("root-cause"), "The root-cause job must restrict its tools."
        assert set(self.every_tool("root-cause")) == self.READ_TOOLS

    @pytest.mark.parametrize("name", ["reproduce", "root-cause"])
    @pytest.mark.parametrize("tool", FORBIDDEN_TOOLS)
    def test_the_agent_jobs_allow_no_write_web_or_shell_tool(self, name: str, tool: str) -> None:
        assert self.tool_lists(name), f"The {name} job must restrict its tools."
        for given in self.every_tool(name):
            assert not re.match(rf"{tool}\b", given), given

    def test_root_cause_needs_reproduce_and_runs_only_when_it_is_reproduced(self) -> None:
        assert "reproduce" in self.needs("root-cause")
        condition = str(self.job("root-cause").get("if"))
        assert "needs.reproduce" in condition
        assert "reproduced" in condition

    def test_report_needs_reproduce_and_root_cause(self) -> None:
        assert {"reproduce", "root-cause"} <= self.needs("report")

    def test_report_runs_whatever_their_result_once_prepare_passed(self) -> None:
        condition = str(self.job("report").get("if"))
        assert "always()" in condition
        assert "needs.prepare.result" in condition
        assert "success" in condition

    def test_report_records_then_comments_and_uploads_the_record(self) -> None:
        text = runs(NAME, "report")
        positions = [text.find(f"python3 {script}") for script in self.SCRIPTS]
        assert all(position != -1 for position in positions), positions
        assert positions == sorted(positions)
        uploads = [str(step.get("uses", "")) for step in steps(NAME, "report")]
        assert any(use.startswith("actions/upload-artifact@") for use in uploads)

    @pytest.mark.parametrize("expression", INJECTABLE)
    def test_no_run_interpolates_the_issue_text_it_reaches_the_steps_through_env(self, expression: str) -> None:
        for job in jobs(NAME):
            for step in steps(NAME, job):
                assert expression not in str(step.get("run", "")), f"{job}: {step.get('name')}"

    def test_every_file_the_workflow_names_exists(self) -> None:
        text = (WORKFLOWS / NAME).read_text(encoding="utf-8")
        named = set(re.findall(r"\.github/(?:agents|scripts)/bugs/[\w.-]+", text))
        named |= set(self.SCRIPTS)
        named |= {f"{self.AGENTS}/{file}" for file in self.FILES}
        for path in sorted(named):
            assert (ROOT / path).is_file(), path

    def test_prepare_fills_the_company_of_the_run_from_a_variable_through_env(self) -> None:
        step = next(s for s in steps(NAME, "prepare") if s.get("id") == "prompts")
        env = step["env"]
        assert isinstance(env, dict)
        assert "vars.MASKED_COPY_COMPANY" in str(env["MASKED_COPY_COMPANY"])
        assert "{{COMPANY}}" in str(step["run"])
        assert "vars.MASKED_COPY_COMPANY" not in str(step["run"])
