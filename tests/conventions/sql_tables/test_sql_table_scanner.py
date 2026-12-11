from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List

import pytest
from sqlalchemy import (
    DDL,
    BigInteger,
    CheckConstraint,
    Column,
    Computed,
    ForeignKeyConstraint,
    Index,
    Integer,
    LargeBinary,
    MetaData,
    PrimaryKeyConstraint,
    Table,
    Text,
    UniqueConstraint,
    Uuid,
    event,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, TIMESTAMP

from tests.conventions.sql_tables.sql_table_scanner import SqlTableScanner


class TestSqlTableScanner:
    """The tests of the scanner that compares SQLAlchemy tables with the page of their database.

    Attributes:
        PAGE (str): The file name of the demo page.
        BUILT_BY (str): The line that names the ticket that builds a table.
        LATER (str): The line that names a ticket whose tables are not in the code yet.
        PAGE_TEXT (str): The text of the demo page, with the ticket lines to fill in.
        CLEAN (Dict[str, str]): The options that build tables that follow the page, which a test overrides one by one.
    """

    PAGE: ClassVar[str] = "demo-database.md"
    BUILT_BY: ClassVar[str] = "- **Built by:** [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53)\n"
    LATER: ClassVar[str] = "- **Built by:** [T1.99](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-99)\n"
    PAGE_TEXT: ClassVar[str] = (
        "# The demo database\n\n## Tables\n\n"
        "### `demo.ticket`\n\nOne ticket.\n\n- **Service user may:** read, add, change, delete\n{built}\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n"
        "| `number` | `integer` | no | 1 or more |\n"
        "| `github_id` | `bigint` | no | - |\n"
        "| `title` | `text` | yes | 1 to 200 characters |\n"
        "| `status` | `text` | no | one of `received`, `planned`, default `received` |\n"
        "| `release` | `text` | yes | like `3.4.0` |\n"
        "| `reason` | `text` | yes | 1 to 500 characters |\n"
        "| `changed_at` | `timestamptz` | yes | - |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n"
        "| primary key | `number` | One ticket |\n"
        "| unique | `github_id` | One ticket by its GitHub id |\n"
        "| index | `status`, `changed_at` descending, `number` | The list, page by page |\n"
        "| index, where `status = 'planned'` | `release` | The tickets of a release |\n\n"
        "### `demo.note`\n\nOne note.\n\n- **Service user may:** read, add\n{built}\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n"
        "| `id` | `uuid` | no | default `uuidv7()` |\n"
        "| `ticket_number` | `integer` | no | - |\n"
        "| `kind` | `text` | no | one of `a`, `b` |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n"
        "| primary key | `id` | - |\n"
        "| foreign key to `demo.ticket`, deleted with it | `ticket_number` | - |\n"
        "| index | `ticket_number` | The notes of a ticket |\n"
        "| unique, where `kind = 'a'` | `ticket_number` | One note of kind a |\n\n"
        "### `demo.shot`\n\nOne picture.\n\n- **Service user may:** read\n{built}\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n"
        "| `company_id` | `text` | no | 1 to 128 characters |\n"
        "| `document` | `jsonb` | no | an object |\n"
        "| `country` | `text` | yes | computed from `document` and stored |\n"
        "| `png` | `bytea` | no | 5 MiB at most, stored uncompressed |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n"
        "| primary key | `company_id` | One company |\n\n"
        "### `demo.later`\n\nA table of a later ticket.\n\n- **Service user may:** read\n{later}\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n"
        "| `id` | `integer` | no | - |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n"
        "| primary key | `id` | - |\n"
    )
    CLEAN: ClassVar[Dict[str, str]] = {
        "drop_table": "",
        "extra_table": "",
        "drop_column": "",
        "extra_column": "",
        "number_type": "integer",
        "title_nullable": "yes",
        "status_default": "received",
        "number_check": "number >= 1",
        "status_check": "status IN ('received', 'planned')",
        "primary_key": "number",
        "unique": "yes",
        "first_index": "yes",
        "first_index_unique": "",
        "first_index_order": "desc",
        "first_index_tail": "number",
        "second_index_where": "status = 'planned'",
        "foreign_key": "CASCADE",
        "where_unique": "yes",
        "computed": "yes",
        "storage": "yes",
    }

    def write_page(self, root: Path) -> Path:
        """Write the demo page in the data model folder of a tree.

        Args:
            root (Path): The folder that receives the tree.

        Returns:
            Path: The root, once the page is written.
        """
        page = root / "docs/specs/03-technical/data-model" / self.PAGE
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(self.PAGE_TEXT.format(built=self.BUILT_BY, later=self.LATER), encoding="utf-8")
        return root

    def ticket(self, metadata: MetaData, o: Dict[str, str]) -> None:
        """Add the ``demo.ticket`` table to the metadata, as the options say.

        Args:
            metadata (MetaData): The metadata that receives the table.
            o (Dict[str, str]): The options of the table, as in ``CLEAN``.
        """
        with_reason = o["drop_column"] != "reason"
        default = text(f"'{o['status_default']}'") if o["status_default"] else None
        columns: List[Column] = [
            Column("number", BigInteger if o["number_type"] == "bigint" else Integer, nullable=False),
            Column("github_id", BigInteger, nullable=False),
            Column("title", Text, nullable=o["title_nullable"] != ""),
            Column("status", Text, nullable=False, server_default=default),
            Column("release", Text),
            Column("changed_at", TIMESTAMP(timezone=True)),
        ]
        if with_reason:
            columns.append(Column("reason", Text))
        if o["extra_column"]:
            columns.append(Column("surplus", Text))
        checks = [
            CheckConstraint("char_length(title) BETWEEN 1 AND 200", name="ticket_title_check"),
            CheckConstraint("release ~ '^[0-9]+[.][0-9]+[.][0-9]+$'", name="ticket_release_check"),
        ]
        if with_reason:
            checks.append(CheckConstraint("char_length(reason) BETWEEN 1 AND 500", name="ticket_reason_check"))
        if o["number_check"]:
            checks.append(CheckConstraint(o["number_check"], name="ticket_number_check"))
        if o["status_check"]:
            checks.append(CheckConstraint(o["status_check"], name="ticket_status_check"))
        table = Table(
            "ticket", metadata, *columns, *checks, PrimaryKeyConstraint(*o["primary_key"].split(",")), schema="demo"
        )
        if o["unique"]:
            table.append_constraint(UniqueConstraint("github_id", name="ticket_github_id_key"))
        if o["first_index"]:
            changed = table.c.changed_at.desc() if o["first_index_order"] else table.c.changed_at
            Index(
                "ticket_status_idx",
                table.c.status,
                changed,
                table.c[o["first_index_tail"]],
                unique=bool(o["first_index_unique"]),
            )
        Index("ticket_release_idx", table.c.release, postgresql_where=text(o["second_index_where"]))

    def note(self, metadata: MetaData, o: Dict[str, str]) -> None:
        """Add the ``demo.note`` table to the metadata, as the options say.

        Args:
            metadata (MetaData): The metadata that receives the table.
            o (Dict[str, str]): The options of the table, as in ``CLEAN``.
        """
        keys: List[ForeignKeyConstraint] = []
        if o["foreign_key"] != "absent":
            keys.append(
                ForeignKeyConstraint(["ticket_number"], ["demo.ticket.number"], ondelete=o["foreign_key"] or None)
            )
        table = Table(
            "note",
            metadata,
            Column("id", Uuid, nullable=False, server_default=text("uuidv7()")),
            Column("ticket_number", Integer, nullable=False),
            Column("kind", Text, nullable=False),
            CheckConstraint("kind IN ('a', 'b')", name="note_kind_check"),
            PrimaryKeyConstraint("id"),
            *keys,
            schema="demo",
        )
        Index("note_ticket_number_idx", table.c.ticket_number)
        Index(
            "note_ticket_number_kind_idx",
            table.c.ticket_number,
            unique=bool(o["where_unique"]),
            postgresql_where=text("kind = 'a'"),
        )

    def shot(self, metadata: MetaData, o: Dict[str, str]) -> None:
        """Add the ``demo.shot`` table to the metadata, as the options say.

        Args:
            metadata (MetaData): The metadata that receives the table.
            o (Dict[str, str]): The options of the table, as in ``CLEAN``.
        """
        country = (
            Column("country", Text, Computed("document ->> 'country'", persisted=True))
            if o["computed"]
            else Column("country", Text)
        )
        table = Table(
            "shot",
            metadata,
            Column("company_id", Text, nullable=False, primary_key=True),
            Column("document", JSONB, nullable=False),
            country,
            Column("png", LargeBinary, nullable=False),
            CheckConstraint("char_length(company_id) BETWEEN 1 AND 128", name="shot_company_id_check"),
            CheckConstraint("jsonb_typeof(document) = 'object'", name="shot_document_check"),
            CheckConstraint("octet_length(png) <= 5242880", name="shot_png_check"),
            schema="demo",
        )
        if o["storage"]:
            event.listen(table, "after_create", DDL("ALTER TABLE demo.shot ALTER COLUMN png SET STORAGE EXTERNAL"))

    def metadata(self, **changes: str) -> MetaData:
        """Build the metadata of the demo tables, with the options of ``CLEAN`` changed as asked.

        Args:
            **changes (str): The options to change, by name.

        Returns:
            MetaData: The metadata of the tables.
        """
        o = {**self.CLEAN, **changes}
        metadata = MetaData()
        self.ticket(metadata, o)
        if o["drop_table"] != "note":
            self.note(metadata, o)
        self.shot(metadata, o)
        if o["extra_table"]:
            Table("extra", metadata, Column("id", Integer, primary_key=True), schema="demo")
        return metadata

    def test_tables_that_follow_their_page_have_no_difference(self, tmp_path: Path) -> None:
        """Check that tables built as the page says give no difference.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        root = self.write_page(tmp_path)
        assert SqlTableScanner(root).differences(self.metadata(), self.PAGE) == []

    def test_a_table_of_a_ticket_none_of_whose_tables_is_in_the_code_is_left_out(self, tmp_path: Path) -> None:
        """Check that a page table of a ticket that has no table in the code is not compared, and gives no difference.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        root = self.write_page(tmp_path)
        assert "demo.later" not in self.metadata().tables
        assert SqlTableScanner(root).differences(self.metadata(), self.PAGE) == []

    def test_a_table_of_a_ticket_built_in_the_code_is_reported_when_it_is_missing(self, tmp_path: Path) -> None:
        """Check that a table that the page lists, of a ticket that is in the code, is reported when it is missing.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        root = self.write_page(tmp_path)
        differences = SqlTableScanner(root).differences(self.metadata(drop_table="note"), self.PAGE)
        assert any("note" in line for line in differences)

    def test_a_table_of_the_code_that_the_page_does_not_have_is_reported(self, tmp_path: Path) -> None:
        """Check that a table of the code that the page does not list is reported.
        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
        """
        root = self.write_page(tmp_path)
        differences = SqlTableScanner(root).differences(self.metadata(extra_table="yes"), self.PAGE)
        assert any("extra" in line for line in differences)

    @pytest.mark.parametrize(
        ("changes", "mention"),
        [
            pytest.param({"drop_column": "reason"}, "reason", id="a-missing-column"),
            pytest.param({"extra_column": "yes"}, "surplus", id="an-extra-column"),
            pytest.param({"number_type": "bigint"}, "number", id="another-type"),
            pytest.param({"title_nullable": ""}, "title", id="another-emptiness"),
            pytest.param({"status_default": ""}, "status", id="a-missing-default"),
            pytest.param({"status_default": "planned"}, "status", id="another-default"),
            pytest.param({"number_check": ""}, "number", id="a-missing-check"),
            pytest.param({"number_check": "number >= 2"}, "number", id="another-check"),
            pytest.param({"status_check": "status IN ('received')"}, "status", id="another-list-of-values"),
            pytest.param({"primary_key": "number,github_id"}, "ticket", id="another-primary-key"),
            pytest.param({"unique": ""}, "github_id", id="a-missing-unique-constraint"),
            pytest.param({"foreign_key": ""}, "note", id="another-delete-rule-of-a-foreign-key"),
            pytest.param({"foreign_key": "absent"}, "note", id="a-missing-foreign-key"),
            pytest.param({"first_index": ""}, "ticket", id="a-missing-index"),
            pytest.param({"first_index_tail": "github_id"}, "ticket", id="other-columns-of-an-index"),
            pytest.param({"first_index_order": ""}, "ticket", id="another-order-of-an-index"),
            pytest.param({"first_index_unique": "yes"}, "ticket", id="an-index-that-is-unique-and-should-not-be"),
            pytest.param({"where_unique": ""}, "note", id="an-index-that-is-not-unique-and-should-be"),
            pytest.param({"second_index_where": "status = 'studied'"}, "ticket", id="another-condition-of-an-index"),
            pytest.param({"computed": ""}, "country", id="a-column-not-computed"),
            pytest.param({"storage": ""}, "png", id="a-column-not-stored-uncompressed"),
        ],
    )
    def test_each_breach_is_reported(self, tmp_path: Path, changes: Dict[str, str], mention: str) -> None:
        """Check that each change that makes a table differ from its page is reported, naming what differs.

        Args:
            tmp_path (Path): The temporary folder that holds the tree under test.
            changes (Dict[str, str]): The options that change the tables.
            mention (str): The word that a reported difference must hold.
        """
        root = self.write_page(tmp_path)
        differences = SqlTableScanner(root).differences(self.metadata(**changes), self.PAGE)
        assert any(mention in line for line in differences)
