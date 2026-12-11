from __future__ import annotations

import subprocess
from pathlib import Path
from typing import ClassVar, Dict, List

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


class TestDevopsChart:
    """The tests of the objects that the ``devops`` Helm chart renders, which fail when ``helm`` is not installed.

    Attributes:
        HELM (Path): The folder of the Helm charts.
        CHART (Path): The folder of the ``devops`` chart.
        TAG (str): The image tag the chart is rendered with.
        IMAGE (str): The image the pod must run.
        NAME (str): The name of the rendered service.
        INITDB_ARGS (str): The arguments that initialise the database cluster.
        DATABASE (str): The name of the rendered database.
        RIGHTS (List[str]): The kinds of object that grant rights, which must not be rendered.
        COUNTS (Dict[str, int]): The number of objects of each kind that the chart renders.
    """

    HELM: ClassVar[Path] = Path(__file__).resolve().parents[4] / "infra" / "helm"
    CHART: ClassVar[Path] = HELM / "charts" / "devops"
    TAG: ClassVar[str] = "abc1234"
    IMAGE: ClassVar[str] = "ghcr.io/gpbcom/simpleerp-devops:abc1234"
    NAME: ClassVar[str] = "simpleerp-devops"
    INITDB_ARGS: ClassVar[str] = "--encoding=UTF8 --locale-provider=builtin --locale=C.UTF-8 --builtin-locale=C.UTF-8"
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
        """Render a chart with ``helm template`` and parse its documents.

        Args:
            path (Path): The folder of the chart.
            options (str): The extra arguments of ``helm template``.

        Returns:
            List[JsonTypes.Object]: The non-empty documents of the rendering.
        """
        result = subprocess.run(
            ["helm", "template", "simpleerp", str(path), *options],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        return [document for document in yaml.safe_load_all(result.stdout) if document]

    def alone(self, *options: str) -> List[JsonTypes.Object]:
        """Render the ``devops`` chart alone, with the image tag.

        Args:
            options (str): The extra arguments of ``helm template``.

        Returns:
            List[JsonTypes.Object]: The non-empty documents of the rendering.
        """
        return self.render(self.CHART, "--set", f"global.image.tag={self.TAG}", *options)

    def of_kind(self, documents: List[JsonTypes.Object], kind: str) -> List[JsonTypes.Object]:
        """Keep the documents of one kind.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.
            kind (str): The Kubernetes kind to keep.

        Returns:
            List[JsonTypes.Object]: The documents of that kind.
        """
        return [document for document in documents if document["kind"] == kind]

    def named(self, documents: List[JsonTypes.Object], kind: str, name: str) -> JsonTypes.Object:
        """Find the first document of a kind and a name.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.
            kind (str): The Kubernetes kind to find.
            name (str): The name in the metadata of the document.

        Returns:
            JsonTypes.Object: The document found.
        """
        return next(
            document
            for document in self.of_kind(documents, kind)
            if document["metadata"]["name"] == name  # type: ignore[index]
        )

    def pod(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        """Give the pod spec of the service deployment.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.

        Returns:
            JsonTypes.Object: The pod spec.
        """
        return self.named(documents, "Deployment", self.NAME)["spec"]["template"]["spec"]  # type: ignore[index,return-value]

    def volume(self, documents: List[JsonTypes.Object], name: str) -> JsonTypes.Object:
        """Find a volume of the service pod by name.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.
            name (str): The name of the volume.

        Returns:
            JsonTypes.Object: The volume.
        """
        volumes = self.pod(documents)["volumes"]
        return next(volume for volume in volumes if volume["name"] == name)  # type: ignore[attr-defined,union-attr]

    def mount(self, documents: List[JsonTypes.Object], name: str) -> JsonTypes.Object:
        """Find a volume mount of the first container of the service pod by name.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.
            name (str): The name of the mount.

        Returns:
            JsonTypes.Object: The volume mount.
        """
        mounts = self.pod(documents)["containers"][0]["volumeMounts"]  # type: ignore[index]
        return next(mount for mount in mounts if mount["name"] == name)

    def policy(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        """Give the spec of the network policy of the service.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.

        Returns:
            JsonTypes.Object: The spec of the policy.
        """
        return self.named(documents, "NetworkPolicy", self.NAME)["spec"]  # type: ignore[return-value]

    @pytest.mark.parametrize("kind", sorted(COUNTS))
    def test_the_chart_renders_the_exact_number_of_each_resource(self, kind: str) -> None:
        """Check that the chart renders as many objects of a kind as expected.

        Args:
            kind (str): The Kubernetes kind counted.
        """
        assert len(self.of_kind(self.alone(), kind)) == self.COUNTS[kind]

    def test_the_chart_renders_eight_resources_in_all(self) -> None:
        """Check that the chart renders eight objects in all."""
        assert len(self.alone()) == 8

    def test_the_image_carries_the_commit_tag(self) -> None:
        """Check that the container of the pod runs the image tagged with the commit."""
        assert self.pod(self.alone())["containers"][0]["image"] == self.IMAGE  # type: ignore[index]

    @pytest.mark.parametrize("kind", ["Deployment", "Service"])
    def test_the_deployment_and_the_service_are_named_simpleerp_devops(self, kind: str) -> None:
        """Check that the chart renders a deployment and a service named ``simpleerp-devops``.

        Args:
            kind (str): The Kubernetes kind searched.
        """
        resource = self.named(self.alone(), kind, self.NAME)
        assert resource["metadata"]["name"] == self.NAME  # type: ignore[index]

    @pytest.mark.parametrize("kind", RIGHTS)
    def test_no_right_on_any_namespace_is_rendered(self, kind: str) -> None:
        """Check that the chart renders no role, binding or secret.

        Args:
            kind (str): The kind of object that grants rights.
        """
        assert self.of_kind(self.alone(), kind) == []

    def test_the_pod_uses_the_service_account_and_mounts_no_token(self) -> None:
        """Check that the pod runs as the rendered service account, and that neither mounts a token."""
        documents = self.alone()
        account = self.of_kind(documents, "ServiceAccount")[0]
        pod = self.pod(documents)
        assert pod["serviceAccountName"] == account["metadata"]["name"]  # type: ignore[index]
        assert pod["automountServiceAccountToken"] is False
        assert account["automountServiceAccountToken"] is False

    def test_the_pod_mounts_no_volume_for_the_sources_or_the_copies(self) -> None:
        """Check that the pod has no volume or mount named ``source`` or ``copies``."""
        pod = self.pod(self.alone())
        names = [volume["name"] for volume in pod.get("volumes", [])]  # type: ignore[attr-defined,union-attr]
        mounts = [mount["name"] for mount in pod["containers"][0].get("volumeMounts", [])]  # type: ignore[index,attr-defined]
        assert "source" not in names + mounts
        assert "copies" not in names + mounts

    def test_a_source_claim_name_renders_no_claim(self) -> None:
        """Check that setting a source claim name renders nothing about that claim."""
        documents = self.alone("--set", "source.claimName=masked-copy")
        assert "masked-copy" not in str(documents)

    def test_the_database_is_created_with_the_builtin_locale_in_utf_8(self) -> None:
        """Check that the database container is initialised with the built-in locale in UTF-8."""
        container = self.named(self.alone(), "StatefulSet", self.DATABASE)["spec"]["template"]["spec"]["containers"][0]  # type: ignore[index]
        env = {entry["name"]: entry.get("value") for entry in container["env"]}
        assert env["POSTGRES_INITDB_ARGS"] == self.INITDB_ARGS

    def test_the_network_policy_selects_the_pod_for_ingress_and_egress(self) -> None:
        """Check that the network policy selects the pod by its labels and covers ingress and egress."""
        documents = self.alone()
        spec = self.policy(documents)
        labels = self.named(documents, "Deployment", self.NAME)["spec"]["template"]["metadata"]["labels"]  # type: ignore[index]
        assert spec["policyTypes"] == ["Ingress", "Egress"]
        selector = spec["podSelector"]["matchLabels"]  # type: ignore[index]
        assert selector
        assert all(labels[key] == value for key, value in selector.items())

    def test_ingress_comes_only_from_the_runners_namespace_on_the_container_port(self) -> None:
        """Check that the one ingress rule allows only the ``runners`` namespace on port 8000."""
        rules = self.policy(self.alone())["ingress"]
        assert len(rules) == 1  # type: ignore[arg-type]
        rule = rules[0]  # type: ignore[index]
        assert [peer["namespaceSelector"]["matchLabels"] for peer in rule["from"]] == [
            {"kubernetes.io/metadata.name": "runners"}
        ]
        assert [int(port["port"]) for port in rule["ports"]] == [8000]

    def test_the_runners_namespace_follows_its_value(self) -> None:
        """Check that the ingress peer namespace follows the ``networkPolicy.runnersNamespace`` value."""
        documents = self.alone("--set", "networkPolicy.runnersNamespace=agents")
        peer = self.policy(documents)["ingress"][0]["from"][0]  # type: ignore[index]
        assert peer["namespaceSelector"]["matchLabels"] == {"kubernetes.io/metadata.name": "agents"}

    def test_egress_goes_only_to_dns_and_the_database_port(self) -> None:
        """Check that egress goes only to DNS on port 53, TCP and UDP, and to the database port."""
        rules = self.policy(self.alone())["egress"]
        ports = [(port["protocol"], int(port["port"])) for rule in rules for port in rule["ports"]]  # type: ignore[attr-defined]
        assert sorted(ports) == [("TCP", 53), ("TCP", 5432), ("UDP", 53)]

    def test_the_umbrella_renders_no_devops_resource_by_default(self) -> None:
        """Check that the umbrella chart renders no ``devops`` object by default."""
        documents = self.render(self.HELM, "--set", f"global.image.tag={self.TAG}")
        names = [str(document["metadata"]["name"]) for document in documents]  # type: ignore[index]
        assert [name for name in names if name.startswith(self.NAME)] == []

    def test_the_umbrella_renders_the_devops_resources_when_enabled(self) -> None:
        """Check that the umbrella chart renders the ``devops`` deployment, service, policy and database when on."""
        documents = self.render(self.HELM, "--set", f"global.image.tag={self.TAG}", "--set", "devops.enabled=true")
        for kind in ["Deployment", "Service", "ServiceAccount", "NetworkPolicy"]:
            assert len(self.of_kind(documents, kind)) >= 1
        assert self.NAME in [str(d["metadata"]["name"]) for d in self.of_kind(documents, "Deployment")]  # type: ignore[index]
        names = [str(d["metadata"]["name"]) for d in self.of_kind(documents, "StatefulSet")]  # type: ignore[index]
        assert self.DATABASE in names
