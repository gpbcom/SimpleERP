from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import ClassVar, Dict, List

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


@pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
class TestRunnersNetworkPolicies:
    CHART: ClassVar[Path] = Path(__file__).resolve().parents[4] / "infra" / "helm" / "runners"
    NAMESPACE: ClassVar[str] = "arc-runners"
    ROLE: ClassVar[str] = "simpleerp.io/role"
    NAMESPACE_LABEL: ClassVar[str] = "kubernetes.io/metadata.name"
    NAMES: ClassVar[List[str]] = ["runners-default-deny", "runners-egress-proxy", "runners-runner-egress"]
    DENIED: ClassVar[List[str]] = [
        "10.0.0.0/8",
        "172.16.0.0/12",
        "192.168.0.0/16",
        "169.254.0.0/16",
        "100.64.0.0/10",
    ]
    DNS_PORTS: ClassVar[List[JsonTypes.Object]] = [
        {"protocol": "UDP", "port": 53},
        {"protocol": "TCP", "port": 53},
    ]

    def render(self, *options: str) -> List[JsonTypes.Object]:
        result = subprocess.run(
            ["helm", "template", "runners", str(self.CHART), "--namespace", self.NAMESPACE, *options],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        return [document for document in yaml.safe_load_all(result.stdout) if document]

    def policies(self, *options: str) -> Dict[str, JsonTypes.Object]:
        documents = self.render(*options)
        return {
            str(document["metadata"]["name"]): document  # type: ignore[index]
            for document in documents
            if str(document["kind"]).endswith("NetworkPolicy")
        }

    def spec(self, name: str, *options: str) -> JsonTypes.Object:
        return self.policies(*options)[name]["spec"]  # type: ignore[return-value]

    def tcp(self, port: int) -> JsonTypes.Object:
        return {"protocol": "TCP", "port": port}

    def sorted_ports(self, ports: List[JsonTypes.Object]) -> List[JsonTypes.Object]:
        return sorted(ports, key=lambda entry: (str(entry["protocol"]), str(entry["port"])))

    def dns_peer(self) -> JsonTypes.Object:
        return {
            "namespaceSelector": {"matchLabels": {self.NAMESPACE_LABEL: "kube-system"}},
            "podSelector": {"matchLabels": {"k8s-app": "kube-dns"}},
        }

    def ports_of(self, rule: JsonTypes.Object) -> List[JsonTypes.Object]:
        return self.sorted_ports(rule["ports"])  # type: ignore[arg-type]

    def rule_to(self, rules: List[JsonTypes.Object], peer: JsonTypes.Object) -> JsonTypes.Object:
        matching = [rule for rule in rules if peer in rule.get("to", [])]  # type: ignore[operator]
        assert len(matching) == 1
        return matching[0]

    def test_exactly_three_network_policies_are_rendered_in_the_runners_namespace(self) -> None:
        documents = self.render()
        policies = [document for document in documents if "NetworkPolicy" in str(document["kind"])]
        assert sorted(str(policy["metadata"]["name"]) for policy in policies) == self.NAMES  # type: ignore[index]
        assert {str(policy["kind"]) for policy in policies} == {"NetworkPolicy"}
        assert {str(policy["metadata"]["namespace"]) for policy in policies} == {self.NAMESPACE}  # type: ignore[index]

    def test_the_default_deny_selects_every_pod_and_has_no_rule(self) -> None:
        spec = self.spec("runners-default-deny")
        assert spec["podSelector"] == {}
        assert sorted(spec["policyTypes"]) == ["Egress", "Ingress"]  # type: ignore[type-var,arg-type]
        assert not spec.get("ingress")
        assert not spec.get("egress")

    def test_the_runner_egress_selects_runner_pods_for_egress_only(self) -> None:
        spec = self.spec("runners-runner-egress")
        assert spec["podSelector"] == {"matchLabels": {self.ROLE: "runner"}}
        assert spec["policyTypes"] == ["Egress"]

    def test_a_runner_may_reach_dns_and_the_proxy_and_nothing_else(self) -> None:
        rules: List[JsonTypes.Object] = self.spec("runners-runner-egress")["egress"]  # type: ignore[assignment]
        assert len(rules) == 2
        dns = self.rule_to(rules, self.dns_peer())
        assert self.ports_of(dns) == self.sorted_ports(self.DNS_PORTS)
        proxy = self.rule_to(rules, {"podSelector": {"matchLabels": {self.ROLE: "egress-proxy"}}})
        assert proxy["ports"] == [self.tcp(3128)]

    def test_a_runner_has_no_ip_block_so_it_reaches_nothing_directly(self) -> None:
        rules = self.spec("runners-runner-egress")["egress"]
        assert "ipBlock" not in yaml.safe_dump(rules)

    def test_the_proxy_policy_selects_proxy_pods_for_both_directions(self) -> None:
        spec = self.spec("runners-egress-proxy")
        assert spec["podSelector"] == {"matchLabels": {self.ROLE: "egress-proxy"}}
        assert sorted(spec["policyTypes"]) == ["Egress", "Ingress"]  # type: ignore[type-var,arg-type]

    def test_the_proxy_takes_connections_only_from_runners_and_the_controller_namespace(self) -> None:
        rules: List[JsonTypes.Object] = self.spec("runners-egress-proxy")["ingress"]  # type: ignore[assignment]
        peers = [peer for rule in rules for peer in rule["from"]]  # type: ignore[attr-defined]
        assert sorted(peers, key=str) == sorted(
            [
                {"podSelector": {"matchLabels": {self.ROLE: "runner"}}},
                {"namespaceSelector": {"matchLabels": {self.NAMESPACE_LABEL: "arc-systems"}}},
            ],
            key=str,
        )
        assert all(rule["ports"] == [self.tcp(3128)] for rule in rules)

    def test_the_proxy_reaches_dns_and_the_internet_except_private_ranges_on_443(self) -> None:
        rules: List[JsonTypes.Object] = self.spec("runners-egress-proxy")["egress"]  # type: ignore[assignment]
        assert len(rules) == 2
        dns = self.rule_to(rules, self.dns_peer())
        assert self.ports_of(dns) == self.sorted_ports(self.DNS_PORTS)
        internet = next(rule for rule in rules if rule is not dns)
        peers: List[Dict[str, JsonTypes.Object]] = internet["to"]  # type: ignore[assignment]
        assert len(peers) == 1
        assert peers[0]["ipBlock"]["cidr"] == "0.0.0.0/0"
        assert sorted(peers[0]["ipBlock"]["except"]) == sorted(self.DENIED)  # type: ignore[type-var,arg-type]
        assert internet["ports"] == [self.tcp(443)]

    def test_an_ai_gateway_port_is_allowed_on_the_proxy_egress(self) -> None:
        options = ["--set", "aiGateway.host=gateway.example.org", "--set", "aiGateway.port=8443"]
        rules: List[JsonTypes.Object] = self.spec("runners-egress-proxy", *options)["egress"]  # type: ignore[assignment]
        ports = [entry["port"] for rule in rules for entry in rule["ports"] if entry["protocol"] == "TCP"]  # type: ignore[attr-defined]
        assert 8443 in ports
        assert 443 in ports

    def test_the_proxy_port_is_the_same_in_both_policies(self) -> None:
        options = ["--set", "egressProxy.port=3129"]
        runner: List[JsonTypes.Object] = self.spec("runners-runner-egress", *options)["egress"]  # type: ignore[assignment]
        proxy = self.rule_to(runner, {"podSelector": {"matchLabels": {self.ROLE: "egress-proxy"}}})
        assert proxy["ports"] == [self.tcp(3129)]
        ingress: List[JsonTypes.Object] = self.spec("runners-egress-proxy", *options)["ingress"]  # type: ignore[assignment]
        assert all(rule["ports"] == [self.tcp(3129)] for rule in ingress)
