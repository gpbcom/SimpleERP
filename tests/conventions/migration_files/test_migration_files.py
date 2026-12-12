"""An Alembic revision may hold its module-level names in common_storage_lib/migrations/<schema>/versions only."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict

import pytest

from tests.conventions.convention_scanner import ConventionScanner
from tests.conventions.helpers import ROOT


class TestMigrationFiles:
    """The tests of where an Alembic revision may keep its module-level names.

    Attributes:
        SERVICE (str): The package of the service written.
        LIBRARY (str): The package of ``common-storage-lib``.
        VERSIONS (str): The folder of the revisions of one schema of the library.
        REVISION (str): The source of a clean revision.
        LAYERS (Dict[str, str]): The files that make two services with their layers.
    """

    SERVICE: ClassVar[str] = "backend/sales/src/erp_sales"
    LIBRARY: ClassVar[str] = "backend/shared/common-storage-lib/src/common_storage_lib"
    VERSIONS: ClassVar[str] = f"{LIBRARY}/migrations/devops/versions"
    REVISION: ClassVar[str] = (
        '"""Create the quotes."""\n\n'
        "from __future__ import annotations\n\n"
        "from alembic import op\n\n"
        'revision = "0001"\n'
        "down_revision = None\n"
        "branch_labels = None\n"
        "depends_on = None\n\n\n"
        "def upgrade() -> None:\n    op.execute('SELECT 1')\n\n\n"
        "def downgrade() -> None:\n    op.execute('SELECT 1')\n"
    )
    LAYERS: ClassVar[Dict[str, str]] = {
        "backend/sales/Dockerfile": "FROM scratch\n",
        "backend/stock/Dockerfile": "FROM scratch\n",
        f"{SERVICE}/api/__init__.py": "",
        f"{SERVICE}/service/__init__.py": "",
        f"{SERVICE}/storage/__init__.py": "",
    }

    def scanner(self, root: Path, files: Dict[str, str]) -> ConventionScanner:
        """Write the layers of two services and the given files below a root, then scan them.

        Args:
            root (Path): The root folder.
            files (Dict[str, str]): The text of each extra file, by its path below the root.

        Returns:
            ConventionScanner: The scanner of the root.
        """
        for name, text in {**self.LAYERS, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return ConventionScanner(root)

    def test_the_names_of_a_revision_are_accepted_in_the_versions_folder(self, tmp_path: Path) -> None:
        """Check that a revision in the versions folder of a schema of the library holds no offending module-level code.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        scanner = self.scanner(tmp_path, {f"{self.VERSIONS}/revision_0001.py": self.REVISION})
        assert scanner.module_level_code() == []

    @pytest.mark.parametrize(
        "name",
        [
            f"{SERVICE}/storage/migrations/versions/revision_0001.py",
            f"{SERVICE}/storage/migrations/migrator.py",
            f"{LIBRARY}/migrations/devops/migrator.py",
            f"{LIBRARY}/migrations/devops/env.py",
            f"{LIBRARY}/tables/devops/ticket.py",
            f"{LIBRARY}/migrations/devops/versions/helpers/revision_0001.py",
            f"{LIBRARY}/database/versions/revision_0001.py",
            f"{SERVICE}/service/migrations/versions/revision_0001.py",
        ],
    )
    def test_the_names_of_a_revision_are_refused_outside_the_versions_folder(self, tmp_path: Path, name: str) -> None:
        """Check that the names of a revision are refused anywhere but the versions folder of a schema of the library.

        Args:
            tmp_path (Path): The temporary folder of the test.
            name (str): The path of the revision below the root.
        """
        scanner = self.scanner(tmp_path, {name: self.REVISION})
        assert scanner.module_level_code() != []

    def test_the_names_of_a_revision_are_refused_in_another_package_than_a_service(self, tmp_path: Path) -> None:
        """Check that the names of a revision are refused in a package that is not a service.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        name = "backend/shared/x/src/x_lib/migrations/devops/versions/revision_0001.py"
        assert self.scanner(tmp_path, {name: self.REVISION}).module_level_code() != []

    @pytest.mark.parametrize(
        "extra",
        ["LIMIT = 5\n", "logger = getLogger(__name__)\n", "def helper() -> None: ...\n"],
    )
    def test_other_module_level_code_is_refused_in_a_revision(self, tmp_path: Path, extra: str) -> None:
        """Check that a constant, a logger or a function after the revision is reported in its file.

        Args:
            tmp_path (Path): The temporary folder of the test.
            extra (str): The module-level code added after the revision.
        """
        path = f"{self.VERSIONS}/revision_0001.py"
        scanner = self.scanner(tmp_path, {path: f"{self.REVISION}\n\n{extra}"})
        assert [line.split(":")[0] for line in scanner.module_level_code()] == [path]

    def test_a_revision_that_is_clean_reports_nothing_beside_one_that_is_not(self, tmp_path: Path) -> None:
        """Check that a clean revision adds nothing to the report of a file that is not clean.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        files = {
            f"{self.VERSIONS}/revision_0001.py": self.REVISION,
            f"{self.SERVICE}/service/quote.py": "LIMIT = 5\n",
        }
        assert self.scanner(tmp_path, files).module_level_code() == [f"{self.SERVICE}/service/quote.py:1 Assign"]

    def test_the_revisions_of_every_schema_are_accepted(self, tmp_path: Path) -> None:
        """Check that a revision of each schema folder of the library holds no offending module-level code.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        files = {
            f"{self.LIBRARY}/migrations/{schema}/versions/revision_0001.py": self.REVISION
            for schema in ("source", "outbox")
        }
        assert self.scanner(tmp_path, files).module_level_code() == []

    def test_the_revisions_of_the_repository_hold_no_other_module_level_code(self) -> None:
        """Check that no revision of the repository holds module-level code beyond the names of a revision."""
        offenders = ConventionScanner(ROOT).module_level_code()
        assert [line for line in offenders if "/migrations/" in line and "/versions/" in line] == []
