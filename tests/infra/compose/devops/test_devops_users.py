from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import yaml

from erp_harness.models.json_types import JsonTypes
from tests.infra.compose.images.helpers import COMPOSE, services


class TestDevopsUsers:
    """The tests of the database users of the ``devops`` profile against ``conf/databases.yaml``.

    Attributes:
        DATABASES (Path): The database settings declared once by the common storage library.
        SERVICES (Dict[str, JsonTypes.Object]): The services of the ``devops`` profile of the Compose file.
    """

    DATABASES: ClassVar[Path] = (
        Path(__file__).resolve().parents[4] / "backend/shared/common-storage-lib/conf/databases.yaml"
    )
    SERVICES: ClassVar[Dict[str, JsonTypes.Object]] = services(COMPOSE, "devops")

    def entry(self) -> Dict[str, str]:
        """Read the ``devops`` entry of the database settings.

        Returns:
            Dict[str, str]: The users and the password keys of the ``devops`` database.
        """
        data = yaml.safe_load(self.DATABASES.read_text(encoding="utf-8"))
        return dict(data["databases"]["devops"])

    def test_the_users_the_database_creates_are_the_ones_of_the_devops_entry(self) -> None:
        """Check that the owner, service and loader users of the database service equal the ``devops`` entry."""
        environment = self.SERVICES["devops-database"]["environment"]
        entry = self.entry()
        assert environment["POSTGRES_USER"] == entry["owner_user"]  # type: ignore[index,call-overload]
        assert environment["DATABASE_SERVICE_USER"] == entry["service_user"]  # type: ignore[index,call-overload]
        assert environment["DATABASE_LOADER_USER"] == entry["loader_user"]  # type: ignore[index,call-overload]

    def test_the_passwords_the_service_receives_are_the_files_of_the_devops_entry_keys(self) -> None:
        """Check that the secret targets of the service are the password keys of the ``devops`` entry."""
        entry = self.entry()
        targets: List[str] = [
            str(item["target"]).removeprefix("/run/secrets/")
            for item in self.SERVICES["devops"]["secrets"]  # type: ignore[union-attr]
        ]
        assert sorted(targets) == sorted([entry["owner_password_key"], entry["service_password_key"]])

    def test_the_settings_file_holds_no_password(self) -> None:
        """Check that no key of the ``devops`` entry holds a password, only the names of secret store entries."""
        entry = self.entry()
        assert all(key.endswith(("_user", "_key")) for key in entry)
