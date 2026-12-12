from __future__ import annotations

import shutil
from pathlib import Path
from typing import ClassVar, Dict

import pytest
import yaml

from tests.infra.helm.devops.database.helpers import DatabaseChart


class TestDevopsDatabases:
    """The tests of the ``devops`` chart against the ``devops`` entry of ``conf/databases.yaml``.

    Attributes:
        DATABASES (Path): The database settings declared once by the common storage library.
        VALUES (Path): The values of the chart.
        CHART (DatabaseChart): The rendered chart.
    """

    DATABASES: ClassVar[Path] = (
        Path(__file__).resolve().parents[4] / "backend/shared/common-storage-lib/conf/databases.yaml"
    )
    VALUES: ClassVar[Path] = DatabaseChart.CHART / "values.yaml"
    CHART: ClassVar[DatabaseChart] = DatabaseChart()

    def entry(self) -> Dict[str, str]:
        """Read the ``devops`` entry of the database settings.

        Returns:
            Dict[str, str]: The users and the password keys of the ``devops`` database.
        """
        data = yaml.safe_load(self.DATABASES.read_text(encoding="utf-8"))
        return dict(data["databases"]["devops"])

    def test_the_users_of_the_values_are_the_ones_of_the_devops_entry(self) -> None:
        """Check that the owner, service and loader users of ``values.yaml`` equal the ``devops`` entry."""
        users = yaml.safe_load(self.VALUES.read_text(encoding="utf-8"))["database"]["users"]
        entry = self.entry()
        assert users == {
            "owner": entry["owner_user"],
            "service": entry["service_user"],
            "loader": entry["loader_user"],
        }

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_password_files_of_the_secret_are_the_keys_of_the_devops_entry(self) -> None:
        """Check that the secret files mounted for the service are the password keys of the ``devops`` entry."""
        entry = self.entry()
        pod = self.CHART.service_pod(self.CHART.render())
        volume = next(v for v in pod["spec"]["volumes"] if v["name"] == "database-passwords")  # type: ignore[index,union-attr]
        paths = sorted(f"database/{item['path']}" for item in volume["secret"]["items"])
        assert paths == sorted([entry["owner_password_key"], entry["service_password_key"]])

    @pytest.mark.skipif(shutil.which("helm") is None, reason="helm is not on the PATH")
    def test_the_deployment_sets_only_the_host_and_the_name_of_the_database(self) -> None:
        """Check that the deployment sets no database variable but the host and the name."""
        container = self.CHART.service_container(self.CHART.render())
        names = sorted(str(item["name"]) for item in self.CHART.env(container) if "DATABASE" in str(item["name"]))
        assert names == ["ERP__DATABASE__HOST", "ERP__DATABASE__NAME"]
