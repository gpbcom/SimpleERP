from __future__ import annotations

from pathlib import Path

import pytest

from tests.conventions.helpers import write_tree
from tests.conventions.storage_json.json_column_scanner import JsonColumnScanner


class TestJsonColumnScanner:
    """The tests of the scanner that finds JSON in the database code, on small trees.

    Attributes:
        STORAGE (str): The path of a storage module of the small tree.
    """

    STORAGE = "backend/devops/src/erp_devops/storage/ticket.py"

    def test_a_tree_without_json_has_no_finding(self, tmp_path: Path) -> None:
        """Check that typed columns and plain constraints are not reported.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(
            tmp_path,
            {self.STORAGE: "from sqlalchemy import CheckConstraint, Text\nCheckConstraint('length(name) > 0')\n"},
        )
        assert JsonColumnScanner(tmp_path).findings() == []

    @pytest.mark.parametrize(
        "source",
        [
            "from sqlalchemy import JSON\n",
            "from sqlalchemy.dialects.postgresql import JSONB\n",
            "import sqlalchemy as sa\ncolumn = sa.JSON()\n",
            "from sqlalchemy.dialects import postgresql\ncolumn = postgresql.JSONB()\n",
        ],
    )
    def test_a_json_column_type_is_reported(self, tmp_path: Path, source: str) -> None:
        """Check that every way to write a JSON or JSONB type is reported with its path.

        Args:
            tmp_path (Path): The folder of the small tree.
            source (str): The source of the file.
        """
        write_tree(tmp_path, {self.STORAGE: source})
        findings = JsonColumnScanner(tmp_path).findings()
        assert findings
        assert all(finding.startswith(f"{self.STORAGE}:") for finding in findings)

    @pytest.mark.parametrize(
        "source",
        [
            "CheckConstraint(\"jsonb_typeof(document) = 'object'\")\n",
            "Computed(\"(document ->> 'country')\")\n",
            'Column("x", server_default=text("json_build_object()"))\n',
        ],
    )
    def test_a_json_function_in_sql_text_is_reported(self, tmp_path: Path, source: str) -> None:
        """Check that a JSON function or operator in a constraint, a computed column or a default is reported.

        Args:
            tmp_path (Path): The folder of the small tree.
            source (str): The source of the file.
        """
        write_tree(tmp_path, {self.STORAGE: source})
        assert len(JsonColumnScanner(tmp_path).findings()) == 1

    @pytest.mark.parametrize(
        ("name", "source", "count"),
        [
            ("backend/devops/src/erp_devops/storage/a.py", "import sqlalchemy\nimport json\njson.dumps({})\n", 1),
            ("backend/devops/src/erp_devops/storage/b.py", "import sqlalchemy\nmodel.model_dump_json()\n", 1),
            (
                "backend/shared/common-storage-lib/src/common_storage_lib/x.py",
                "import sqlalchemy\nmodel.model_dump_json()\n",
                1,
            ),
            ("backend/devops/src/erp_devops/service/c.py", "import json\njson.dumps({})\n", 0),
        ],
    )
    def test_a_json_write_is_reported_in_storage_modules_only(
        self, tmp_path: Path, name: str, source: str, count: int
    ) -> None:
        """Check that a JSON dump is reported in a storage or library module, and not in a service module.

        Args:
            tmp_path (Path): The folder of the small tree.
            name (str): The path of the file.
            source (str): The source of the file.
            count (int): The number of findings expected.
        """
        write_tree(tmp_path, {name: source})
        assert len(JsonColumnScanner(tmp_path).findings()) == count

    def test_an_http_client_that_sends_json_is_not_reported(self, tmp_path: Path) -> None:
        """Check that a storage module that imports ``httpx`` only and dumps JSON writes nothing to PostgreSQL.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        source = "import httpx\n\n\ndef send(model):\n    return httpx.post('/x', content=model.model_dump_json())\n"
        write_tree(tmp_path, {"backend/shared/metering/src/erp_metering/storage/server/client.py": source})
        assert JsonColumnScanner(tmp_path).findings() == []

    def test_the_findings_are_sorted_and_name_their_line(self, tmp_path: Path) -> None:
        """Check that findings are sorted and read ``<path>:<line>: <reason>``.

        Args:
            tmp_path (Path): The folder of the small tree.
        """
        write_tree(tmp_path, {self.STORAGE: "from sqlalchemy import JSON\nimport sqlalchemy as sa\nsa.JSONB\n"})
        findings = JsonColumnScanner(tmp_path).findings()
        assert findings == sorted(findings)
        assert findings[0].startswith(f"{self.STORAGE}:1: ")
