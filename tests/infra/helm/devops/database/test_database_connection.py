from __future__ import annotations

import shutil
from typing import ClassVar, Dict, List

import pytest

from erp_harness.models.json_types import JsonTypes
from tests.infra.helm.devops.database.helpers import DatabaseChart


@pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
class TestDatabaseConnection:
    CHART: ClassVar[DatabaseChart] = DatabaseChart()
    OWN: ClassVar[Dict[str, str]] = {
        "ERP__DATABASE__HOST": "simpleerp-devops-database",
        "ERP__DATABASE__PORT": "5432",
        "ERP__DATABASE__NAME": "devops",
        "ERP__DATABASE__OWNER_USER": "devops-owner",
        "ERP__DATABASE__SERVICE_USER": "devops-service",
        "ERP__DATABASE__LOADER_USER": "devops-loader",
        "ERP__DATABASE__OWNER_PASSWORD_KEY": "database/owner-password",
        "ERP__DATABASE__SERVICE_PASSWORD_KEY": "database/service-password",
    }

    def values(self, documents: List[JsonTypes.Object]) -> Dict[str, str]:
        container = self.CHART.service_container(documents)
        return {str(entry["name"]): str(entry["value"]) for entry in self.CHART.env(container)}

    def containers(self, documents: List[JsonTypes.Object]) -> List[JsonTypes.Object]:
        found: List[JsonTypes.Object] = []
        for document in documents:
            if document["kind"] in ("StatefulSet", "Deployment"):
                found.extend(document["spec"]["template"]["spec"]["containers"])  # type: ignore[index]
        return found

    def test_the_container_has_every_database_variable_of_the_chart_own_server(self) -> None:
        values = self.values(self.CHART.render())
        assert {name: values.get(name) for name in self.OWN} == self.OWN

    def test_the_container_has_every_database_variable_of_an_external_server(self) -> None:
        options = [
            *self.CHART.external(),
            "--set",
            "database.port=6432",
            "--set",
            "database.name=erp",
            "--set",
            "database.users.owner=erp-owner",
            "--set",
            "database.users.service=erp-service",
            "--set",
            "database.users.loader=erp-loader",
        ]
        values = self.values(self.CHART.render(*options))
        assert values["ERP__DATABASE__HOST"] == DatabaseChart.EXTERNAL_HOST
        assert values["ERP__DATABASE__PORT"] == "6432"
        assert values["ERP__DATABASE__NAME"] == "erp"
        assert values["ERP__DATABASE__OWNER_USER"] == "erp-owner"
        assert values["ERP__DATABASE__SERVICE_USER"] == "erp-service"
        assert values["ERP__DATABASE__LOADER_USER"] == "erp-loader"

    def test_an_entry_of_env_overrides_the_variable_of_the_same_name(self) -> None:
        documents = self.CHART.render("--set", "env.ERP__DATABASE__NAME=other")
        assert self.values(documents)["ERP__DATABASE__NAME"] == "other"

    @pytest.mark.parametrize("options", [[], ["--set", "env.ERP__DATABASE__NAME=other"]])
    def test_no_variable_name_appears_twice(self, options: List[str]) -> None:
        container = self.CHART.service_container(self.CHART.render(*options))
        names = [str(entry["name"]) for entry in self.CHART.env(container)]
        assert len(names) == len(set(names))

    def test_the_passwords_volume_names_the_secret_and_gives_two_passwords(self) -> None:
        documents = self.CHART.render()
        volumes = self.CHART.service_pod(documents)["spec"]["volumes"]  # type: ignore[index]
        volume = next(volume for volume in volumes if volume["name"] == "database-passwords")  # type: ignore[attr-defined,union-attr]
        assert volume["secret"]["secretName"] == DatabaseChart.SECRET
        assert sorted(item["key"] for item in volume["secret"]["items"]) == ["owner-password", "service-password"]
        assert sorted(item["path"] for item in volume["secret"]["items"]) == ["owner-password", "service-password"]
        mounts = self.CHART.service_container(documents)["volumeMounts"]
        mount = next(mount for mount in mounts if mount["name"] == "database-passwords")  # type: ignore[attr-defined,union-attr]
        assert mount["mountPath"] == "/run/secrets/database"
        assert mount["readOnly"] is True

    def test_the_service_never_receives_the_loader_password(self) -> None:
        volumes = self.CHART.service_pod(self.CHART.render())["spec"]["volumes"]  # type: ignore[index]
        assert "loader-password" not in str(volumes)

    @pytest.mark.parametrize("external", [False, True])
    def test_no_secret_is_rendered(self, external: bool) -> None:
        documents = self.CHART.render(*(self.CHART.external() if external else []))
        assert self.CHART.of_kind(documents, "Secret") == []

    @pytest.mark.parametrize("external", [False, True])
    def test_a_password_variable_ends_in_file_or_key_and_holds_a_path_or_an_entry_name(self, external: bool) -> None:
        documents = self.CHART.render(*(self.CHART.external() if external else []))
        found = 0
        for container in self.containers(documents):
            for entry in self.CHART.env(container):
                name = str(entry["name"])
                if "PASSWORD" not in name:
                    continue
                found += 1
                assert name.endswith("_FILE") or name.endswith("_KEY")
                assert str(entry["value"]).startswith(("database/", "/run/secrets/database/"))
        assert found >= 1

    def test_the_script_reads_the_passwords_from_their_files_only(self) -> None:
        config = self.CHART.find(self.CHART.render(), "ConfigMap", DatabaseChart.DATABASE)
        script = str(config["data"]["create-users.sh"])  # type: ignore[index]
        assert "/run/secrets/database/service-password" in script
        assert "/run/secrets/database/loader-password" in script
        assert "PASSWORD '" not in script
        assert 'PASSWORD "' not in script
        assert "PASSWORD=" not in script
