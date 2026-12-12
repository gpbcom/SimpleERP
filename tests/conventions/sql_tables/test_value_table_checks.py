from __future__ import annotations

from pathlib import Path
from typing import ClassVar, List

from sqlalchemy import CheckConstraint, Column, MetaData, PrimaryKeyConstraint, Table, Text

from tests.conventions.sql_tables.sql_table_scanner import SqlTableScanner


class TestValueTableChecks:
    """The tests of the checks of a table built from ``ValueColumns`` against its page.

    Attributes:
        PAGE_TEXT (str): The page of a value table, which lists the kind check but not the value check.
    """

    PAGE_TEXT: ClassVar[str] = (
        "# The demo database\n\n## Tables\n\n"
        "### `demo.item_value`\n\nOne value.\n\n- **Service user may:** read, add\n"
        "- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)\n\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n"
        "| `path` | `text` | no | - |\n"
        "| `kind` | `text` | no | one of `text`, `null` |\n"
        "| `text_value` | `text` | yes | - |\n"
        "| `number_value` | `text` | yes | - |\n"
        "| `boolean_value` | `text` | yes | - |\n"
        "| `date_value` | `text` | yes | - |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n"
        "| primary key | `path` | One value |\n"
    )

    def differences(self, tmp_path: Path, with_value_check: bool, columns: str) -> List[str]:
        """Compare a value table of the code with the page.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
            with_value_check (bool): Whether the table holds its value check.
            columns (str): The name of the ``text_value`` column in the code.

        Returns:
            List[str]: The differences the scanner reports.
        """
        page = tmp_path / "docs/specs/03-technical/data-model/demo-database.md"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(self.PAGE_TEXT, encoding="utf-8")
        metadata = MetaData()
        checks = [CheckConstraint("kind IN ('text', 'null')", name="item_value_kind_check")]
        if with_value_check:
            checks.append(CheckConstraint("text_value IS NOT NULL OR kind = 'null'", name="item_value_value_check"))
        Table(
            "item_value",
            metadata,
            Column("path", Text, nullable=False),
            Column("kind", Text, nullable=False),
            Column(columns, Text),
            Column("number_value", Text),
            Column("boolean_value", Text),
            Column("date_value", Text),
            PrimaryKeyConstraint("path"),
            *checks,
            schema="demo",
        )
        return SqlTableScanner(tmp_path).differences(metadata, "demo-database.md")

    def test_the_value_check_of_a_value_table_is_accepted(self, tmp_path: Path) -> None:
        """Check that the value check of a table built from the value columns is not reported.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        assert self.differences(tmp_path, True, "text_value") == []

    def test_a_value_check_on_another_table_is_reported(self, tmp_path: Path) -> None:
        """Check that a value check is reported on a table that lacks the value columns.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        found = self.differences(tmp_path, True, "other_value")
        assert any("item_value_value_check" in line and "not on the page" in line for line in found)
