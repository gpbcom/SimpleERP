from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.storage_declarations.declaration_scanner import DeclarationScanner


class TestDeclarations:
    """The test that only the storage library declares tables, engines and database settings (D601)."""

    def test_the_repository_declares_nothing_outside_the_library(self) -> None:
        """Check that the scanner finds no table, engine or database setting outside the library."""
        assert DeclarationScanner(ROOT).findings() == []
