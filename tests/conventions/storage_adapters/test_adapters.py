from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.storage_adapters.adapter_scanner import AdapterScanner


class TestAdapters:
    """The tests that every table of the storage library has its adapter (D601)."""

    def test_the_library_declares_tables(self) -> None:
        """Check that the library holds tables, so that the adapter rule judges something."""
        assert AdapterScanner(ROOT).tables()

    def test_every_table_has_its_adapter(self) -> None:
        """Check that the scanner finds no table without an adapter in the library."""
        assert AdapterScanner(ROOT).findings() == []
