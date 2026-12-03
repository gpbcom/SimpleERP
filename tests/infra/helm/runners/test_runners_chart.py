from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path
from typing import ClassVar, List, Optional

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


class TestRunnersChart:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[4]
    UMBRELLA: ClassVar[Path] = ROOT / "infra" / "helm"
    CHART: ClassVar[Path] = UMBRELLA / "runners"
    RELEASE: ClassVar[str] = "runners"
    NAMESPACE: ClassVar[str] = "arc-runners"
    ARC_ANNOTATION: ClassVar[str] = "simpleerp.io/arc-chart-version"
    KUBERNETES_VERSION: ClassVar[str] = "1.33.0"
    CREDENTIAL_WORDS: ClassVar[List[str]] = ["password", "token", "secret", "key"]
    EXPOSED_SERVICE_TYPES: ClassVar[List[str]] = ["LoadBalancer", "NodePort"]

    def chart_yaml(self) -> JsonTypes.Object:
        return yaml.safe_load((self.CHART / "Chart.yaml").read_text(encoding="utf-8"))

    def key_names(self, node: JsonTypes.Value) -> List[str]:
        names: List[str] = []
        if isinstance(node, dict):
            for key, value in node.items():
                names.append(str(key))
                names.extend(self.key_names(value))
        elif isinstance(node, list):
            for item in node:
                names.extend(self.key_names(item))
        return names

    def render_runners(self) -> str:
        result = subprocess.run(
            ["helm", "template", self.RELEASE, str(self.CHART), "--namespace", self.NAMESPACE],
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        return result.stdout

    def documents(self, rendered: str) -> List[JsonTypes.Object]:
        return [document for document in yaml.safe_load_all(rendered) if document]

    def test_the_chart_is_an_application_chart_named_runners(self) -> None:
        chart = self.chart_yaml()
        assert chart["apiVersion"] == "v2"
        assert chart["name"] == "runners"
        assert chart["type"] == "application"

    def test_the_chart_starts_at_version_0_1_0(self) -> None:
        chart = self.chart_yaml()
        assert chart["version"] == "0.1.0"
        assert chart["appVersion"] == "0.1.0"

    def test_the_chart_has_no_dependencies(self) -> None:
        assert "dependencies" not in self.chart_yaml()

    def test_the_chart_records_the_arc_chart_version(self) -> None:
        annotations: Optional[JsonTypes.Object] = self.chart_yaml().get("annotations")  # type: ignore[assignment]
        assert annotations is not None
        assert re.fullmatch(r"\d+\.\d+\.\d+", str(annotations[self.ARC_ANNOTATION]))

    def test_the_umbrella_never_packages_the_runners_chart(self) -> None:
        lines = (self.UMBRELLA / ".helmignore").read_text(encoding="utf-8").splitlines()
        assert "runners/" in [line.strip() for line in lines]

    def test_the_values_hold_no_key_named_like_a_credential(self) -> None:
        values = yaml.safe_load((self.CHART / "values.yaml").read_text(encoding="utf-8")) or {}
        offenders = [
            name for name in self.key_names(values) if any(word in name.lower() for word in self.CREDENTIAL_WORDS)
        ]
        assert offenders == []

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_chart_passes_a_strict_lint(self) -> None:
        result = subprocess.run(
            ["helm", "lint", "--strict", str(self.CHART)], capture_output=True, text=True, check=False
        )
        assert result.returncode == 0, result.stdout + result.stderr

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_chart_renders_in_the_arc_runners_namespace(self) -> None:
        documents = self.documents(self.render_runners())
        namespaces = [
            document["metadata"]["namespace"]  # type: ignore[index]
            for document in documents
            if "namespace" in document.get("metadata", {})  # type: ignore[operator]
        ]
        assert set(namespaces) <= {self.NAMESPACE}

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_chart_renders_no_secret_and_no_ingress(self) -> None:
        kinds = [document["kind"] for document in self.documents(self.render_runners())]
        assert "Secret" not in kinds
        assert "Ingress" not in kinds

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_chart_exposes_no_service_outside_the_cluster(self) -> None:
        services = [document for document in self.documents(self.render_runners()) if document["kind"] == "Service"]
        types = [service["spec"].get("type", "ClusterIP") for service in services]  # type: ignore[attr-defined]
        assert not set(types) & set(self.EXPOSED_SERVICE_TYPES)

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_umbrella_release_holds_nothing_of_the_runners(self) -> None:
        result = subprocess.run(
            ["helm", "template", "simpleerp", str(self.UMBRELLA)], capture_output=True, text=True, check=False
        )
        assert result.returncode == 0, result.stderr
        documents = self.documents(result.stdout)
        assert "NetworkPolicy" not in [document["kind"] for document in documents]
        names = [str(document["metadata"]["name"]) for document in documents]  # type: ignore[index]
        assert not [name for name in names if "egress-proxy" in name]

    @pytest.mark.skipif(
        shutil.which("helm") is None or shutil.which("kubeconform") is None,
        reason="helm or kubeconform is not on the PATH",
    )
    def test_the_rendered_chart_validates_against_the_kubernetes_schemas(self) -> None:
        result = subprocess.run(
            ["kubeconform", "-strict", "-kubernetes-version", self.KUBERNETES_VERSION, "-summary"],
            input=self.render_runners(),
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
