from __future__ import annotations

from typing import ClassVar, Dict, List

import pytest
import yaml

from erp_harness.models.json_types import JsonTypes
from tests.infra.compose.devops.helpers import DevopsStack
from tests.infra.compose.images.helpers import COMPOSE, services
from tests.infra.helm.devops.database.helpers import DatabaseChart


class TestDevopsStack:
    """The tests of the ``devops`` profile of the Compose file against the Helm chart of the service.

    Attributes:
        CHART (DatabaseChart): The Helm chart of the database.
        SERVICES (Dict[str, JsonTypes.Object]): The services of the ``devops`` profile of the Compose file.
    """

    CHART: ClassVar[DatabaseChart] = DatabaseChart()
    SERVICES: ClassVar[Dict[str, JsonTypes.Object]] = services(COMPOSE, "devops")

    def chart_env(self, container: JsonTypes.Object) -> Dict[str, str]:
        """Read the environment variables of a container of the chart.

        Args:
            container (JsonTypes.Object): The container of the rendered chart.

        Returns:
            Dict[str, str]: The value of each variable by name.
        """
        return {str(entry["name"]): str(entry["value"]) for entry in self.CHART.env(container)}

    def targets(self, name: str) -> List[str]:
        """List the names of the secret files a Compose service receives.

        Args:
            name (str): The Compose service.

        Returns:
            List[str]: The last part of the target path of each secret.
        """
        return [str(entry["target"]).rsplit("/", 1)[1] for entry in self.SERVICES[name]["secrets"]]  # type: ignore[index,union-attr,call-overload]

    def test_the_database_is_the_image_of_the_one_server_profile(self) -> None:
        """Check that the database service uses the PostgreSQL image of the ``server`` profile."""
        assert self.SERVICES["devops-database"]["image"] == services(COMPOSE, "server")["postgres"]["image"]

    def test_the_service_names_only_its_database_host_and_name(self) -> None:
        """Check that the environment of the service sets only the host and the name of its database."""
        assert self.SERVICES["devops"]["environment"] == {
            "ERP__DATABASE__HOST": "devops-database",
            "ERP__DATABASE__NAME": "devops",
        }

    def test_the_service_environment_is_the_one_of_the_chart_with_the_compose_host(self) -> None:
        """Check that the environment of the service is the one of the chart, with the host of the Compose database."""
        chart = self.chart_env(self.CHART.service_container(self.CHART.render()))
        chart["ERP__DATABASE__HOST"] = "devops-database"
        assert self.SERVICES["devops"]["environment"] == chart

    def test_the_database_gets_the_variables_of_the_chart(self) -> None:
        """Check that the environment of the database is the one of the chart, but for the port."""
        chart = self.chart_env(self.CHART.database_container(self.CHART.render()))
        chart.pop("PGPORT")
        assert self.SERVICES["devops-database"]["environment"] == chart

    def test_the_service_never_receives_the_loader_password(self) -> None:
        """Check that the service receives the owner and service passwords only, and the database all three."""
        assert sorted(self.targets("devops")) == ["owner-password", "service-password"]
        assert sorted(self.targets("devops-database")) == sorted(DevopsStack.PASSWORDS)

    def test_the_first_start_script_is_the_one_of_the_chart(self) -> None:
        """Check that the user creation script of the chart exists and is mounted as the first start script."""
        script = DatabaseChart.CHART / "files" / "create-users.sh"
        assert script.is_file()
        assert (
            "../helm/charts/devops/files/create-users.sh:/docker-entrypoint-initdb.d/create-users.sh:ro"
            in self.SERVICES["devops-database"]["volumes"]  # type: ignore[operator]
        )

    def test_the_database_is_created_with_the_builtin_locale_in_utf_8(self) -> None:
        """Check that the database is initialised with the same arguments as the chart."""
        environment = self.SERVICES["devops-database"]["environment"]
        assert environment["POSTGRES_INITDB_ARGS"] == DatabaseChart.INITDB_ARGS  # type: ignore[index,call-overload]

    def test_compose_has_no_devops_data_volume(self) -> None:
        """Check that the Compose file declares no ``devops-data`` volume and the service mounts none."""
        data = yaml.safe_load(COMPOSE.read_text(encoding="utf-8"))
        assert "devops-data" not in data["volumes"]
        assert all("devops-data" not in str(volume) for volume in self.SERVICES["devops"].get("volumes", []))  # type: ignore[attr-defined,union-attr]

    @pytest.mark.parametrize("name", ["devops", "devops-console"])
    def test_a_published_port_is_bound_to_the_loopback_address(self, name: str) -> None:
        """Check that each published port of the service and of the console is bound to ``127.0.0.1``.

        Args:
            name (str): The Compose service.
        """
        assert all(str(port).startswith("127.0.0.1:") for port in self.SERVICES[name]["ports"])  # type: ignore[union-attr]

    def test_the_database_publishes_no_port(self) -> None:
        """Check that the database service publishes no port."""
        assert "ports" not in self.SERVICES["devops-database"]

    @pytest.mark.parametrize("name", ["devops", "devops-console"])
    def test_a_closed_service_carries_the_label_of_the_hosted_edition(self, name: str) -> None:
        """Check that the service and the console carry the hosted edition label only.

        Args:
            name (str): The Compose service.
        """
        assert self.SERVICES[name]["labels"] == {"com.simpleerp.edition": "hosted"}
