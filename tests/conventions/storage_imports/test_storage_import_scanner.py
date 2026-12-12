from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict

import pytest

from tests.conventions.helpers import STORAGE_IMPORTERS_FILE, write_tree
from tests.conventions.storage_imports.storage_import_scanner import StorageImportScanner


class TestStorageImportScanner:
    """The tests of the scanner that judges who imports the storage library, on small trees.

    Attributes:
        SERVICE (str): The folder of the package of a service in the small tree.
        LIBRARY (str): The folder of the library's package in the small tree.
        BASE (Dict[str, str]): A clean tree: a service that imports its tables from ``storage/`` and lists itself.
    """

    SERVICE: ClassVar[str] = "backend/devops/src/erp_devops"
    LIBRARY: ClassVar[str] = "backend/shared/common-storage-lib/src/common_storage_lib"
    BASE: ClassVar[Dict[str, str]] = {
        "backend/devops/Dockerfile": "FROM x\n",
        f"{SERVICE}/storage/ticket.py": "from common_storage_lib.tables.devops.ticket import TicketTable\n",
        STORAGE_IMPORTERS_FILE: "devops: [erp_devops]\n",
    }

    def test_a_tree_that_follows_the_rules_has_no_finding(self, tmp_path: Path) -> None:
        """Check that a listed importer in ``storage/`` is not reported.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, self.BASE)
        assert StorageImportScanner(tmp_path).findings() == []

    def test_a_package_missing_from_importers_is_reported(self, tmp_path: Path) -> None:
        """Check that an import of a schema that ``importers.yaml`` does not list for the package is reported.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {**self.BASE, STORAGE_IMPORTERS_FILE: "devops: []\n"})
        findings = StorageImportScanner(tmp_path).findings()
        assert any(finding.startswith(f"{self.SERVICE}/storage/ticket.py:1: ") for finding in findings)

    def test_an_importers_entry_that_no_import_supports_is_reported(self, tmp_path: Path) -> None:
        """Check that a package listed under a schema it does not import is reported at its schema line.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {**self.BASE, STORAGE_IMPORTERS_FILE: "devops: [erp_devops]\nsource: [erp_devops]\n"})
        findings = StorageImportScanner(tmp_path).findings()
        assert len(findings) == 1
        assert findings[0].startswith(f"{STORAGE_IMPORTERS_FILE}:2: ")

    def test_a_missing_importers_file_is_reported(self, tmp_path: Path) -> None:
        """Check that a tree without ``importers.yaml`` is reported.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {"backend/devops/Dockerfile": "FROM x\n"})
        assert StorageImportScanner(tmp_path).findings() == [f"{STORAGE_IMPORTERS_FILE}:1: importers.yaml is missing."]

    @pytest.mark.parametrize(
        ("name", "count"),
        [
            ("service/jobs/database_job.py", 0),
            ("storage/other.py", 0),
            ("service/ticket.py", 1),
            ("api/dependencies.py", 1),
        ],
    )
    def test_a_service_imports_the_library_in_storage_and_its_startup_job_only(
        self, tmp_path: Path, name: str, count: int
    ) -> None:
        """Check that an import of the library outside ``storage/`` and the startup job is reported.

        Args:
            tmp_path (Path): The folder of the small tree.
            name (str): The path of the module, relative to the package of the service.
            count (int): The number of findings expected.
        """
        write_tree(tmp_path, {**self.BASE, f"{self.SERVICE}/{name}": "import common_storage_lib\n"})
        assert len(StorageImportScanner(tmp_path).findings()) == count

    @pytest.mark.parametrize(
        ("source", "count"),
        [
            ("from erp_models.base import Base\n", 0),
            ("from erp_devops.service.ticket import TicketService\n", 1),
            ("import erp_outbox\n", 1),
            ("from common_storage_lib.database import engine\n", 0),
        ],
    )
    def test_the_library_imports_the_models_and_no_other_package(self, tmp_path: Path, source: str, count: int) -> None:
        """Check that the library importing a service or another library is reported.

        Args:
            tmp_path (Path): The folder of the small tree.
            source (str): The source of a module of the library.
            count (int): The number of findings expected.
        """
        write_tree(tmp_path, {**self.BASE, f"{self.LIBRARY}/database/engine.py": source})
        assert len(StorageImportScanner(tmp_path).findings()) == count
