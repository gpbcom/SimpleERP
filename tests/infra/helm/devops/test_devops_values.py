from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


class TestDevopsValues:
    """The tests of the values of the ``devops`` Helm chart.

    Attributes:
        ROOT (Path): The repository root.
        HELM (Path): The folder of the Helm charts.
        CHART (Path): The folder of the ``devops`` chart.
        DEFAULTS (JsonTypes.Object): The common defaults the values must write out.
        GLOBAL_IMAGE (Dict[str, str]): The global image values the chart must write out.
        EXPECTED (JsonTypes.Object): The values the specification gives, by dotted path.
        REMOVED (List[str]): The keys the values must not hold.
        ALLOWED_SECRET_PATH (str): The one path whose key may name a secret.
        OBJECT_NAME (re.Pattern[str]): The shape of a Kubernetes object name.
        DIGEST (re.Pattern[str]): The digest that pins an image.
        VALUES_REFERENCE (re.Pattern[str]): A read of a value by its full path in a template.
        BARE_VALUES (re.Pattern[str]): A read of the whole ``.Values`` object in a template.
        SECRET_KEY (re.Pattern[str]): The key names that suggest a secret.
    """

    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[4]
    HELM: ClassVar[Path] = ROOT / "infra" / "helm"
    CHART: ClassVar[Path] = HELM / "charts" / "devops"
    DEFAULTS: ClassVar[JsonTypes.Object] = {
        "enabled": True,
        "replicaCount": 1,
        "env": {},
        "resources": {},
        "podSecurityContext": {},
        "securityContext": {},
        "nodeSelector": {},
        "tolerations": [],
        "affinity": {},
    }
    GLOBAL_IMAGE: ClassVar[Dict[str, str]] = {
        "prefix": "ghcr.io/gpbcom/simpleerp",
        "tag": "",
        "pullPolicy": "IfNotPresent",
    }
    EXPECTED: ClassVar[JsonTypes.Object] = {
        "image.name": "devops",
        "containerPort": 8000,
        "service.port": 8000,
        "service.type": "ClusterIP",
        "probe.path": "/v1/health",
        "networkPolicy.runnersNamespace": "runners",
        "database.host": "",
        "database.peers": [],
        "database.port": 5432,
        "database.name": "devops",
        "database.users.owner": "devops-owner",
        "database.users.service": "devops-service",
        "database.users.loader": "devops-loader",
        "database.secretName": "devops-database",
        "database.image": "postgres:18-alpine@sha256:0115267ab5a509022df9319c77be365cef335adb71556c75f60f5360ee247e71",
        "database.storage.size": "10Gi",
        "database.storage.className": "",
        "database.resources": {},
        "database.podSecurityContext": {
            "runAsNonRoot": True,
            "runAsUser": 70,
            "runAsGroup": 70,
            "fsGroup": 70,
            "seccompProfile": {"type": "RuntimeDefault"},
        },
        "database.securityContext": {"allowPrivilegeEscalation": False, "capabilities": {"drop": ["ALL"]}},
    }
    REMOVED: ClassVar[List[str]] = ["source"]
    ALLOWED_SECRET_PATH: ClassVar[str] = "database.secretName"
    OBJECT_NAME: ClassVar[re.Pattern[str]] = re.compile(r"[a-z0-9]([a-z0-9-]*[a-z0-9])?")
    DIGEST: ClassVar[re.Pattern[str]] = re.compile(r"@sha256:[0-9a-f]{64}$")
    VALUES_REFERENCE: ClassVar[re.Pattern[str]] = re.compile(
        r"\.Values\.([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)"
    )
    BARE_VALUES: ClassVar[re.Pattern[str]] = re.compile(r"\.Values\b(?!\.)")
    SECRET_KEY: ClassVar[re.Pattern[str]] = re.compile(
        r"password|passwd|secret|token|credential|private_?key|api_?key", re.IGNORECASE
    )

    def load(self, path: Path) -> JsonTypes.Object:
        """Load a YAML file as a mapping.

        Args:
            path (Path): The YAML file.

        Returns:
            JsonTypes.Object: The content of the file.
        """
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert isinstance(data, dict)
        return data

    def lookup(self, data: JsonTypes.Value, dotted: str) -> Tuple[bool, JsonTypes.Value]:
        """Look a dotted path up in a document.

        Args:
            data (JsonTypes.Value): The document to search.
            dotted (str): The keys joined by dots.

        Returns:
            Tuple[bool, JsonTypes.Value]: Whether the path exists, and its value or ``None``.
        """
        current = data
        for part in dotted.split("."):
            if not isinstance(current, dict) or part not in current:
                return False, None
            current = current[part]
        return True, current

    def walk(self, data: JsonTypes.Value, prefix: str = "") -> List[str]:
        """List the dotted path of every key of a document, at any depth.

        Args:
            data (JsonTypes.Value): The document to walk.
            prefix (str): The path of the document itself.

        Returns:
            List[str]: The dotted paths.
        """
        found: List[str] = []
        if isinstance(data, dict):
            for key, value in data.items():
                path = f"{prefix}.{key}" if prefix else str(key)
                found.append(path)
                found.extend(self.walk(value, path))
        return found

    def templates(self) -> List[Path]:
        """List the files of the templates folder of the chart.

        Returns:
            List[Path]: The template files, sorted.
        """
        return sorted(path for path in (self.CHART / "templates").glob("*") if path.is_file())

    def test_the_chart_metadata_names_the_devops_application(self) -> None:
        """Check that ``Chart.yaml`` names the ``devops`` application and gives version ``0.1.0`` twice."""
        chart = self.load(self.CHART / "Chart.yaml")
        assert chart["name"] == "devops"
        assert chart["apiVersion"] == "v2"
        assert chart["type"] == "application"
        assert chart["version"] == "0.1.0"
        assert chart["appVersion"] == "0.1.0"

    @pytest.mark.parametrize("key", sorted(DEFAULTS))
    def test_the_common_defaults_are_written_out(self, key: str) -> None:
        """Check that each common default is written out in the values, with its value and its type.

        Args:
            key (str): The key of the default.
        """
        values = self.load(self.CHART / "values.yaml")
        assert values[key] == self.DEFAULTS[key]
        assert type(values[key]) is type(self.DEFAULTS[key])

    @pytest.mark.parametrize("key", sorted(GLOBAL_IMAGE))
    def test_the_global_image_is_written_out(self, key: str) -> None:
        """Check that each global image value is written out in the values, with its value.

        Args:
            key (str): The key of the image value.
        """
        values = self.load(self.CHART / "values.yaml")
        found, value = self.lookup(values, f"global.image.{key}")
        assert found
        assert value == self.GLOBAL_IMAGE[key]

    @pytest.mark.parametrize("dotted", sorted(EXPECTED))
    def test_the_devops_values_are_the_specified_ones(self, dotted: str) -> None:
        """Check that each value of the specification is written out, with its value and its type.

        Args:
            dotted (str): The dotted path of the value.
        """
        found, value = self.lookup(self.load(self.CHART / "values.yaml"), dotted)
        assert found
        assert value == self.EXPECTED[dotted]
        assert type(value) is type(self.EXPECTED[dotted])

    def test_no_key_names_a_secret(self) -> None:
        """Check that no key of the values names a secret, but the name of the secret itself."""
        paths = self.walk(self.load(self.CHART / "values.yaml"))
        offenders = [
            path for path in paths if self.SECRET_KEY.search(path.split(".")[-1]) and path != self.ALLOWED_SECRET_PATH
        ]
        assert offenders == []

    def test_the_secret_name_is_a_valid_kubernetes_object_name(self) -> None:
        """Check that the secret name is a string of at most 253 characters shaped as a Kubernetes object name."""
        found, value = self.lookup(self.load(self.CHART / "values.yaml"), self.ALLOWED_SECRET_PATH)
        assert found
        assert isinstance(value, str)
        assert len(value) <= 253
        assert self.OBJECT_NAME.fullmatch(value)

    def test_the_database_image_is_the_compose_one_pinned_by_digest(self) -> None:
        """Check that the database image of the chart is the Compose image, pinned by a SHA-256 digest."""
        compose = self.load(self.ROOT / "infra" / "compose" / "compose.yaml")
        compose_image = compose["services"]["postgres"]["image"]  # type: ignore[index]
        found, image = self.lookup(self.load(self.CHART / "values.yaml"), "database.image")
        assert found
        assert image == compose_image
        assert isinstance(image, str)
        assert self.DIGEST.search(image)

    def test_every_value_a_template_reads_is_written_out(self) -> None:
        """Check that every value that a template reads by its full path is written out in the values."""
        values = self.load(self.CHART / "values.yaml")
        references = {
            match
            for template in self.templates()
            for match in self.VALUES_REFERENCE.findall(template.read_text(encoding="utf-8"))
        }
        assert references
        assert [ref for ref in sorted(references) if not self.lookup(values, ref)[0]] == []

    def test_templates_read_values_only_by_full_paths(self) -> None:
        """Check that no template reads the whole ``.Values`` object."""
        offenders = [
            template.name
            for template in self.templates()
            if self.BARE_VALUES.search(template.read_text(encoding="utf-8"))
        ]
        assert offenders == []

    def test_the_umbrella_depends_on_the_devops_chart_behind_its_condition(self) -> None:
        """Check that the umbrella chart has one ``devops`` dependency, behind the ``devops.enabled`` condition."""
        umbrella = self.load(self.HELM / "Chart.yaml")
        dependencies = [d for d in umbrella["dependencies"] if d["name"] == "devops"]  # type: ignore[attr-defined]
        assert len(dependencies) == 1
        assert dependencies[0]["condition"] == "devops.enabled"

    def test_the_umbrella_leaves_devops_disabled_by_default(self) -> None:
        """Check that the umbrella values leave ``devops`` disabled."""
        found, value = self.lookup(self.load(self.HELM / "values.yaml"), "devops.enabled")
        assert found
        assert value is False

    def test_the_values_name_no_source_claim(self) -> None:
        """Check that the values hold no key of the removed ones, which names a source claim."""
        values = self.load(self.CHART / "values.yaml")
        for key in self.REMOVED:
            assert key not in values
