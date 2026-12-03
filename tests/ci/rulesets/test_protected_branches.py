from __future__ import annotations

# Standard library imports
import json
from pathlib import Path
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest

# First-party imports
from erp_ci.models.json_types import JsonTypes


class TestProtectedBranches:
    RULESET: ClassVar[Path] = Path(__file__).resolve().parents[3] / ".github" / "rulesets" / "protected-branches.json"
    KEYS: ClassVar[List[str]] = ["bypass_actors", "conditions", "enforcement", "name", "rules", "target"]
    RULE_TYPES: ClassVar[List[str]] = ["deletion", "non_fast_forward", "pull_request"]

    def ruleset(self) -> JsonTypes.Object:
        """Read the ruleset body that is sent to the GitHub REST endpoint."""
        return cast(Dict[str, object], json.loads(self.RULESET.read_text(encoding="utf-8")))

    def review_parameters(self) -> JsonTypes.Object:
        """Return the parameters of the pull request rule."""
        rules = cast(List[Dict[str, object]], self.ruleset()["rules"])
        rule = next(item for item in rules if item["type"] == "pull_request")
        return cast(Dict[str, object], rule["parameters"])

    def test_the_ruleset_has_exactly_the_keys_the_api_takes(self) -> None:
        assert sorted(self.ruleset()) == self.KEYS

    def test_the_ruleset_targets_branches_and_is_enforced(self) -> None:
        ruleset = self.ruleset()
        assert ruleset["target"] == "branch"
        assert ruleset["enforcement"] == "active"

    def test_no_actor_can_bypass_the_ruleset(self) -> None:
        assert self.ruleset()["bypass_actors"] == []

    @pytest.mark.parametrize("branch", ["develop", "master"])
    def test_the_branch_is_covered(self, branch: str) -> None:
        conditions = cast(Dict[str, Dict[str, List[str]]], self.ruleset()["conditions"])
        assert f"refs/heads/{branch}" in conditions["ref_name"]["include"]

    def test_only_develop_and_master_are_covered_and_none_excluded(self) -> None:
        conditions = cast(Dict[str, Dict[str, List[str]]], self.ruleset()["conditions"])
        assert sorted(conditions["ref_name"]["include"]) == ["refs/heads/develop", "refs/heads/master"]
        assert conditions["ref_name"]["exclude"] == []

    def test_the_rules_are_deletion_non_fast_forward_and_pull_request_once_each(self) -> None:
        rules = cast(List[Dict[str, object]], self.ruleset()["rules"])
        assert sorted(str(rule["type"]) for rule in rules) == self.RULE_TYPES

    def test_a_maintainer_review_is_required(self) -> None:
        count = self.review_parameters()["required_approving_review_count"]
        assert isinstance(count, int)
        assert not isinstance(count, bool)
        assert count >= 1

    @pytest.mark.parametrize("name", ["dismiss_stale_reviews_on_push", "require_last_push_approval"])
    def test_the_review_flags_that_stop_self_approval_are_on(self, name: str) -> None:
        assert self.review_parameters()[name] is True

    @pytest.mark.parametrize("name", ["require_code_owner_review", "required_review_thread_resolution"])
    def test_the_remaining_required_review_keys_are_present(self, name: str) -> None:
        assert isinstance(self.review_parameters()[name], bool)
