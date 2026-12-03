from __future__ import annotations

import json
import re
from pathlib import Path
from typing import ClassVar, List, Tuple

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


class TestRunnersScaleSetValues:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[4]
    RUNNERS: ClassVar[Path] = ROOT / "infra" / "helm" / "runners"
    SCALE_SET: ClassVar[Path] = RUNNERS / "values" / "runner-scale-set.yaml"
    CONTROLLER: ClassVar[Path] = RUNNERS / "values" / "controller.yaml"
    CHART: ClassVar[Path] = RUNNERS / "Chart.yaml"
    CHART_VALUES: ClassVar[Path] = RUNNERS / "values.yaml"
    HARNESS: ClassVar[Path] = ROOT / ".claude" / "harness.json"
    PROXY_HOST: ClassVar[str] = "runners-egress-proxy.arc-runners.svc.cluster.local"
    RUNNER_IMAGE: ClassVar[str] = "ghcr.io/actions/actions-runner"
    VERSION: ClassVar[re.Pattern[str]] = re.compile(r"^\d+\.\d+\.\d+$")
    CREDENTIAL_WORDS: ClassVar[Tuple[str, ...]] = ("password", "token", "privatekey")

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self, path: Path) -> JsonTypes.Object:
        with path.open(encoding="utf-8") as handle:
            loaded = yaml.safe_load(handle)
        assert isinstance(loaded, dict)
        return loaded

    def _scale_set(self) -> JsonTypes.Object:
        return self._load(self.SCALE_SET)

    def _owner(self) -> str:
        with self.HARNESS.open(encoding="utf-8") as handle:
            repo = json.load(handle)["repo"]
        return str(repo).split("/")[0]

    def _proxy_url(self) -> str:
        port = self._load(self.CHART_VALUES)["egressProxy"]["port"]  # type: ignore[index]
        return f"http://{self.PROXY_HOST}:{port}"

    def _runner_container(self) -> JsonTypes.Object:
        containers = self._scale_set()["template"]["spec"]["containers"]  # type: ignore[index]
        matching = [item for item in containers if item.get("name") == "runner"]
        assert len(matching) == 1
        return matching[0]

    def _keys(self, node: JsonTypes.Value) -> List[str]:
        found: List[str] = []
        if isinstance(node, dict):
            for key, child in node.items():
                found.append(str(key))
                found.extend(self._keys(child))
        elif isinstance(node, list):
            for child in node:
                found.extend(self._keys(child))
        return found

    def _privileged(self, node: JsonTypes.Value) -> bool:
        if isinstance(node, dict):
            return any(
                (key == "privileged" and child is True) or self._privileged(child) for key, child in node.items()
            )
        if isinstance(node, list):
            return any(self._privileged(child) for child in node)
        return False

    ############################
    # Publicly Exposed Methods #
    ############################

    def test_the_runners_register_at_the_organisation_of_the_repository(self) -> None:
        assert self._scale_set()["githubConfigUrl"] == f"https://github.com/{self._owner()}"

    def test_the_github_config_secret_is_the_name_of_a_secret(self) -> None:
        secret = self._scale_set()["githubConfigSecret"]
        assert isinstance(secret, str)
        assert secret.strip()

    @pytest.mark.parametrize("key", ["runnerGroup", "runnerScaleSetName"])
    def test_the_group_and_the_scale_set_have_a_name(self, key: str) -> None:
        value = self._scale_set()[key]
        assert isinstance(value, str)
        assert value.strip()

    def test_the_scale_set_runs_at_most_one_runner_and_none_when_idle(self) -> None:
        values = self._scale_set()
        assert values["minRunners"] == 0
        assert values["maxRunners"] == 1

    @pytest.mark.parametrize("scheme", ["http", "https"])
    def test_the_proxy_url_points_to_the_egress_proxy(self, scheme: str) -> None:
        assert self._scale_set()["proxy"][scheme]["url"] == self._proxy_url()  # type: ignore[index]

    def test_the_runner_pods_carry_the_runner_role_label(self) -> None:
        labels = self._scale_set()["template"]["metadata"]["labels"]  # type: ignore[index]
        assert labels["simpleerp.io/role"] == "runner"

    def test_the_runner_image_is_pinned_to_a_tag(self) -> None:
        image = str(self._runner_container()["image"])
        name, _, tag = image.rpartition(":")
        assert name == self.RUNNER_IMAGE
        assert tag.strip()
        assert tag != "latest"

    @pytest.mark.parametrize("variable", ["HTTPS_PROXY", "HTTP_PROXY"])
    def test_the_runner_sends_its_traffic_through_the_egress_proxy(self, variable: str) -> None:
        env = {item["name"]: item.get("value") for item in self._runner_container()["env"]}  # type: ignore[attr-defined]
        assert env[variable] == self._proxy_url()

    def test_the_runner_does_not_use_docker_in_docker(self) -> None:
        mode = self._scale_set().get("containerMode")
        if isinstance(mode, dict):
            mode = mode.get("type")
        assert mode != "dind"

    @pytest.mark.parametrize("path", [SCALE_SET, CONTROLLER])
    def test_no_container_is_privileged(self, path: Path) -> None:
        assert not self._privileged(self._load(path))

    def test_the_controller_service_account_lives_in_arc_systems(self) -> None:
        assert self._scale_set()["controllerServiceAccount"]["namespace"] == "arc-systems"  # type: ignore[index]

    def test_the_controller_watches_only_the_runners_namespace(self) -> None:
        assert self._load(self.CONTROLLER)["flags"]["watchSingleNamespace"] == "arc-runners"  # type: ignore[index]

    def test_the_chart_pins_one_version_for_both_upstream_charts(self) -> None:
        annotations = self._load(self.CHART)["annotations"]
        version = annotations["simpleerp.io/arc-chart-version"]  # type: ignore[index]
        assert isinstance(version, str)
        assert self.VERSION.match(version)

    @pytest.mark.parametrize("path", [SCALE_SET, CONTROLLER])
    def test_no_key_is_named_like_a_credential(self, path: Path) -> None:
        keys = [key.lower() for key in self._keys(self._load(path))]
        offending = [key for key in keys if any(word in key for word in self.CREDENTIAL_WORDS)]
        assert offending == []

    def test_a_non_root_runner_has_a_numeric_user_other_than_root(self) -> None:
        context = self._runner_container()["securityContext"]
        assert context["runAsNonRoot"] is True  # type: ignore[index]
        user = context["runAsUser"]  # type: ignore[index]
        assert isinstance(user, int)
        assert not isinstance(user, bool)
        assert user != 0
