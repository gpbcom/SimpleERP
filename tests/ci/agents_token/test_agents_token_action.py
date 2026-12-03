from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, List

# Third-party imports
import pytest
import yaml

# First-party imports
from erp_ci.models.json_types import JsonTypes
from tests.ci.workflows.helpers import ROOT


class TestAgentsTokenAction:
    PATH: ClassVar[str] = ".github/actions/agents-token/action.yml"
    MINTER: ClassVar[str] = "actions/create-github-app-token"
    PINNED: ClassVar[re.Pattern[str]] = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")
    VERSION_COMMENT: ClassVar[re.Pattern[str]] = re.compile(r"uses:\s*\S+@[0-9a-f]{40} # v\d+(\.\d+)*$")
    PERMISSIONS: ClassVar[List[str]] = ["permission-contents", "permission-issues", "permission-pull-requests"]

    def action_text(self) -> str:
        return (ROOT / self.PATH).read_text(encoding="utf-8")

    def action(self) -> JsonTypes.Object:
        loaded = yaml.safe_load(self.action_text())
        assert isinstance(loaded, dict)
        return loaded

    def steps(self) -> List[JsonTypes.Object]:
        runs = self.action()["runs"]
        assert isinstance(runs, dict)
        steps = runs["steps"]
        assert isinstance(steps, list)
        return steps

    def minting_steps(self) -> List[JsonTypes.Object]:
        return [step for step in self.steps() if str(step.get("uses", "")).startswith(self.MINTER + "@")]

    def minting_with(self) -> JsonTypes.Object:
        with_ = self.minting_steps()[0]["with"]
        assert isinstance(with_, dict)
        return with_

    def test_the_action_loads_with_a_name_and_a_description(self) -> None:
        action = self.action()
        assert str(action.get("name", "")).strip()
        assert str(action.get("description", "")).strip()

    def test_the_action_is_a_composite_action(self) -> None:
        runs = self.action()["runs"]
        assert isinstance(runs, dict)
        assert runs["using"] == "composite"

    @pytest.mark.parametrize("name", ["app-id", "private-key"])
    def test_the_action_requires_the_app_credentials_as_inputs(self, name: str) -> None:
        inputs = self.action()["inputs"]
        assert isinstance(inputs, dict)
        assert name in inputs
        assert inputs[name]["required"] is True

    def test_the_action_outputs_the_token_of_the_minting_step(self) -> None:
        outputs = self.action()["outputs"]
        assert isinstance(outputs, dict)
        step_id = self.minting_steps()[0]["id"]
        assert outputs["token"]["value"] == "${{ steps." + str(step_id) + ".outputs.token }}"

    def test_exactly_one_step_mints_the_token(self) -> None:
        assert len(self.minting_steps()) == 1

    def test_every_action_used_is_pinned_to_a_full_commit_sha(self) -> None:
        uses = [str(step["uses"]) for step in self.steps() if "uses" in step]
        assert uses
        for reference in uses:
            assert self.PINNED.match(reference), f"{reference} is not pinned to a 40-character commit SHA (DEP-4)."

    def test_every_pinned_action_names_its_version_in_a_comment(self) -> None:
        lines = [line.strip().lstrip("- ").strip() for line in self.action_text().splitlines()]
        used = [line for line in lines if line.startswith("uses:")]
        assert used
        for line in used:
            assert self.VERSION_COMMENT.search(line), f"{line} has no version comment."

    @pytest.mark.parametrize(
        ("key", "expected"),
        [("app-id", "${{ inputs.app-id }}"), ("private-key", "${{ inputs.private-key }}")],
    )
    def test_the_minting_step_takes_the_credentials_from_the_inputs(self, key: str, expected: str) -> None:
        assert self.minting_with()[key] == expected

    @pytest.mark.parametrize(
        ("key", "expected"),
        [("owner", "${{ github.repository_owner }}"), ("repositories", "${{ github.event.repository.name }}")],
    )
    def test_the_token_reaches_this_repository_only(self, key: str, expected: str) -> None:
        assert self.minting_with()[key] == expected

    @pytest.mark.parametrize("key", PERMISSIONS)
    def test_the_token_has_write_on_contents_issues_and_pull_requests(self, key: str) -> None:
        assert self.minting_with()[key] == "write"

    def test_the_token_has_no_other_permission(self) -> None:
        granted = {str(key) for key in self.minting_with() if str(key).startswith("permission-")}
        assert granted == set(self.PERMISSIONS)

    def test_the_token_is_revoked_when_the_job_ends(self) -> None:
        assert str(self.minting_with().get("skip-token-revoke", "false")).lower() != "true"

    @pytest.mark.parametrize("secret", ["inputs.private-key", "steps.", "secrets."])
    def test_no_run_step_prints_a_secret(self, secret: str) -> None:
        for step in self.steps():
            for line in str(step.get("run", "")).splitlines():
                assert not ("echo" in line and secret in line), f"{line} prints {secret}."
