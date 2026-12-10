from __future__ import annotations

import shutil
from typing import ClassVar, List

import pytest

from erp_harness.models.json_types import JsonTypes
from tests.infra.helm.devops.database.helpers import DatabaseChart


@pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
class TestDatabaseServer:
    CHART: ClassVar[DatabaseChart] = DatabaseChart()
    PASSWORDS: ClassVar[List[str]] = ["owner-password", "service-password", "loader-password"]

    def claim(self, documents: List[JsonTypes.Object]) -> JsonTypes.Object:
        statefulset = self.CHART.find(documents, "StatefulSet", DatabaseChart.DATABASE)
        claims = statefulset["spec"]["volumeClaimTemplates"]  # type: ignore[index]
        assert len(claims) == 1  # type: ignore[arg-type]
        return claims[0]  # type: ignore[index,return-value]

    def volume(self, documents: List[JsonTypes.Object], name: str) -> JsonTypes.Object:
        volumes = self.CHART.database_pod(documents)["spec"]["volumes"]  # type: ignore[index]
        return next(volume for volume in volumes if volume["name"] == name)  # type: ignore[attr-defined,union-attr]

    def mount(self, documents: List[JsonTypes.Object], name: str) -> JsonTypes.Object:
        mounts = self.CHART.database_container(documents)["volumeMounts"]
        return next(mount for mount in mounts if mount["name"] == name)  # type: ignore[attr-defined,union-attr]

    def database_services(self, documents: List[JsonTypes.Object]) -> List[JsonTypes.Object]:
        return [
            document
            for document in self.CHART.of_kind(documents, "Service")
            if document["metadata"]["name"] == DatabaseChart.DATABASE  # type: ignore[index]
        ]

    def test_by_default_one_stateful_set_with_one_replica_is_rendered(self) -> None:
        documents = self.CHART.render()
        assert len(self.CHART.of_kind(documents, "StatefulSet")) == 1
        statefulset = self.CHART.find(documents, "StatefulSet", DatabaseChart.DATABASE)
        assert statefulset["spec"]["replicas"] == 1  # type: ignore[index]
        assert statefulset["spec"]["serviceName"] == DatabaseChart.DATABASE  # type: ignore[index]

    def test_the_image_is_the_one_of_the_compose_file(self) -> None:
        container = self.CHART.database_container(self.CHART.render())
        assert container["image"] == self.CHART.compose_image()

    def test_the_claim_is_data_with_the_size_of_the_values(self) -> None:
        claim = self.claim(self.CHART.render())
        assert claim["metadata"]["name"] == "data"  # type: ignore[index]
        assert claim["spec"]["resources"]["requests"]["storage"] == "10Gi"  # type: ignore[index]
        assert claim["spec"]["accessModes"] == ["ReadWriteOnce"]  # type: ignore[index]

    def test_the_size_follows_its_value(self) -> None:
        claim = self.claim(self.CHART.render("--set", "database.storage.size=40Gi"))
        assert claim["spec"]["resources"]["requests"]["storage"] == "40Gi"  # type: ignore[index]

    def test_the_claim_is_mounted_at_the_postgres_data_folder(self) -> None:
        assert self.mount(self.CHART.render(), "data")["mountPath"] == "/var/lib/postgresql"

    def test_the_claims_are_retained_when_the_set_is_deleted_or_scaled(self) -> None:
        statefulset = self.CHART.find(self.CHART.render(), "StatefulSet", DatabaseChart.DATABASE)
        assert statefulset["spec"]["persistentVolumeClaimRetentionPolicy"] == {  # type: ignore[index]
            "whenDeleted": "Retain",
            "whenScaled": "Retain",
        }

    def test_a_class_name_reaches_the_claim(self) -> None:
        claim = self.claim(self.CHART.render("--set", "database.storage.className=fast"))
        assert claim["spec"]["storageClassName"] == "fast"  # type: ignore[index]

    def test_an_empty_class_name_writes_no_storage_class_name(self) -> None:
        assert "storageClassName" not in self.claim(self.CHART.render())["spec"]  # type: ignore[operator]

    def test_the_claim_holds_no_version_label(self) -> None:
        labels = self.claim(self.CHART.render())["metadata"]["labels"]  # type: ignore[index]
        assert labels == {"app.kubernetes.io/name": "devops-database", "app.kubernetes.io/instance": "simpleerp"}

    def test_the_service_selects_the_database_pods_on_the_port(self) -> None:
        documents = self.CHART.render()
        service = self.CHART.find(documents, "Service", DatabaseChart.DATABASE)
        pod = self.CHART.database_pod(documents)
        assert service["spec"]["type"] == "ClusterIP"  # type: ignore[index]
        assert service["spec"]["ports"][0]["port"] == DatabaseChart.PORT  # type: ignore[index]
        assert service["spec"]["ports"][0]["targetPort"] == "postgres"  # type: ignore[index]
        selector = service["spec"]["selector"]  # type: ignore[index]
        assert selector
        assert all(pod["metadata"]["labels"][key] == value for key, value in selector.items())  # type: ignore[index,attr-defined]

    def test_the_container_port_is_named_postgres(self) -> None:
        ports = self.CHART.database_container(self.CHART.render())["ports"]
        assert [(port["name"], port["containerPort"]) for port in ports] == [  # type: ignore[attr-defined,union-attr]
            ("postgres", DatabaseChart.PORT)
        ]

    def test_the_pod_mounts_no_service_account_token(self) -> None:
        pod = self.CHART.database_pod(self.CHART.render())
        assert pod["spec"]["automountServiceAccountToken"] is False  # type: ignore[index]

    @pytest.mark.parametrize("probe", ["startupProbe", "readinessProbe", "livenessProbe"])
    def test_every_probe_runs_pg_isready(self, probe: str) -> None:
        command = self.CHART.database_container(self.CHART.render())[probe]["exec"]["command"]  # type: ignore[index]
        assert "pg_isready" in " ".join(command)  # type: ignore[arg-type]

    def test_the_three_passwords_are_mounted_from_the_secret_of_the_values(self) -> None:
        documents = self.CHART.render()
        volume = self.volume(documents, "database-passwords")
        assert volume["secret"]["secretName"] == DatabaseChart.SECRET  # type: ignore[index]
        assert sorted(item["key"] for item in volume["secret"]["items"]) == sorted(self.PASSWORDS)  # type: ignore[index,union-attr]
        mount = self.mount(documents, "database-passwords")
        assert mount["mountPath"] == "/run/secrets/database"
        assert mount["readOnly"] is True

    def test_the_secret_name_follows_its_value(self) -> None:
        documents = self.CHART.render("--set", "database.secretName=other-secret")
        assert self.volume(documents, "database-passwords")["secret"]["secretName"] == "other-secret"  # type: ignore[index]

    def test_the_config_map_holds_the_create_users_script(self) -> None:
        documents = self.CHART.render()
        config = self.CHART.find(documents, "ConfigMap", DatabaseChart.DATABASE)
        assert list(config["data"]) == ["create-users.sh"]  # type: ignore[call-overload]
        assert self.volume(documents, "create-users")["configMap"]["name"] == DatabaseChart.DATABASE  # type: ignore[index]
        assert self.mount(documents, "create-users")["mountPath"] == "/docker-entrypoint-initdb.d"

    @pytest.mark.parametrize("kind", ["StatefulSet", "ConfigMap"])
    def test_with_an_external_server_the_own_resources_are_not_rendered(self, kind: str) -> None:
        assert self.CHART.of_kind(self.CHART.render(*self.CHART.external()), kind) == []

    def test_with_an_external_server_no_claim_and_no_database_service_are_rendered(self) -> None:
        documents = self.CHART.render(*self.CHART.external())
        assert self.CHART.of_kind(documents, "PersistentVolumeClaim") == []
        assert self.database_services(documents) == []

    def test_with_an_external_server_the_chart_renders_four_resources(self) -> None:
        assert len(self.CHART.render(*self.CHART.external())) == 4

    def test_by_default_the_chart_renders_eight_resources(self) -> None:
        assert len(self.CHART.render()) == 8

    def test_disabled_renders_nothing(self) -> None:
        assert self.CHART.render("--set", "enabled=false") == []

    def test_the_services_own_selectors_do_not_match_the_database_pod(self) -> None:
        documents = self.CHART.render()
        labels = self.CHART.database_pod(documents)["metadata"]["labels"]  # type: ignore[index]
        service = self.CHART.find(documents, "Service", DatabaseChart.NAME)
        deployment = self.CHART.find(documents, "Deployment", DatabaseChart.NAME)
        selectors = [service["spec"]["selector"], deployment["spec"]["selector"]["matchLabels"]]  # type: ignore[index]
        for selector in selectors:
            assert selector
            assert not all(labels.get(key) == value for key, value in selector.items())  # type: ignore[attr-defined]
