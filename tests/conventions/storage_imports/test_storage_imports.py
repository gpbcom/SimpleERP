from __future__ import annotations

from tests.conventions.helpers import ROOT
from tests.conventions.storage_imports.storage_import_scanner import StorageImportScanner


class TestStorageImports:
    """The test that the imports of the storage library follow D601 and its ``importers.yaml``."""

    def test_the_repository_imports_the_library_as_importers_yaml_says(self) -> None:
        """Check that the scanner finds no import of the library, or of a service by it, that D601 forbids."""
        assert StorageImportScanner(ROOT).findings() == []
