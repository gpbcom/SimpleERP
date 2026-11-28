from __future__ import annotations

# Standard library imports
from typing import Dict

# Third-party imports
import pytest

# First-party imports
from tests.ci.github_apps.helpers import SECRET_KEYS, harness_repo, keys_at_any_depth, load_manifest

PERMISSIONS: Dict[str, Dict[str, str]] = {
    "agents": {"contents": "write", "issues": "write", "pull_requests": "write"},
    "intake": {"issues": "write"},
}


class TestAppManifests:
    @pytest.mark.parametrize("app", ["agents", "intake"])
    def test_an_app_has_a_name(self, app: str) -> None:
        name = load_manifest(app)["name"]
        assert isinstance(name, str)
        assert name.strip()

    def test_the_two_apps_have_different_names(self) -> None:
        assert load_manifest("agents")["name"] != load_manifest("intake")["name"]

    @pytest.mark.parametrize("app", ["agents", "intake"])
    def test_an_app_points_at_the_repository_of_the_harness(self, app: str) -> None:
        assert load_manifest(app)["url"] == f"https://github.com/{harness_repo()}"

    @pytest.mark.parametrize("app", ["agents", "intake"])
    def test_an_app_is_private(self, app: str) -> None:
        assert load_manifest(app)["public"] is False

    @pytest.mark.parametrize("app", ["agents", "intake"])
    def test_an_app_has_its_webhook_turned_off(self, app: str) -> None:
        hook = load_manifest(app)["hook_attributes"]
        assert isinstance(hook, dict)
        assert hook["active"] is False

    @pytest.mark.parametrize("app", ["agents", "intake"])
    def test_an_app_subscribes_to_no_event(self, app: str) -> None:
        assert load_manifest(app)["default_events"] == []

    @pytest.mark.parametrize("app", ["agents", "intake"])
    def test_an_app_holds_only_the_permissions_it_needs(self, app: str) -> None:
        assert load_manifest(app)["default_permissions"] == PERMISSIONS[app]

    @pytest.mark.parametrize("app", ["agents", "intake"])
    def test_an_app_holds_no_secret_at_any_depth(self, app: str) -> None:
        keys = keys_at_any_depth(load_manifest(app))
        assert [key for key in keys if key in SECRET_KEYS] == []
