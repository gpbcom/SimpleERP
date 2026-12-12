from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.storage_json.json_column_scanner import JsonColumnScanner


class TestJsonColumns:
    """The test that no table, migration or repository of the repository uses JSON (D601)."""

    def test_the_repository_has_no_json_in_its_database_code(self) -> None:
        """Check that the scanner finds no JSON column, JSON function or JSON write in ``backend/``."""
        assert JsonColumnScanner(ROOT).findings() == []
