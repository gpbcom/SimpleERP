from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.draft_pull_request.helpers import SCENARIOS, a_world, pull_request, run_draft, run_scenario


class TestDraftPullRequestNeverMerges:
    @pytest.mark.parametrize("scenario", SCENARIOS)
    def test_no_call_merges_readies_reviews_or_labels_automerge(self, tmp_path: Path, scenario: str) -> None:
        after = run_scenario(tmp_path, scenario)
        assert after.calls or scenario in {"diverged", "failed", "closed"}
        for call in after.calls:
            assert after.verb(call) not in {"pr merge", "pr ready", "pr review"}
            assert "--add-label" not in call
            assert "--auto" not in call

    @pytest.mark.parametrize("scenario", SCENARIOS)
    def test_every_pull_request_it_creates_is_a_draft(self, tmp_path: Path, scenario: str) -> None:
        after = run_scenario(tmp_path, scenario)
        assert all("--draft" in call for call in after.creates())

    def test_an_automerge_label_on_the_pull_request_is_removed_and_reported(self, tmp_path: Path) -> None:
        world = a_world((12, pull_request(labels=("automerge",))))
        after = run_draft(tmp_path, world)
        assert after.result.returncode == 0, after.result.stderr
        assert after.removed_labels() == ["automerge"]
        assert "automerge" in after.result.stderr

    def test_a_pull_request_without_the_label_has_nothing_removed(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world((12, pull_request())))
        assert after.removed_labels() == []
