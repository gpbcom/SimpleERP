from __future__ import annotations

from pathlib import Path
from typing import ClassVar

import pytest

from tests.conventions.helpers import STORAGE_LIBRARY, write_tree
from tests.conventions.storage_adapters.adapter_scanner import AdapterScanner


class TestAdapterScanner:
    """The tests of the scanner that finds tables without an adapter, on small trees.

    Attributes:
        PACKAGE (str): The folder of the library's package in the small tree.
        TABLE (str): The source of a table module.
        ADAPTER (str): The source of the adapter of that table.
    """

    PACKAGE: ClassVar[str] = f"{STORAGE_LIBRARY}/src/common_storage_lib"
    TABLE: ClassVar[str] = "class TicketTable(TableBase):\n    pass\n"
    ADAPTER: ClassVar[str] = (
        "class TicketAdapter(TableAdapter):\n    @property\n    def table(self):\n        return TicketTable\n"
    )

    def test_a_table_with_its_adapter_has_no_finding(self, tmp_path: Path) -> None:
        """Check that a table whose adapter is at the same path is not reported.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(
            tmp_path,
            {
                f"{self.PACKAGE}/tables/devops/github/ticket.py": self.TABLE,
                f"{self.PACKAGE}/adapters/devops/github/ticket.py": self.ADAPTER,
            },
        )
        assert AdapterScanner(tmp_path).findings() == []

    def test_a_table_without_an_adapter_is_reported(self, tmp_path: Path) -> None:
        """Check that a table with no adapter module is reported at its line.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {f"{self.PACKAGE}/tables/devops/ticket.py": f"import x\n{self.TABLE}"})
        findings = AdapterScanner(tmp_path).findings()
        assert len(findings) == 1
        assert findings[0].startswith(f"{self.PACKAGE}/tables/devops/ticket.py:2: ")

    @pytest.mark.parametrize(
        "adapter",
        [
            "class TicketAdapter(object):\n    @property\n    def table(self):\n        return TicketTable\n",
            "class TicketAdapter(TableAdapter):\n    @property\n    def table(self):\n        return OtherTable\n",
            "class TicketAdapter(TableAdapter):\n    def table(self):\n        return TicketTable\n",
            "class OtherAdapter(TableAdapter):\n    @property\n    def table(self):\n        return TicketTable\n",
        ],
    )
    def test_an_adapter_that_does_not_fit_is_reported(self, tmp_path: Path, adapter: str) -> None:
        """Check that a wrong base, table, property or name leaves the table without an adapter.

        Args:
            tmp_path (Path): The folder of the small tree.
            adapter (str): The source of the adapter module.
        """
        write_tree(
            tmp_path,
            {
                f"{self.PACKAGE}/tables/devops/ticket.py": self.TABLE,
                f"{self.PACKAGE}/adapters/devops/ticket.py": adapter,
            },
        )
        assert len(AdapterScanner(tmp_path).findings()) == 1

    def test_the_bases_are_left_alone(self, tmp_path: Path) -> None:
        """Check that a table of the ``base`` folder needs no adapter.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {f"{self.PACKAGE}/tables/base/audited.py": "class AuditedTable(TableBase):\n    pass\n"})
        assert AdapterScanner(tmp_path).findings() == []

    def test_an_adapter_with_a_subscripted_base_is_found(self, tmp_path: Path) -> None:
        """Check that an adapter whose base is subscripted, as ``TableAdapter[Ticket, TicketTable]``, is accepted.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        adapter = self.ADAPTER.replace("(TableAdapter)", "(TableAdapter[Ticket, TicketTable])")
        write_tree(
            tmp_path,
            {
                f"{self.PACKAGE}/tables/devops/ticket.py": self.TABLE,
                f"{self.PACKAGE}/adapters/devops/ticket.py": adapter,
            },
        )
        assert AdapterScanner(tmp_path).findings() == []
