from __future__ import annotations

import ast
from pathlib import Path
from typing import List

import pytest


class TestNoSqlite:
    """The tests of the boundary that keeps SQLite out of ``backend/``, and of the reader that checks it.

    Attributes:
        BACKEND (Path): The ``backend/`` folder, scanned for breaches.
        SKIPPED (Set[str]): The folder names that are never scanned.
        FORBIDDEN_CLASSES (Set[str]): The names of the SQLite outbox classes no file may define.
    """

    BACKEND = Path(__file__).resolve().parents[4]
    SKIPPED = {".venv", "__pycache__", "build", "dist", "node_modules"}
    FORBIDDEN_CLASSES = {"SqliteOutboxStore", "SqliteRelayFactory"}

    def breaches(self, path: Path) -> List[str]:
        """List the SQLite imports and the forbidden class definitions of one Python file.

        Args:
            path (Path): The Python file to read.

        Returns:
            List[str]: One text per breach, empty when the file is clean.
        """
        found: List[str] = []
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                found += [
                    f"import {alias.name}"
                    for alias in node.names
                    if alias.name == "sqlite3" or alias.name.startswith("sqlite3.")
                ]
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ""
                if node.level == 0 and (module == "sqlite3" or module.startswith("sqlite3.")):
                    found.append(f"from {module} import ...")
            elif isinstance(node, ast.ClassDef) and node.name in self.FORBIDDEN_CLASSES:
                found.append(f"class {node.name}")
        return found

    def python_files(self, root: Path) -> List[Path]:
        """List the Python files under a folder, leaving out the build and environment folders.

        Args:
            root (Path): The folder to scan.

        Returns:
            List[Path]: The Python files, sorted.
        """
        return [
            path for path in sorted(root.rglob("*.py")) if not self.SKIPPED.intersection(path.relative_to(root).parts)
        ]

    @pytest.mark.parametrize(
        "source",
        [
            "import sqlite3\n",
            "import sqlite3.dbapi2\n",
            "from sqlite3 import connect\n",
            "from sqlite3.dbapi2 import Row\n",
        ],
    )
    def test_the_reader_finds_a_sqlite_import_in_a_file(self, source: str, tmp_path: Path) -> None:
        """Check that the reader flags every form of ``sqlite3`` import, so the boundary cannot be missed.

        Args:
            source (str): The source text of the file.
            tmp_path (Path): The temporary folder of the test.
        """
        path = tmp_path / "breach.py"
        path.write_text(source, encoding="utf-8")

        assert self.breaches(path)

    def test_the_reader_finds_a_class_named_after_the_sqlite_outbox(self, tmp_path: Path) -> None:
        """Check that the reader flags a class named like the removed SQLite relay factory.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        path = tmp_path / "breach.py"
        path.write_text("class SqliteRelayFactory:\n    pass\n", encoding="utf-8")

        assert self.breaches(path) == ["class SqliteRelayFactory"]

    def test_the_reader_leaves_a_clean_file_alone(self, tmp_path: Path) -> None:
        """Check that the reader reports nothing for a clean file, so the boundary raises no false alarm.

        Args:
            tmp_path (Path): The temporary folder of the test.
        """
        path = tmp_path / "clean.py"
        path.write_text("import sqlalchemy\nfrom pathlib import Path\n", encoding="utf-8")

        assert self.breaches(path) == []

    def test_no_file_of_backend_imports_sqlite3_or_defines_a_sqlite_outbox(self) -> None:
        """Check that no file of ``backend/`` imports ``sqlite3`` or defines a SQLite outbox."""
        files = self.python_files(self.BACKEND)
        found = {str(path.relative_to(self.BACKEND)): self.breaches(path) for path in files}

        assert files
        assert {name: hits for name, hits in found.items() if hits} == {}
