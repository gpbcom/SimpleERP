from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes


class TestDevopsValues:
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
        "source.claimName": "",
        "networkPolicy.runnersNamespace": "runners",
    }
    VALUES_REFERENCE: ClassVar[re.Pattern[str]] = re.compile(
        r"\.Values\.([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*)"
    )
    BARE_VALUES: ClassVar[re.Pattern[str]] = re.compile(r"\.Values\b(?!\.)")
    SECRET_KEY: ClassVar[re.Pattern[str]] = re.compile(
        r"password|passwd|secret|token|credential|private_?key|api_?key", re.IGNORECASE
    )

    def load(self, path: Path) -> JsonTypes.Object:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert isinstance(data, dict)
        return data

    def lookup(self, data: JsonTypes.Value, dotted: str) -> Tuple[bool, JsonTypes.Value]:
        current = data
        for part in dotted.split("."):
            if not isinstance(current, dict) or part not in current:
                return False, None
            current = current[part]
        return True, current

    def walk(self, data: JsonTypes.Value, prefix: str = "") -> List[str]:
        found: List[str] = []
        if isinstance(data, dict):
            for key, value in data.items():
                path = f"{prefix}.{key}" if prefix else str(key)
                found.append(path)
                found.extend(self.walk(value, path))
        return found

    def templates(self) -> List[Path]:
        return sorted(path for path in (self.CHART / "templates").glob("*") if path.is_file())

    def test_the_chart_metadata_names_the_devops_application(self) -> None:
        chart = self.load(self.CHART / "Chart.yaml")
        assert chart["name"] == "devops"
        assert chart["apiVersion"] == "v2"
        assert chart["type"] == "application"
        assert chart["version"] == "0.1.0"
        assert chart["appVersion"] == "0.1.0"

    @pytest.mark.parametrize("key", sorted(DEFAULTS))
    def test_the_common_defaults_are_written_out(self, key: str) -> None:
        values = self.load(self.CHART / "values.yaml")
        assert values[key] == self.DEFAULTS[key]
        assert type(values[key]) is type(self.DEFAULTS[key])

    @pytest.mark.parametrize("key", sorted(GLOBAL_IMAGE))
    def test_the_global_image_is_written_out(self, key: str) -> None:
        values = self.load(self.CHART / "values.yaml")
        found, value = self.lookup(values, f"global.image.{key}")
        assert found
        assert value == self.GLOBAL_IMAGE[key]

    @pytest.mark.parametrize("dotted", sorted(EXPECTED))
    def test_the_devops_values_are_the_specified_ones(self, dotted: str) -> None:
        found, value = self.lookup(self.load(self.CHART / "values.yaml"), dotted)
        assert found
        assert value == self.EXPECTED[dotted]
        assert type(value) is type(self.EXPECTED[dotted])

    def test_no_key_names_a_secret(self) -> None:
        paths = self.walk(self.load(self.CHART / "values.yaml"))
        assert [path for path in paths if self.SECRET_KEY.search(path.split(".")[-1])] == []

    def test_every_value_a_template_reads_is_written_out(self) -> None:
        values = self.load(self.CHART / "values.yaml")
        references = {
            match
            for template in self.templates()
            for match in self.VALUES_REFERENCE.findall(template.read_text(encoding="utf-8"))
        }
        assert references
        assert [ref for ref in sorted(references) if not self.lookup(values, ref)[0]] == []

    def test_templates_read_values_only_by_full_paths(self) -> None:
        offenders = [
            template.name
            for template in self.templates()
            if self.BARE_VALUES.search(template.read_text(encoding="utf-8"))
        ]
        assert offenders == []

    def test_the_umbrella_depends_on_the_devops_chart_behind_its_condition(self) -> None:
        umbrella = self.load(self.HELM / "Chart.yaml")
        dependencies = [d for d in umbrella["dependencies"] if d["name"] == "devops"]  # type: ignore[attr-defined]
        assert len(dependencies) == 1
        assert dependencies[0]["condition"] == "devops.enabled"

    def test_the_umbrella_leaves_devops_disabled_by_default(self) -> None:
        found, value = self.lookup(self.load(self.HELM / "values.yaml"), "devops.enabled")
        assert found
        assert value is False
