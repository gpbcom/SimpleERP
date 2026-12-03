from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


@pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
class TestRunnersEgressProxy:
    CHART: ClassVar[Path] = Path(__file__).resolve().parents[4] / "infra" / "helm" / "runners"
    NAME: ClassVar[str] = "runners-egress-proxy"
    ROLE: ClassVar[Dict[str, str]] = {"simpleerp.io/role": "egress-proxy"}
    PORT: ClassVar[int] = 3128
    HOSTS: ClassVar[List[str]] = ["github.com", "*.github.com", "*.githubusercontent.com", "ghcr.io"]
    GATEWAY: ClassVar[str] = "gateway.example.org"

    def render(self, *options: str) -> List[JsonTypes.Object]:
        result = subprocess.run(
            ["helm", "template", "runners", str(self.CHART), "--namespace", "arc-runners", *options],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        return [document for document in yaml.safe_load_all(result.stdout) if document]

    def named(self, documents: List[JsonTypes.Object], kind: str) -> List[JsonTypes.Object]:
        return [
            document
            for document in documents
            if document["kind"] == kind and document["metadata"]["name"] == self.NAME  # type: ignore[index]
        ]

    def only(self, documents: List[JsonTypes.Object], kind: str) -> JsonTypes.Object:
        found = self.named(documents, kind)
        assert len(found) == 1
        return found[0]

    def container(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        deployment = self.only(documents, "Deployment")
        containers = deployment["spec"]["template"]["spec"]["containers"]  # type: ignore[index]
        assert len(containers) == 1
        return containers[0]  # type: ignore[no-any-return]

    def envoy(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        data = self.only(documents, "ConfigMap")["data"]
        return yaml.safe_load(data["envoy.yaml"])  # type: ignore[index,no-any-return]

    def find(self, node: JsonTypes.Value, key: str) -> List[JsonTypes.Value]:
        found: List[JsonTypes.Value] = []
        if isinstance(node, dict):
            for name, child in node.items():
                if name == key:
                    found.append(child)
                found.extend(self.find(child, key))
        elif isinstance(node, list):
            for child in node:
                found.extend(self.find(child, key))
        return found

    def listener_port(self, listener: JsonTypes.Object) -> Optional[int]:
        ports = self.find(listener.get("address"), "port_value")
        return ports[0] if ports else None  # type: ignore[return-value]

    def virtual_hosts(self, documents: List[JsonTypes.Object]) -> List[JsonTypes.Object]:
        config = self.envoy(documents)
        listeners = [
            listener
            for listener in config["static_resources"]["listeners"]  # type: ignore[index]
            if self.listener_port(listener) == self.PORT
        ]
        assert len(listeners) == 1
        hosts: List[JsonTypes.Object] = []
        for group in self.find(listeners[0], "virtual_hosts"):
            hosts.extend(group)  # type: ignore[arg-type]
        return hosts

    def forwarding(self, host: JsonTypes.Object) -> bool:
        routes: List[JsonTypes.Object] = host["routes"]  # type: ignore[assignment]
        return bool(routes) and all(
            "connect_matcher" in route["match"] and "route" in route  # type: ignore[operator]
            for route in routes
        )

    def refusing(self, host: JsonTypes.Object) -> bool:
        routes: List[JsonTypes.Object] = host["routes"]  # type: ignore[assignment]
        return (
            host["domains"] == ["*"]
            and bool(routes)
            and all(route.get("direct_response", {}).get("status") == 403 for route in routes)  # type: ignore[attr-defined]
        )

    def forwarded_domains(self, *options: str) -> List[str]:
        hosts = self.virtual_hosts(self.render(*options))
        domains = [
            str(domain).rsplit(":", 1)[0] if str(domain).rsplit(":", 1)[-1].isdigit() else str(domain)
            for host in hosts
            if self.forwarding(host)
            for domain in host["domains"]  # type: ignore[attr-defined]
        ]
        return sorted(domains)

    def test_one_deployment_one_service_and_one_config_map_carry_the_name(self) -> None:
        documents = self.render()
        for kind in ("Deployment", "Service", "ConfigMap"):
            assert len(self.named(documents, kind)) == 1

    def test_the_service_is_cluster_ip_on_the_proxy_port_selecting_the_proxy(self) -> None:
        spec = self.only(self.render(), "Service")["spec"]
        assert spec.get("type", "ClusterIP") == "ClusterIP"  # type: ignore[attr-defined]
        assert [port["port"] for port in spec["ports"]] == [self.PORT]  # type: ignore[index]
        assert spec["selector"] == self.ROLE  # type: ignore[index]

    def test_the_pod_carries_the_proxy_role(self) -> None:
        template = self.only(self.render(), "Deployment")["spec"]["template"]  # type: ignore[index]
        assert self.ROLE.items() <= template["metadata"]["labels"].items()

    def test_the_image_is_a_pinned_envoy_release(self) -> None:
        image = str(self.container(self.render())["image"])
        repository, _, tag = image.rpartition(":")
        assert repository == "envoyproxy/envoy"
        assert tag not in ("", "latest")

    def test_the_container_is_locked_down(self) -> None:
        context = self.container(self.render())["securityContext"]
        assert context["runAsNonRoot"] is True  # type: ignore[index]
        assert context["allowPrivilegeEscalation"] is False  # type: ignore[index]
        assert context["readOnlyRootFilesystem"] is True  # type: ignore[index]
        assert context["capabilities"]["drop"] == ["ALL"]  # type: ignore[index]

    def test_the_pod_mounts_the_config_map(self) -> None:
        deployment = self.only(self.render(), "Deployment")
        volumes = deployment["spec"]["template"]["spec"]["volumes"]  # type: ignore[index]
        assert self.NAME in [volume.get("configMap", {}).get("name") for volume in volumes]

    def test_the_proxy_listens_on_its_port_and_refuses_everything_else_once(self) -> None:
        hosts = self.virtual_hosts(self.render())
        assert len([host for host in hosts if self.refusing(host)]) == 1

    def test_forwarding_hosts_only_tunnel_connect_requests(self) -> None:
        hosts = self.virtual_hosts(self.render())
        assert [host for host in hosts if self.forwarding(host)]

    def test_the_default_values_forward_to_github_only(self) -> None:
        assert self.forwarded_domains() == sorted(self.HOSTS)

    def test_the_ai_gateway_host_is_added_and_nothing_else(self) -> None:
        domains = self.forwarded_domains("--set", f"aiGateway.host={self.GATEWAY}")
        assert domains == sorted([*self.HOSTS, self.GATEWAY])

    def test_the_allowed_hosts_are_the_values_list(self) -> None:
        domains = self.forwarded_domains("--set", "egressProxy.allowedHosts={example.org}")
        assert domains == ["example.org"]

    def test_the_chart_renders_no_secret(self) -> None:
        assert [document for document in self.render() if document["kind"] == "Secret"] == []
