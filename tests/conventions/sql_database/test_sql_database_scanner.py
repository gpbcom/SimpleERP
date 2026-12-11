from __future__ import annotations

from pathlib import Path
from typing import ClassVar, Dict, List, Tuple

import pytest
from sqlalchemy import Engine

from tests.conventions.sql_database.sql_database_scanner import SqlDatabaseScanner


class TestSqlDatabaseScanner:
    """The tests of the scanner that compares a migrated database with a created one, and the rights with a page.

    Attributes:
        PAGE (ClassVar[str]): The file name of the page of the test database.
        SERVICE_USER (ClassVar[str]): The user of the service.
        LOADER_USER (ClassVar[str]): The user of the loader.
        PAGE_TEXT (ClassVar[str]): The text of the page, which gives two schemas and two tables.
        CLEAN_SCHEMA (ClassVar[Dict[str, str]]): The parts of the table ``demo.thing``, which a test changes in turn.
        RIGHTS (ClassVar[List[str]]): The statements that build the schemas and tables of the page and give its
            rights.
    """

    PAGE: ClassVar[str] = "rights-database.md"
    SERVICE_USER: ClassVar[str] = "service_user"
    LOADER_USER: ClassVar[str] = "loader_user"
    PAGE_TEXT: ClassVar[str] = (
        "# The rights database\n\n## Two schemas, three users\n\n"
        "| Schema | Holds | Service user | Loader user |\n|---|---|---|---|\n"
        "| `devops` | What the service writes | The rights given with each table | None |\n"
        "| `source` | The data of the hosted companies | Read | Read, add, change, delete |\n\n"
        "## Tables\n\n"
        "### `devops.thing`\n\nOne thing.\n\n- **Service user may:** read, add\n\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n| `id` | `integer` | no | - |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n| primary key | `id` | - |\n\n"
        "### `source.company_source`\n\nThe data of one company.\n\n- **Service user may:** read\n\n"
        "| Column | Type | Empty | Rule |\n|---|---|---|---|\n| `company_id` | `text` | no | - |\n\n"
        "| Key or index | Columns | Serves |\n|---|---|---|\n| primary key | `company_id` | - |\n"
    )
    CLEAN_SCHEMA: ClassVar[Dict[str, str]] = {
        "title_type": "text",
        "title_default": "'a'",
        "title_null": "NOT NULL",
        "png": "yes",
        "check": "char_length(title) BETWEEN 1 AND 200",
        "generated": "document ->> 'country'",
        "storage": "EXTERNAL",
        "index": "(title) WHERE title <> ''",
        "unique": "",
    }
    RIGHTS: ClassVar[List[str]] = [
        "CREATE SCHEMA devops",
        "CREATE SCHEMA source",
        "CREATE TABLE devops.thing (id integer PRIMARY KEY)",
        "CREATE TABLE source.company_source (company_id text PRIMARY KEY)",
        "GRANT USAGE ON SCHEMA devops TO service_user",
        "GRANT USAGE ON SCHEMA source TO service_user, loader_user",
        "GRANT SELECT, INSERT ON devops.thing TO service_user",
        "GRANT SELECT ON source.company_source TO service_user",
        "GRANT SELECT, INSERT, UPDATE, DELETE ON source.company_source TO loader_user",
    ]

    def run(self, engine: Engine, statements: List[str]) -> None:
        """Run each statement, in one transaction.

        Args:
            engine (Engine): The database to run the statements on.
            statements (List[str]): The statements to run, in order.
        """
        with engine.begin() as connection:
            for statement in statements:
                connection.exec_driver_sql(statement)

    def schema(self, **changes: str) -> List[str]:
        """Build the statements of the table ``demo.thing``, changed by the given parts.

        Args:
            **changes (str): The parts of ``CLEAN_SCHEMA`` to replace, such as the type or the default of the title.

        Returns:
            List[str]: The statements that create the schema, the table and its storage and index.
        """
        o = {**self.CLEAN_SCHEMA, **changes}
        png = "png bytea, " if o["png"] else ""
        check = f", CONSTRAINT thing_title_check CHECK ({o['check']})" if o["check"] else ""
        unique = f", {o['unique']}" if o["unique"] else ""
        default = f"DEFAULT {o['title_default']}" if o["title_default"] else ""
        statements = [
            "CREATE SCHEMA demo",
            f"CREATE TABLE demo.thing (id integer PRIMARY KEY, title {o['title_type']} {o['title_null']} {default}, "
            f"document jsonb NOT NULL, country text GENERATED ALWAYS AS ({o['generated']}) STORED, "
            f"{png}note text{check}{unique})",
        ]
        if o["png"]:
            statements.append(f"ALTER TABLE demo.thing ALTER COLUMN png SET STORAGE {o['storage']}")
        if o["index"]:
            statements.append(f"CREATE INDEX thing_title_idx ON demo.thing {o['index']}")
        return statements

    def write_page(self, root: Path) -> Path:
        """Write the page of the test database in the data model folder of a tree.

        Args:
            root (Path): The root of the tree.

        Returns:
            Path: The root of the tree.
        """
        page = root / "docs/specs/03-technical/data-model" / self.PAGE
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(self.PAGE_TEXT, encoding="utf-8")
        return root

    def right_differences(self, root: Path, database: Engine, changes: List[str]) -> List[str]:
        """Build the schemas of the page, apply the changes, and return the differences from the rights of the page.

        Args:
            root (Path): The root of the tree, where the page is written.
            database (Engine): The database to build and scan.
            changes (List[str]): The statements that change the rights, after the ones of the page.

        Returns:
            List[str]: The differences the scanner finds.
        """
        self.run(database, [*self.RIGHTS, *changes])
        scanner = SqlDatabaseScanner(self.write_page(root))
        return scanner.right_differences(database, self.PAGE, self.SERVICE_USER, self.LOADER_USER)

    def test_two_databases_made_the_same_way_have_no_difference(
        self, tmp_path: Path, database_pair: Tuple[Engine, Engine]
    ) -> None:
        """Check that two databases built with the same statements have no schema difference.

        Args:
            tmp_path (Path): The temporary folder, used as the root of the scanner.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
        """
        migrated, created = database_pair
        self.run(migrated, self.schema())
        self.run(created, self.schema())
        assert SqlDatabaseScanner(tmp_path).schema_differences(migrated, created) == []

    def test_the_table_of_alembic_is_left_out(self, tmp_path: Path, database_pair: Tuple[Engine, Engine]) -> None:
        """Check that a version table that only the migrated database has is not a difference.

        Args:
            tmp_path (Path): The temporary folder, used as the root of the scanner.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
        """
        migrated, created = database_pair
        self.run(
            migrated, [*self.schema(), "CREATE TABLE public.alembic_version (version_num varchar(32) PRIMARY KEY)"]
        )
        self.run(created, self.schema())
        assert SqlDatabaseScanner(tmp_path).schema_differences(migrated, created) == []

    @pytest.mark.parametrize(
        "changes",
        [
            pytest.param({"png": ""}, id="a-column-the-migration-forgets"),
            pytest.param({"title_type": "varchar(200)"}, id="another-type"),
            pytest.param({"title_null": ""}, id="another-emptiness"),
            pytest.param({"title_default": ""}, id="a-default-the-migration-forgets"),
            pytest.param({"title_default": "'b'"}, id="another-default"),
            pytest.param({"check": ""}, id="a-check-the-migration-forgets"),
            pytest.param({"check": "char_length(title) BETWEEN 1 AND 100"}, id="another-check"),
            pytest.param({"unique": "UNIQUE (note)"}, id="a-constraint-too-many"),
            pytest.param({"index": ""}, id="an-index-the-migration-forgets"),
            pytest.param({"index": "(title)"}, id="another-condition-of-an-index"),
            pytest.param({"index": "(title, note) WHERE title <> ''"}, id="other-columns-of-an-index"),
            pytest.param({"generated": "document ->> 'name'"}, id="another-generated-column"),
            pytest.param({"storage": "MAIN"}, id="another-storage"),
        ],
    )
    def test_each_breach_of_the_migration_is_reported(
        self, tmp_path: Path, database_pair: Tuple[Engine, Engine], changes: Dict[str, str]
    ) -> None:
        """Check that a difference in a column, a constraint, an index or a storage between the databases is reported.

        Args:
            tmp_path (Path): The temporary folder, used as the root of the scanner.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
            changes (Dict[str, str]): The parts of the table that differ in the migrated database.
        """
        migrated, created = database_pair
        self.run(migrated, self.schema(**changes))
        self.run(created, self.schema())
        differences = SqlDatabaseScanner(tmp_path).schema_differences(migrated, created)
        assert any("thing" in line for line in differences)

    def test_a_table_that_only_the_created_database_has_is_reported(
        self, tmp_path: Path, database_pair: Tuple[Engine, Engine]
    ) -> None:
        """Check that a table that only the created database has is reported.

        Args:
            tmp_path (Path): The temporary folder, used as the root of the scanner.
            database_pair (Tuple[Engine, Engine]): The two empty databases.
        """
        migrated, created = database_pair
        self.run(migrated, self.schema())
        self.run(created, [*self.schema(), "CREATE TABLE demo.surplus (id integer PRIMARY KEY)"])
        differences = SqlDatabaseScanner(tmp_path).schema_differences(migrated, created)
        assert any("surplus" in line for line in differences)

    def test_the_rights_of_the_page_have_no_difference(self, tmp_path: Path, database: Engine) -> None:
        """Check that a database built with exactly the rights of the page has no right difference.

        Args:
            tmp_path (Path): The temporary folder, used as the root of the scanner.
            database (Engine): The empty database.
        """
        assert self.right_differences(tmp_path, database, []) == []

    @pytest.mark.parametrize(
        ("changes", "mention"),
        [
            pytest.param(
                ["GRANT UPDATE ON devops.thing TO service_user"], "thing", id="a-change-the-service-may-not-make"
            ),
            pytest.param(
                ["GRANT DELETE ON devops.thing TO service_user"], "thing", id="a-delete-the-service-may-not-make"
            ),
            pytest.param(["REVOKE INSERT ON devops.thing FROM service_user"], "thing", id="an-add-the-service-lacks"),
            pytest.param(["REVOKE SELECT ON devops.thing FROM service_user"], "thing", id="a-read-the-service-lacks"),
            pytest.param(
                ["GRANT SELECT ON devops.thing TO loader_user"], "loader_user", id="the-loader-in-the-schema-devops"
            ),
            pytest.param(
                ["GRANT USAGE ON SCHEMA devops TO loader_user"],
                "loader_user",
                id="the-loader-opening-the-schema-devops",
            ),
            pytest.param(
                ["GRANT INSERT ON source.company_source TO service_user"],
                "company_source",
                id="the-service-writing-in-the-schema-source",
            ),
            pytest.param(
                ["REVOKE SELECT ON source.company_source FROM service_user"],
                "company_source",
                id="the-service-not-reading-the-schema-source",
            ),
            pytest.param(
                ["REVOKE DELETE ON source.company_source FROM loader_user"],
                "company_source",
                id="a-right-the-loader-lacks",
            ),
        ],
    )
    def test_each_breach_of_the_rights_is_reported(
        self, tmp_path: Path, database: Engine, changes: List[str], mention: str
    ) -> None:
        """Check that a right granted or revoked against the page is reported, naming the table or the user.

        Args:
            tmp_path (Path): The temporary folder, used as the root of the scanner.
            database (Engine): The empty database.
            changes (List[str]): The statements that grant or revoke the right.
            mention (str): The text that a difference must hold.
        """
        differences = self.right_differences(tmp_path, database, changes)
        assert any(mention in line for line in differences)
