from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List, Set

# Third-party imports
import pytest

# First-party imports
from tests.ci.github_apps.helpers import allowed_bots
from tests.ci.workflows.helpers import step_using, steps, triggers, with_of

NAME = "agent.yml"
JOB = "run"
CLAUDE = "anthropics/claude-code-action"


class TestAgentClaudeStep:
    EXTRA: ClassVar[str] = "${{ inputs.extra_allowed_tools != '' && format(',{0}', inputs.extra_allowed_tools) || '' }}"
    ALLOWED: ClassVar[Set[str]] = {
        "Read",
        "Glob",
        "Grep",
        "Edit",
        "Write",
        "Bash(uv run pytest:*)",
        "Bash(uv run ruff check:*)",
        "Bash(uv run ruff format --check:*)",
        "Bash(uv run mypy:*)",
        "Bash(pnpm -r run lint)",
        "Bash(pnpm -r run typecheck)",
        "Bash(pnpm -r run test)",
        "Bash(python3 .claude/skills/ticket/scripts/check_ticket.py:*)",
        "Bash(python3 .claude/skills/ticket/scripts/check_plan.py:*)",
        "Bash(python3 .claude/skills/ticket/scripts/spec_ids.py:*)",
        "Bash(python3 .claude/scripts/docs/readmes.py check:*)",
    }

    def uses_positions(self, action: str) -> List[int]:
        return [i for i, step in enumerate(steps(NAME, JOB)) if str(step.get("uses", "")).startswith(action + "@")]

    def claude_args(self) -> str:
        return str(with_of(step_using(NAME, JOB, CLAUDE))["claude_args"])

    def tool_list(self, flag: str) -> List[str]:
        found = re.search(rf'--{flag}\s+"([^"]*)"', self.claude_args())
        assert found, f"claude_args holds no quoted list after --{flag}."
        return [item.strip() for item in found.group(1).replace(self.EXTRA, "").split(",")]

    def test_the_app_token_step_uses_a_pinned_action_and_the_agents_app_credentials(self) -> None:
        step = step_using(NAME, JOB, "actions/create-github-app-token")
        assert re.match(r"actions/create-github-app-token@[0-9a-f]{40}", str(step["uses"]))
        assert step.get("id") == "app-token"
        assert with_of(step)["app-id"] == "${{ vars.AGENTS_APP_ID }}"
        assert with_of(step)["private-key"] == "${{ secrets.AGENTS_APP_PRIVATE_KEY }}"

    def test_the_app_token_is_granted_write_on_contents_issues_and_pull_requests_only(self) -> None:
        granted = with_of(step_using(NAME, JOB, "actions/create-github-app-token"))
        permissions = {key: value for key, value in granted.items() if key.startswith("permission-")}
        assert permissions == {
            "permission-contents": "write",
            "permission-issues": "write",
            "permission-pull-requests": "write",
        }

    @pytest.mark.parametrize(
        "action",
        ["actions/checkout", "astral-sh/setup-uv", "pnpm/action-setup", "actions/setup-node"],
    )
    def test_each_setup_step_uses_a_pinned_action_before_the_claude_step(self, action: str) -> None:
        positions = self.uses_positions(action)
        assert positions, f"No step of {NAME} uses {action}."
        assert positions[0] < self.uses_positions(CLAUDE)[0]
        assert re.match(rf"{re.escape(action)}@[0-9a-f]{{40}}", str(steps(NAME, JOB)[positions[0]]["uses"]))

    def test_node_22_is_set_up_so_that_the_front_end_commands_can_run(self) -> None:
        assert str(with_of(step_using(NAME, JOB, "actions/setup-node"))["node-version"]) == "22"

    def test_exactly_one_step_uses_the_claude_action_and_its_id_is_claude(self) -> None:
        assert len(self.uses_positions(CLAUDE)) == 1
        assert step_using(NAME, JOB, CLAUDE).get("id") == "claude"
        assert re.match(rf"{CLAUDE}@[0-9a-f]{{40}}", str(step_using(NAME, JOB, CLAUDE)["uses"]))

    def test_the_claude_step_runs_with_the_app_token(self) -> None:
        assert with_of(step_using(NAME, JOB, CLAUDE))["github_token"] == "${{ steps.app-token.outputs.token }}"

    def test_the_full_output_of_the_claude_step_is_not_shown(self) -> None:
        assert with_of(step_using(NAME, JOB, CLAUDE))["show_full_output"] in (False, "false")

    def test_the_stable_prompt_comes_first_and_the_prompt_last_so_that_the_stable_part_is_cached(self) -> None:
        prompt = str(with_of(step_using(NAME, JOB, CLAUDE))["prompt"]).strip()
        assert prompt.startswith("${{ inputs.stable_prompt }}")
        assert prompt.count("${{ inputs.prompt }}") == 1
        assert prompt.endswith("${{ inputs.prompt }}")

    def test_only_the_bots_of_allowed_bots_json_may_start_the_agent(self) -> None:
        assert with_of(step_using(NAME, JOB, CLAUDE))["allowed_bots"] == ",".join(allowed_bots())

    @pytest.mark.parametrize(
        "argument",
        [
            "--model ${{ inputs.model }}",
            "--max-turns ${{ inputs.max_turns }}",
            "--max-budget-usd ${{ inputs.max_budget_usd }}",
        ],
    )
    def test_the_model_and_the_limits_come_from_the_inputs(self, argument: str) -> None:
        assert argument in self.claude_args()

    def test_the_allowed_tools_are_exactly_the_agreed_set(self) -> None:
        listed = self.tool_list("allowedTools")
        assert len(listed) == len(set(listed))
        assert set(listed) == self.ALLOWED

    def test_the_extra_tools_input_is_empty_by_default(self) -> None:
        inputs = triggers(NAME)["workflow_call"]["inputs"]
        assert isinstance(inputs, dict)
        extra = inputs["extra_allowed_tools"]
        assert isinstance(extra, dict)
        assert extra["type"] == "string"
        assert extra["required"] is False
        assert extra["default"] == ""

    def test_the_extra_tools_are_appended_to_the_allowed_list_only_when_set(self) -> None:
        listed = re.search(r'--allowedTools\s+"([^"]*)"', self.claude_args())
        assert listed
        assert listed.group(1).endswith(self.EXTRA)
        assert self.claude_args().count("inputs.extra_allowed_tools") == 2
        assert "--disallowedTools" in self.claude_args()

    def test_no_allowed_tool_is_a_bare_bash(self) -> None:
        assert not {"Bash", "Bash(*)"} & set(self.tool_list("allowedTools"))

    def test_web_fetch_and_web_search_are_disallowed_since_only_github_and_the_gateway_are_reachable(self) -> None:
        assert self.tool_list("disallowedTools") == ["WebFetch", "WebSearch"]
