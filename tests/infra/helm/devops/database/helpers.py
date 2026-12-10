from __future__ import annotations

import subprocess
from pathlib import Path
from typing import ClassVar, List

import yaml

from erp_harness.models.json_types import JsonTypes


class DatabaseChart:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[5]
    CHART: ClassVar[Path] = ROOT / "infra" / "helm" / "charts" / "devops"
    COMPOSE: ClassVar[Path] = ROOT / "infra" / "compose" / "compose.yaml"
    TAG: ClassVar[str] = "abc1234"
    NAME: ClassVar[str] = "simpleerp-devops"
    DATABASE: ClassVar[str] = "simpleerp-devops-database"
    SECRET: ClassVar[str] = "devops-database"
    PORT: ClassVar[int] = 5432
    EXTERNAL_HOST: ClassVar[str] = "db.example.org"
    EXTERNAL_CIDR: ClassVar[str] = "192.0.2.10/32"

    def render(self, *options: str) -> List[JsonTypes.Object]:
        result = self.run(*options)
        assert result.returncode == 0, result.stderr
        return [document for document in yaml.safe_load_all(result.stdout) if document]

    def run(self, *options: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                "helm",
                "template",
                "simpleerp",
                str(self.CHART),
                "--set",
                f"global.image.tag={self.TAG}",
                *options,
            ],
            capture_output=True,
            text=True,
            check=False,
        )

    def external(self) -> List[str]:
        return [
            "--set",
            f"database.host={self.EXTERNAL_HOST}",
            "--set-json",
            'database.peers=[{"ipBlock":{"cidr":"' + self.EXTERNAL_CIDR + '"}}]',
        ]

    def of_kind(self, documents: List[JsonTypes.Object], kind: str) -> List[JsonTypes.Object]:
        return [document for document in documents if document["kind"] == kind]

    def find(self, documents: List[JsonTypes.Object], kind: str, name: str) -> JsonTypes.Object:
        found = [
            document
            for document in self.of_kind(documents, kind)
            if document["metadata"]["name"] == name  # type: ignore[index]
        ]
        assert len(found) == 1, f"{kind} {name} found {len(found)} times"
        return found[0]

    def compose_image(self) -> str:
        compose = yaml.safe_load(self.COMPOSE.read_text(encoding="utf-8"))
        return str(compose["services"]["postgres"]["image"])

    def database_pod(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        statefulset = self.find(documents, "StatefulSet", self.DATABASE)
        return statefulset["spec"]["template"]  # type: ignore[index,return-value]

    def database_container(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        return self.database_pod(documents)["spec"]["containers"][0]  # type: ignore[index,return-value]

    def service_pod(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        return self.find(documents, "Deployment", self.NAME)["spec"]["template"]  # type: ignore[index,return-value]

    def service_container(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        return self.service_pod(documents)["spec"]["containers"][0]  # type: ignore[index,return-value]

    def env(self, container: JsonTypes.Object) -> List[JsonTypes.Object]:
        return container["env"]  # type: ignore[return-value]

    def tcp_ports(self, rule: JsonTypes.Object) -> List[int]:
        return [int(port["port"]) for port in rule["ports"] if port.get("protocol", "TCP") == "TCP"]  # type: ignore[attr-defined]
