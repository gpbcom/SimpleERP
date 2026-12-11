from __future__ import annotations

from tests.conventions.file_stores.file_store_scanner import FileStoreScanner
from tests.conventions.helpers import ROOT


class TestFileStores:
    """The tests of the file stores of the services of this repository."""

    def test_no_service_stores_data_in_a_file(self) -> None:
        """Check that no storage or service layer of the repository uses a file as its database."""
        assert FileStoreScanner(ROOT).file_stores() == []

    def test_no_service_configures_a_path_below_data(self) -> None:
        """Check that no ``conf/app.yaml`` of the repository configures a path below ``data/``."""
        assert FileStoreScanner(ROOT).configured_paths() == []
