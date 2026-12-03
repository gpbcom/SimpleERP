from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import ClassVar, Dict, List

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


@pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
class TestRunnersHelmTests:
    CHART: ClassVar[Path] = Path(__file__).resolve().parents[4] / "infra" / "helm" / "runners"
    HOOK: ClassVar[str] = "helm.sh/hook"
    REFUSED_POD: ClassVar[str] = "runners-test-egress-refused"
    REACHABLE_POD: ClassVar[str] = "runners-test-github-reachable"
    PROXY_URL: ClassVar[str] = "http://runners-egress-proxy.arc-runners.svc.cluster.local:3128"
    REFUSED_HOST: ClassVar[str] = "example.com"
    OTHER_HOST: ClassVar[str] = "blocked.example.net"
    ALLOWED_URL: ClassVar[str] = "https://api.github.com"
    IMAGE_REPOSITORY: ClassVar[str] = "curlimages/curl"

    def render(self, *options: str) -> List[JsonTypes.Object]:
        result = subprocess.run(
            ["helm", "template", "runners", str(self.CHART), "--namespace", "arc-runners", *options],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        return [document for document in yaml.safe_load_all(result.stdout) if document]

    def pods(self, *options: str) -> Dict[str, JsonTypes.Object]:
        return {
            str(document["metadata"]["name"]): document  # type: ignore[index]
            for document in self.render(*options)
            if document["kind"] == "Pod" and self.HOOK in document["metadata"].get("annotations", {})  # type: ignore[attr-defined]
        }

    def container(self, pod: JsonTypes.Object) -> JsonTypes.Object:
        containers = pod["spec"]["containers"]  # type: ignore[index]
        assert len(containers) == 1
        return containers[0]

    def command(self, pod: JsonTypes.Object) -> str:
        container = self.container(pod)
        parts = [*container.get("command", []), *container.get("args", [])]  # type: ignore[call-overload]
        return " ".join(str(part) for part in parts)

    def test_exactly_two_pods_carry_the_test_hook(self) -> None:
        pods = self.pods()
        assert sorted(pods) == sorted([self.REFUSED_POD, self.REACHABLE_POD])
        for pod in pods.values():
            assert pod["metadata"]["annotations"][self.HOOK] == "test"  # type: ignore[index]

    @pytest.mark.parametrize("name", [REFUSED_POD, REACHABLE_POD])
    def test_a_test_pod_runs_under_the_runners_egress_policy(self, name: str) -> None:
        pod = self.pods()[name]
        assert pod["metadata"]["labels"]["simpleerp.io/role"] == "runner"  # type: ignore[index]

    @pytest.mark.parametrize("name", [REFUSED_POD, REACHABLE_POD])
    def test_a_test_pod_is_never_restarted(self, name: str) -> None:
        assert self.pods()[name]["spec"]["restartPolicy"] == "Never"  # type: ignore[index]

    @pytest.mark.parametrize("name", [REFUSED_POD, REACHABLE_POD])
    def test_a_test_pod_is_replaced_before_each_run(self, name: str) -> None:
        annotations = self.pods()[name]["metadata"]["annotations"]  # type: ignore[index]
        assert "before-hook-creation" in str(annotations["helm.sh/hook-delete-policy"])

    @pytest.mark.parametrize("name", [REFUSED_POD, REACHABLE_POD])
    def test_a_test_pod_uses_a_pinned_curl_image(self, name: str) -> None:
        image = str(self.container(self.pods()[name])["image"])
        repository, _, tag = image.rpartition(":")
        assert repository == self.IMAGE_REPOSITORY
        assert tag not in ("", "latest")

    @pytest.mark.parametrize("name", [REFUSED_POD, REACHABLE_POD])
    def test_a_test_pod_runs_as_non_root(self, name: str) -> None:
        pod = self.pods()[name]
        pod_context = pod["spec"].get("securityContext", {})  # type: ignore[attr-defined]
        container_context = self.container(pod).get("securityContext", {})
        assert pod_context.get("runAsNonRoot") is True or container_context.get("runAsNonRoot") is True  # type: ignore[attr-defined]

    def test_the_refused_pod_asks_for_the_refused_host_through_the_proxy_and_without_it(self) -> None:
        command = self.command(self.pods()[self.REFUSED_POD])
        assert command.count(self.REFUSED_HOST) == 2
        assert self.PROXY_URL in command
        assert "--noproxy" in command

    def test_the_refused_host_comes_from_the_values(self) -> None:
        command = self.command(self.pods("--set", f"tests.refusedHost={self.OTHER_HOST}")[self.REFUSED_POD])
        assert command.count(self.OTHER_HOST) == 2
        assert self.REFUSED_HOST not in command.replace(self.OTHER_HOST, "")

    def test_the_reachable_pod_asks_for_the_allowed_url_through_the_proxy(self) -> None:
        command = self.command(self.pods()[self.REACHABLE_POD])
        assert self.ALLOWED_URL in command
        assert self.PROXY_URL in command
