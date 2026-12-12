from __future__ import annotations

from pathlib import Path

import pytest

from tests.conventions.helpers import write_tree
from tests.conventions.storage_declarations.declaration_scanner import DeclarationScanner


class TestDeclarationScanner:
    """The tests of the scanner that finds tables and engines declared outside the library, on small trees.

    Attributes:
        SERVICE (str): The path of a storage module of a service in the small tree.
    """

    SERVICE = "backend/devops/src/erp_devops/storage/ticket.py"

    @pytest.mark.parametrize(
        "source",
        [
            "from sqlalchemy.orm import DeclarativeBase\nclass Base(DeclarativeBase):\n    pass\n",
            "class Ticket:\n    __tablename__ = 'ticket'\n",
            "from sqlalchemy import Table\nTable('ticket', metadata)\n",
            "import sqlalchemy\nsqlalchemy.MetaData()\n",
            "create_engine('postgresql://')\n",
            "create_async_engine('postgresql://')\n",
        ],
    )
    def test_a_declaration_outside_the_library_is_reported(self, tmp_path: Path, source: str) -> None:
        """Check that a base, a table name, a table, a metadata or an engine in a service is reported.

        Args:
            tmp_path (Path): The folder of the small tree.
            source (str): The source of the file.
        """
        write_tree(tmp_path, {self.SERVICE: source})
        findings = DeclarationScanner(tmp_path).findings()
        assert len(findings) == 1
        assert findings[0].startswith(f"{self.SERVICE}:")

    @pytest.mark.parametrize(
        "name",
        [
            "backend/shared/common-storage-lib/src/common_storage_lib/tables/devops/ticket.py",
            "backend/shared/testing/src/erp_testing/database.py",
        ],
    )
    def test_the_library_and_the_test_support_may_declare(self, tmp_path: Path, name: str) -> None:
        """Check that the library and the test support are left alone.

        Args:
            tmp_path (Path): The folder of the small tree.
            name (str): The path of the file.
        """
        write_tree(tmp_path, {name: "class Ticket:\n    __tablename__ = 'ticket'\ncreate_engine('x')\n"})
        assert DeclarationScanner(tmp_path).findings() == []

    def test_a_database_section_with_more_than_a_name_and_a_host_is_reported(self, tmp_path: Path) -> None:
        """Check that a service's ``database:`` section holding a port is reported at its line.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {"backend/devops/conf/app.yaml": "a: 1\ndatabase:\n  name: x\n  host: h\n  port: 5432\n"})
        findings = DeclarationScanner(tmp_path).findings()
        assert len(findings) == 1
        assert findings[0].startswith("backend/devops/conf/app.yaml:2: ")

    def test_a_database_section_with_a_name_and_a_host_is_accepted(self, tmp_path: Path) -> None:
        """Check that a ``database:`` section holding only a name and a host is not reported.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {"backend/devops/conf/app.yaml": "database:\n  name: x\n  host: h\n"})
        assert DeclarationScanner(tmp_path).findings() == []
