from __future__ import annotations

import subprocess
from pathlib import Path
from typing import ClassVar, List

import yaml

from erp_harness.models.json_types import JsonTypes


class DatabaseChart:
    """Render the ``devops`` Helm chart with ``helm template`` and find its objects.

    Attributes:
        ROOT (Path): The repository root.
        CHART (Path): The folder of the chart.
        COMPOSE (Path): The Compose file whose database image the chart must match.
        TAG (str): The image tag the chart is rendered with.
        NAME (str): The name of the rendered service.
        DATABASE (str): The name of the rendered database.
        SECRET (str): The name of the database secret.
        PORT (int): The port of the database.
        INITDB_ARGS (str): The arguments that initialise the database cluster.
        EXTERNAL_HOST (str): The host of an external database.
        EXTERNAL_CIDR (str): The address range of the external database peers.
    """

    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[5]
    CHART: ClassVar[Path] = ROOT / "infra" / "helm" / "charts" / "devops"
    COMPOSE: ClassVar[Path] = ROOT / "infra" / "compose" / "compose.yaml"
    TAG: ClassVar[str] = "abc1234"
    NAME: ClassVar[str] = "simpleerp-devops"
    DATABASE: ClassVar[str] = "simpleerp-devops-database"
    SECRET: ClassVar[str] = "devops-database"
    PORT: ClassVar[int] = 5432
    INITDB_ARGS: ClassVar[str] = "--encoding=UTF8 --locale-provider=builtin --locale=C.UTF-8 --builtin-locale=C.UTF-8"
    EXTERNAL_HOST: ClassVar[str] = "db.example.org"
    EXTERNAL_CIDR: ClassVar[str] = "192.0.2.10/32"

    def render(self, *options: str) -> List[JsonTypes.Object]:
        """Render the chart and parse its documents.

        Args:
            *options (str): The extra arguments of ``helm template``.

        Returns:
            List[JsonTypes.Object]: The non-empty documents of the rendering.
        """
        result = self.run(*options)
        assert result.returncode == 0, result.stderr
        return [document for document in yaml.safe_load_all(result.stdout) if document]

    def run(self, *options: str) -> subprocess.CompletedProcess[str]:
        """Run ``helm template`` on the chart with the image tag and the given options.

        Args:
            *options (str): The extra arguments of ``helm template``.

        Returns:
            subprocess.CompletedProcess[str]: The finished process, its output captured as text.
        """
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
        """Give the options that point the chart to an external database.

        Returns:
            List[str]: The ``--set`` and ``--set-json`` arguments of the host and the peers.
        """
        return [
            "--set",
            f"database.host={self.EXTERNAL_HOST}",
            "--set-json",
            'database.peers=[{"ipBlock":{"cidr":"' + self.EXTERNAL_CIDR + '"}}]',
        ]

    def of_kind(self, documents: List[JsonTypes.Object], kind: str) -> List[JsonTypes.Object]:
        """Keep the documents of one kind.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.
            kind (str): The Kubernetes kind to keep.

        Returns:
            List[JsonTypes.Object]: The documents of that kind.
        """
        return [document for document in documents if document["kind"] == kind]

    def find(self, documents: List[JsonTypes.Object], kind: str, name: str) -> JsonTypes.Object:
        """Find the one document of a kind and a name.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.
            kind (str): The Kubernetes kind to find.
            name (str): The name in the metadata of the document.

        Returns:
            JsonTypes.Object: The document found.
        """
        found = [
            document
            for document in self.of_kind(documents, kind)
            if document["metadata"]["name"] == name  # type: ignore[index]
        ]
        assert len(found) == 1, f"{kind} {name} found {len(found)} times"
        return found[0]

    def compose_image(self) -> str:
        """Read the image of the PostgreSQL service of the Compose file.

        Returns:
            str: The image reference.
        """
        compose = yaml.safe_load(self.COMPOSE.read_text(encoding="utf-8"))
        return str(compose["services"]["postgres"]["image"])

    def database_pod(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        """Give the pod template of the database stateful set.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.

        Returns:
            JsonTypes.Object: The pod template.
        """
        statefulset = self.find(documents, "StatefulSet", self.DATABASE)
        return statefulset["spec"]["template"]  # type: ignore[index,return-value]

    def database_container(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        """Give the first container of the database pod.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.

        Returns:
            JsonTypes.Object: The container.
        """
        return self.database_pod(documents)["spec"]["containers"][0]  # type: ignore[index,return-value]

    def service_pod(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        """Give the pod template of the service deployment.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.

        Returns:
            JsonTypes.Object: The pod template.
        """
        return self.find(documents, "Deployment", self.NAME)["spec"]["template"]  # type: ignore[index,return-value]

    def service_container(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        """Give the first container of the service pod.

        Args:
            documents (List[JsonTypes.Object]): The rendered documents.

        Returns:
            JsonTypes.Object: The container.
        """
        return self.service_pod(documents)["spec"]["containers"][0]  # type: ignore[index,return-value]

    def env(self, container: JsonTypes.Object) -> List[JsonTypes.Object]:
        """Give the environment variables of a container.

        Args:
            container (JsonTypes.Object): The container.

        Returns:
            List[JsonTypes.Object]: The variables.
        """
        return container["env"]  # type: ignore[return-value]

    def tcp_ports(self, rule: JsonTypes.Object) -> List[int]:
        """List the TCP ports of a network policy rule, a port without protocol being TCP.

        Args:
            rule (JsonTypes.Object): The rule of the network policy.

        Returns:
            List[int]: The TCP port numbers.
        """
        return [int(port["port"]) for port in rule["ports"] if port.get("protocol", "TCP") == "TCP"]  # type: ignore[attr-defined]
