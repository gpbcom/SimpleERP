from __future__ import annotations

# Standard library imports
from typing import List

# Third-party imports
import yaml

# First-party imports
from tests.ci.github_apps.helpers import WORKFLOWS, allowed_bots, bot_login, load_manifest


class TestAllowedBots:
    def test_exactly_one_bot_is_allowed(self) -> None:
        assert len(allowed_bots()) == 1

    def test_the_allowed_bot_is_the_intake_app(self) -> None:
        assert allowed_bots() == [bot_login(load_manifest("intake"))]

    def test_no_wildcard_is_allowed(self) -> None:
        assert "*" not in allowed_bots()

    def test_the_agents_app_is_not_allowed(self) -> None:
        assert bot_login(load_manifest("agents")) not in allowed_bots()

    def test_every_claude_action_step_allows_exactly_the_list(self) -> None:
        expected = ",".join(allowed_bots())
        found: List[str] = []
        for path in sorted(WORKFLOWS.glob("*.yml")):
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            for job in (data.get("jobs") or {}).values():
                for step in job.get("steps", []):
                    if str(step.get("uses", "")).startswith("anthropics/claude-code-action"):
                        found.append(str(step.get("with", {}).get("allowed_bots")))
        assert all(value == expected for value in found)
