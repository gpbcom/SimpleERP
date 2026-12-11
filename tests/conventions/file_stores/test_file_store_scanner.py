from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest

from tests.conventions.file_stores.file_store_scanner import FileStoreScanner


class TestFileStoreScanner:
    """The tests of ``FileStoreScanner`` on small repositories written to a temporary folder.

    Attributes:
        PACKAGE (str): The folder of the service package written.
        HEAD (str): The first lines of every source file written.
    """

    PACKAGE: ClassVar[str] = "backend/demo/src/erp_demo"
    HEAD: ClassVar[str] = "from __future__ import annotations\n\n"

    def write(self, root: Path, files: Dict[str, str]) -> Path:
        """Write the files of a small repository, with a service ``Dockerfile``, below a root.

        Args:
            root (Path): The root folder.
            files (Dict[str, str]): The text of each file, by its path below the root.

        Returns:
            Path: The root, written.
        """
        base = {"pyproject.toml": "[tool.ruff]\n", "backend/demo/Dockerfile": "FROM scratch\n"}
        for name, text in {**base, **files}.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        return root

    def places(self, found: List[str]) -> List[str]:
        """Keep the path of each finding, without its reason.

        Args:
            found (List[str]): The findings of the scanner.

        Returns:
            List[str]: The ``<path>:<line>`` of each finding.
        """
        return [item.split(" ", 1)[0] for item in found]

    @pytest.mark.parametrize("layer", ["storage", "service"])
    @pytest.mark.parametrize(
        "line",
        [
            "import sqlite3",
            "import aiosqlite",
            "NAME = 'events.jsonl'",
            "NAME = 'cache.sqlite'",
            "NAME = 'cache.db'",
            "handle = open('out.txt', 'w')",
            "handle = open('out.txt', 'a')",
            "path.write_text('x')",
            "path.write_bytes(b'x')",
        ],
    )
    def test_a_file_store_is_reported(self, tmp_path: Path, layer: str, line: str) -> None:
        """Check that a file store of any kind is reported at its line, in the storage and the service layers.

        Args:
            tmp_path (Path): The temporary folder of the test.
            layer (str): The layer of the file written.
            line (str): The line of source that stores a file.
        """
        path = f"{self.PACKAGE}/{layer}/orders/order.py"
        root = self.write(tmp_path, {path: f"{self.HEAD}{line}\n"})
        assert self.places(FileStoreScanner(root).file_stores()) == [f"{path}:3"]

    @pytest.mark.parametrize(
        "line",
        [
            "handle = open('conf/app.yaml', encoding='utf-8')",
            "handle = open('conf/app.yaml', 'r', encoding='utf-8')",
            "text = path.read_text(encoding='utf-8')",
            "NAME = 'secrets/key.txt'",
            "import logging",
        ],
    )
    def test_reading_the_configuration_and_the_secrets_passes(self, tmp_path: Path, line: str) -> None:
        """Check that reading a configuration file, naming a secret and importing logging report nothing.

        Args:
            tmp_path (Path): The temporary folder of the test.
            line (str): The line of source that reads or imports.
        """
        root = self.write(tmp_path, {f"{self.PACKAGE}/storage/orders/order.py": f"{self.HEAD}{line}\n"})
        assert FileStoreScanner(root).file_stores() == []

    def test_writing_the_logs_passes(self, tmp_path: Path) -> None:
        """Check that appending to a file below ``logs/`` reports nothing.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        source = f"{self.HEAD}handle = open('logs/service.log', 'a')\n"
        root = self.write(tmp_path, {f"{self.PACKAGE}/service/orders/order.py": source})
        assert FileStoreScanner(root).file_stores() == []

    def test_a_file_store_outside_storage_and_service_is_not_reported(self, tmp_path: Path) -> None:
        """Check that a file store in the ``utils`` layer is not reported.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        root = self.write(tmp_path, {f"{self.PACKAGE}/utils/orders/order.py": f"{self.HEAD}import sqlite3\n"})
        assert FileStoreScanner(root).file_stores() == []

    def test_a_configured_path_below_data_is_reported(self, tmp_path: Path) -> None:
        """Check that a configured path below ``data/`` is reported at its line.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        root = self.write(tmp_path, {"backend/demo/conf/app.yaml": "orders:\n  store_path: data/orders\n"})
        assert self.places(FileStoreScanner(root).configured_paths()) == ["backend/demo/conf/app.yaml:2"]

    def test_a_configured_path_elsewhere_passes(self, tmp_path: Path) -> None:
        """Check that a configured path below ``logs`` reports nothing.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        root = self.write(tmp_path, {"backend/demo/conf/app.yaml": "logging:\n  folder: logs\n"})
        assert FileStoreScanner(root).configured_paths() == []
