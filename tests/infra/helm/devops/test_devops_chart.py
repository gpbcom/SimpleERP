from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import ClassVar, Dict, List

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


@pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
class TestDevopsChart:
    HELM: ClassVar[Path] = Path(__file__).resolve().parents[4] / "infra" / "helm"
    CHART: ClassVar[Path] = HELM / "charts" / "devops"
    TAG: ClassVar[str] = "abc1234"
    IMAGE: ClassVar[str] = "ghcr.io/gpbcom/simpleerp-devops:abc1234"
    NAME: ClassVar[str] = "simpleerp-devops"
    DATABASE: ClassVar[str] = "simpleerp-devops-database"
    RIGHTS: ClassVar[List[str]] = ["Role", "RoleBinding", "ClusterRole", "ClusterRoleBinding", "Secret"]
    COUNTS: ClassVar[Dict[str, int]] = {
        "Deployment": 1,
        "StatefulSet": 1,
        "Service": 2,
        "ServiceAccount": 1,
        "NetworkPolicy": 2,
        "ConfigMap": 1,
    }

    def render(self, path: Path, *options: str) -> List[JsonTypes.Object]:
        result = subprocess.run(
            ["helm", "template", "simpleerp", str(path), *options],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        return [document for document in yaml.safe_load_all(result.stdout) if document]

    def alone(self, *options: str) -> List[JsonTypes.Object]:
        return self.render(self.CHART, "--set", f"global.image.tag={self.TAG}", *options)

    def of_kind(self, documents: List[JsonTypes.Object], kind: str) -> List[JsonTypes.Object]:
        return [document for document in documents if document["kind"] == kind]

    def named(self, documents: List[JsonTypes.Object], kind: str, name: str) -> JsonTypes.Object:
        return next(
            document
            for document in self.of_kind(documents, kind)
            if document["metadata"]["name"] == name  # type: ignore[index]
        )

    def pod(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        return self.named(documents, "Deployment", self.NAME)["spec"]["template"]["spec"]  # type: ignore[index,return-value]

    def volume(self, documents: List[JsonTypes.Object], name: str) -> JsonTypes.Object:
        volumes = self.pod(documents)["volumes"]
        return next(volume for volume in volumes if volume["name"] == name)  # type: ignore[attr-defined,union-attr]

    def mount(self, documents: List[JsonTypes.Object], name: str) -> JsonTypes.Object:
        mounts = self.pod(documents)["containers"][0]["volumeMounts"]  # type: ignore[index]
        return next(mount for mount in mounts if mount["name"] == name)

    def policy(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        return self.named(documents, "NetworkPolicy", self.NAME)["spec"]  # type: ignore[return-value]

    @pytest.mark.parametrize("kind", sorted(COUNTS))
    def test_the_chart_renders_the_exact_number_of_each_resource(self, kind: str) -> None:
        assert len(self.of_kind(self.alone(), kind)) == self.COUNTS[kind]

    def test_the_chart_renders_eight_resources_in_all(self) -> None:
        assert len(self.alone()) == 8

    def test_the_image_carries_the_commit_tag(self) -> None:
        assert self.pod(self.alone())["containers"][0]["image"] == self.IMAGE  # type: ignore[index]

    @pytest.mark.parametrize("kind", ["Deployment", "Service"])
    def test_the_deployment_and_the_service_are_named_simpleerp_devops(self, kind: str) -> None:
        resource = self.named(self.alone(), kind, self.NAME)
        assert resource["metadata"]["name"] == self.NAME  # type: ignore[index]

    @pytest.mark.parametrize("kind", RIGHTS)
    def test_no_right_on_any_namespace_is_rendered(self, kind: str) -> None:
        assert self.of_kind(self.alone(), kind) == []

    def test_the_pod_uses_the_service_account_and_mounts_no_token(self) -> None:
        documents = self.alone()
        account = self.of_kind(documents, "ServiceAccount")[0]
        pod = self.pod(documents)
        assert pod["serviceAccountName"] == account["metadata"]["name"]  # type: ignore[index]
        assert pod["automountServiceAccountToken"] is False
        assert account["automountServiceAccountToken"] is False

    def test_the_source_is_mounted_read_only_from_an_empty_dir_by_default(self) -> None:
        documents = self.alone()
        assert self.mount(documents, "source")["readOnly"] is True
        assert "emptyDir" in self.volume(documents, "source")

    def test_a_claim_name_mounts_the_source_from_that_claim_still_read_only(self) -> None:
        documents = self.alone("--set", "source.claimName=masked-copy")
        assert self.mount(documents, "source")["readOnly"] is True
        claim = self.volume(documents, "source")["persistentVolumeClaim"]
        assert claim["claimName"] == "masked-copy"  # type: ignore[index]

    def test_the_copies_volume_is_a_writable_empty_dir(self) -> None:
        documents = self.alone()
        assert "emptyDir" in self.volume(documents, "copies")
        assert self.mount(documents, "copies").get("readOnly", False) is False

    def test_the_network_policy_selects_the_pod_for_ingress_and_egress(self) -> None:
        documents = self.alone()
        spec = self.policy(documents)
        labels = self.named(documents, "Deployment", self.NAME)["spec"]["template"]["metadata"]["labels"]  # type: ignore[index]
        assert spec["policyTypes"] == ["Ingress", "Egress"]
        selector = spec["podSelector"]["matchLabels"]  # type: ignore[index]
        assert selector
        assert all(labels[key] == value for key, value in selector.items())

    def test_ingress_comes_only_from_the_runners_namespace_on_the_container_port(self) -> None:
        rules = self.policy(self.alone())["ingress"]
        assert len(rules) == 1  # type: ignore[arg-type]
        rule = rules[0]  # type: ignore[index]
        assert [peer["namespaceSelector"]["matchLabels"] for peer in rule["from"]] == [
            {"kubernetes.io/metadata.name": "runners"}
        ]
        assert [int(port["port"]) for port in rule["ports"]] == [8000]

    def test_the_runners_namespace_follows_its_value(self) -> None:
        documents = self.alone("--set", "networkPolicy.runnersNamespace=agents")
        peer = self.policy(documents)["ingress"][0]["from"][0]  # type: ignore[index]
        assert peer["namespaceSelector"]["matchLabels"] == {"kubernetes.io/metadata.name": "agents"}

    def test_egress_goes_only_to_dns_and_the_database_port(self) -> None:
        rules = self.policy(self.alone())["egress"]
        ports = [(port["protocol"], int(port["port"])) for rule in rules for port in rule["ports"]]  # type: ignore[attr-defined]
        assert sorted(ports) == [("TCP", 53), ("TCP", 5432), ("UDP", 53)]

    def test_the_umbrella_renders_no_devops_resource_by_default(self) -> None:
        documents = self.render(self.HELM, "--set", f"global.image.tag={self.TAG}")
        names = [str(document["metadata"]["name"]) for document in documents]  # type: ignore[index]
        assert [name for name in names if name.startswith(self.NAME)] == []

    def test_the_umbrella_renders_the_devops_resources_when_enabled(self) -> None:
        documents = self.render(self.HELM, "--set", f"global.image.tag={self.TAG}", "--set", "devops.enabled=true")
        for kind in ["Deployment", "Service", "ServiceAccount", "NetworkPolicy"]:
            assert len(self.of_kind(documents, kind)) >= 1
        assert self.NAME in [str(d["metadata"]["name"]) for d in self.of_kind(documents, "Deployment")]  # type: ignore[index]
        names = [str(d["metadata"]["name"]) for d in self.of_kind(documents, "StatefulSet")]  # type: ignore[index]
        assert self.DATABASE in names
