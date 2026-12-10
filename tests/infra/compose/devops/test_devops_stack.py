from __future__ import annotations

import shutil
from typing import ClassVar, Dict, List

import pytest

from erp_harness.models.json_types import JsonTypes
from tests.infra.compose.devops.helpers import DevopsStack
from tests.infra.compose.images.helpers import COMPOSE, services
from tests.infra.helm.devops.database.helpers import DatabaseChart


class TestDevopsStack:
    CHART: ClassVar[DatabaseChart] = DatabaseChart()
    SERVICES: ClassVar[Dict[str, JsonTypes.Object]] = services(COMPOSE, "devops")

    def chart_env(self, container: JsonTypes.Object) -> Dict[str, str]:
        return {str(entry["name"]): str(entry["value"]) for entry in self.CHART.env(container)}

    def targets(self, name: str) -> List[str]:
        return [str(entry["target"]).rsplit("/", 1)[1] for entry in self.SERVICES[name]["secrets"]]  # type: ignore[index,union-attr,call-overload]

    def test_the_database_is_the_image_of_the_one_server_profile(self) -> None:
        assert self.SERVICES["devops-database"]["image"] == services(COMPOSE, "server")["postgres"]["image"]

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_service_gets_the_database_variables_of_the_chart(self) -> None:
        chart = self.chart_env(self.CHART.service_container(self.CHART.render()))
        chart["ERP__DATABASE__HOST"] = "devops-database"
        assert self.SERVICES["devops"]["environment"] == chart

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_database_gets_the_variables_of_the_chart(self) -> None:
        chart = self.chart_env(self.CHART.database_container(self.CHART.render()))
        chart.pop("PGPORT")
        assert self.SERVICES["devops-database"]["environment"] == chart

    def test_the_service_never_receives_the_loader_password(self) -> None:
        assert sorted(self.targets("devops")) == ["owner-password", "service-password"]
        assert sorted(self.targets("devops-database")) == sorted(DevopsStack.PASSWORDS)

    def test_the_first_start_script_is_the_one_of_the_chart(self) -> None:
        script = DatabaseChart.CHART / "files" / "create-users.sh"
        assert script.is_file()
        assert (
            "../helm/charts/devops/files/create-users.sh:/docker-entrypoint-initdb.d/create-users.sh:ro"
            in self.SERVICES["devops-database"]["volumes"]  # type: ignore[operator]
        )

    @pytest.mark.parametrize("name", ["devops", "devops-console"])
    def test_a_published_port_is_bound_to_the_loopback_address(self, name: str) -> None:
        assert all(str(port).startswith("127.0.0.1:") for port in self.SERVICES[name]["ports"])  # type: ignore[union-attr]

    def test_the_database_publishes_no_port(self) -> None:
        assert "ports" not in self.SERVICES["devops-database"]

    @pytest.mark.parametrize("name", ["devops", "devops-console"])
    def test_a_closed_service_carries_the_label_of_the_hosted_edition(self, name: str) -> None:
        assert self.SERVICES[name]["labels"] == {"com.simpleerp.edition": "hosted"}
