from __future__ import annotations

import shutil
from typing import ClassVar, List

import pytest

from erp_harness.models.json_types import JsonTypes
from tests.infra.helm.devops.database.helpers import DatabaseChart


@pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
class TestDatabaseNetworkPolicies:
    CHART: ClassVar[DatabaseChart] = DatabaseChart()
    DNS_PORTS: ClassVar[List[JsonTypes.Object]] = [
        {"protocol": "UDP", "port": 53},
        {"protocol": "TCP", "port": 53},
    ]

    def spec(self, documents: List[JsonTypes.Object], name: str) -> JsonTypes.Object:
        return self.CHART.find(documents, "NetworkPolicy", name)["spec"]  # type: ignore[return-value]

    def matches(self, selector: JsonTypes.Object, labels: JsonTypes.Object) -> bool:
        return all(labels.get(key) == value for key, value in selector["matchLabels"].items())  # type: ignore[attr-defined,index]

    def labels(self, pod: JsonTypes.Object) -> JsonTypes.Object:
        return pod["metadata"]["labels"]  # type: ignore[index,return-value]

    def test_the_database_policy_selects_only_the_database_pods(self) -> None:
        documents = self.CHART.render()
        selector = self.spec(documents, DatabaseChart.DATABASE)["podSelector"]  # type: ignore[index]
        assert selector["matchLabels"]  # type: ignore[index]
        assert self.matches(selector, self.labels(self.CHART.database_pod(documents)))  # type: ignore[arg-type]
        assert not self.matches(selector, self.labels(self.CHART.service_pod(documents)))  # type: ignore[arg-type]

    def test_the_database_policy_has_both_types_and_no_egress_rule(self) -> None:
        spec = self.spec(self.CHART.render(), DatabaseChart.DATABASE)
        assert spec["policyTypes"] == ["Ingress", "Egress"]
        assert not spec.get("egress")

    def test_the_database_policy_admits_the_service_pods_on_the_database_port_alone(self) -> None:
        documents = self.CHART.render()
        rules = self.spec(documents, DatabaseChart.DATABASE)["ingress"]
        assert len(rules) == 1  # type: ignore[arg-type]
        rule = rules[0]  # type: ignore[index]
        assert len(rule["from"]) == 1
        peer = rule["from"][0]
        assert list(peer) == ["podSelector"]
        assert self.matches(peer["podSelector"], self.labels(self.CHART.service_pod(documents)))
        assert rule["ports"] == [{"protocol": "TCP", "port": DatabaseChart.PORT}]

    def test_the_service_policy_has_two_egress_rules_dns_then_the_database(self) -> None:
        documents = self.CHART.render()
        rules = self.spec(documents, DatabaseChart.NAME)["egress"]
        assert len(rules) == 2  # type: ignore[arg-type]
        assert rules[0] == {"ports": self.DNS_PORTS}  # type: ignore[index]
        rule = rules[1]  # type: ignore[index]
        assert rule["ports"] == [{"protocol": "TCP", "port": DatabaseChart.PORT}]
        assert len(rule["to"]) == 1
        assert self.matches(rule["to"][0]["podSelector"], self.labels(self.CHART.database_pod(documents)))

    def test_the_service_ingress_is_unchanged(self) -> None:
        rules = self.spec(self.CHART.render(), DatabaseChart.NAME)["ingress"]
        assert rules == [  # type: ignore[comparison-overlap]
            {
                "from": [{"namespaceSelector": {"matchLabels": {"kubernetes.io/metadata.name": "runners"}}}],
                "ports": [{"protocol": "TCP", "port": 8000}],
            }
        ]

    def test_the_port_of_the_values_reaches_both_policies(self) -> None:
        documents = self.CHART.render("--set", "database.port=6432")
        database = self.spec(documents, DatabaseChart.DATABASE)["ingress"][0]  # type: ignore[index]
        service = self.spec(documents, DatabaseChart.NAME)["egress"][1]  # type: ignore[index]
        assert self.CHART.tcp_ports(database) == [6432]
        assert self.CHART.tcp_ports(service) == [6432]

    def test_with_an_external_server_the_database_policy_is_absent(self) -> None:
        documents = self.CHART.render(*self.CHART.external())
        policies = self.CHART.of_kind(documents, "NetworkPolicy")
        assert [policy["metadata"]["name"] for policy in policies] == [DatabaseChart.NAME]  # type: ignore[index]

    def test_with_an_external_server_the_second_egress_rule_goes_to_the_given_peers(self) -> None:
        documents = self.CHART.render(*self.CHART.external(), "--set", "database.port=6432")
        rules = self.spec(documents, DatabaseChart.NAME)["egress"]
        assert len(rules) == 2  # type: ignore[arg-type]
        assert rules[0] == {"ports": self.DNS_PORTS}  # type: ignore[index]
        assert rules[1]["to"] == [{"ipBlock": {"cidr": DatabaseChart.EXTERNAL_CIDR}}]  # type: ignore[index]
        assert rules[1]["ports"] == [{"protocol": "TCP", "port": 6432}]  # type: ignore[index]

    def test_a_host_without_peers_makes_helm_fail_naming_database_peers(self) -> None:
        result = self.CHART.run("--set", f"database.host={DatabaseChart.EXTERNAL_HOST}")
        assert result.returncode != 0
        assert "database.peers" in result.stderr
