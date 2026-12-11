from __future__ import annotations

import re
from pathlib import Path
from typing import ClassVar, Dict, FrozenSet, List, Set, Tuple

from sqlalchemy import Connection, Engine, text

from tests.conventions.data_model.data_model_scanner import DataModelScanner


class SqlDatabaseScanner:
    """Compare a migrated database with one made from the tables, and its rights with the page of its database (D596).

    Attributes:
        MODEL (str): The folder of the data model, relative to the root.
        SYSTEM (FrozenSet[str]): The schemas that PostgreSQL owns.
        LEFT_OUT (FrozenSet[str]): The tables that a migration tool keeps and the tables never hold.
        PRIVILEGES (Dict[str, str]): The table privilege that each word of a page grants.
        OTHERS (Tuple[str, ...]): The table privileges that no page grants to anyone.
        COLUMNS (str): The query that reads the columns.
        CONSTRAINTS (str): The query that reads the constraints.
        INDEXES (str): The query that reads the indexes.
        TABLES (str): The query that reads the tables.
        root (Path): The root of the tree.
    """

    MODEL: ClassVar[str] = "docs/specs/03-technical/data-model"
    SYSTEM: ClassVar[FrozenSet[str]] = frozenset({"pg_catalog", "information_schema", "pg_toast"})
    LEFT_OUT: ClassVar[FrozenSet[str]] = frozenset({"alembic_version"})
    PRIVILEGES: ClassVar[Dict[str, str]] = {"read": "SELECT", "add": "INSERT", "change": "UPDATE", "delete": "DELETE"}
    OTHERS: ClassVar[Tuple[str, ...]] = ("TRUNCATE", "REFERENCES", "TRIGGER")
    COLUMNS: ClassVar[str] = (
        "SELECT n.nspname || '.' || c.relname, a.attname, format_type(a.atttypid, a.atttypmod), a.attnotnull::text, "
        "coalesce(pg_get_expr(d.adbin, d.adrelid), ''), a.attgenerated::text, a.attstorage::text "
        "FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace "
        "LEFT JOIN pg_attrdef d ON d.adrelid = a.attrelid AND d.adnum = a.attnum "
        "WHERE c.relkind IN ('r', 'p') AND a.attnum > 0 AND NOT a.attisdropped "
        "AND n.nspname <> ALL (:system) AND c.relname <> ALL (:left_out)"
    )
    CONSTRAINTS: ClassVar[str] = (
        "SELECT n.nspname || '.' || c.relname, k.conname, pg_get_constraintdef(k.oid) "
        "FROM pg_constraint k JOIN pg_class c ON c.oid = k.conrelid JOIN pg_namespace n ON n.oid = c.relnamespace "
        "WHERE n.nspname <> ALL (:system) AND c.relname <> ALL (:left_out)"
    )
    INDEXES: ClassVar[str] = (
        "SELECT schemaname || '.' || tablename, indexname, indexdef FROM pg_indexes "
        "WHERE schemaname <> ALL (:system) AND tablename <> ALL (:left_out)"
    )
    TABLES: ClassVar[str] = (
        "SELECT n.nspname || '.' || c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace "
        "WHERE c.relkind IN ('r', 'p') AND n.nspname <> ALL (:system) AND c.relname <> ALL (:left_out)"
    )

    def __init__(self, root: Path) -> None:
        """Initialise the scanner.

        Args:
            root (Path): The root of the tree, where the data model pages are.
        """
        self.root = root

    ####################################################################################################################
    # Internal Helpers Methods
    ####################################################################################################################

    def _catalogue(self, engine: Engine) -> Dict[str, str]:
        """Read what a database holds: its tables, columns, constraints and indexes.

        Args:
            engine (Engine): The database.

        Returns:
            Dict[str, str]: What each item is, by a name that starts with its table.
        """
        arguments = {"system": sorted(self.SYSTEM), "left_out": sorted(self.LEFT_OUT)}
        items: Dict[str, str] = {}
        with engine.connect() as connection:
            for (table,) in connection.execute(text(self.TABLES), arguments):
                items[table] = "table"
            for table, column, *described in connection.execute(text(self.COLUMNS), arguments):
                items[f"{table} column {column}"] = " | ".join(described)
            for table, name, definition in connection.execute(text(self.CONSTRAINTS), arguments):
                items[f"{table} constraint {name}"] = definition
            for table, name, definition in connection.execute(text(self.INDEXES), arguments):
                items[f"{table} index {name}"] = definition
        return items

    def _loader_rights(self, page_text: str) -> Dict[str, List[str]]:
        """Read what the loader user may do in each schema, from the page's table of schemas.

        Args:
            page_text (str): The page.

        Returns:
            Dict[str, List[str]]: The words of the rights, by schema, empty when the loader has none.
        """
        rights: Dict[str, List[str]] = {}
        for line in page_text.splitlines():
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if line.startswith("| `") and len(cells) == 4 and re.fullmatch(r"`[a-z0-9_]+`", cells[0]):
                words = [word.strip().lower() for word in cells[3].split(",")]
                rights[cells[0].strip("`")] = [word for word in words if word in self.PRIVILEGES]
        return rights

    def _has(self, connection: Connection, function: str, user: str, target: str, privilege: str) -> bool:
        """Ask PostgreSQL whether a user holds a privilege.

        Args:
            connection (Connection): The open connection.
            function (str): ``has_table_privilege`` or ``has_schema_privilege``.
            user (str): The user.
            target (str): The table or the schema.
            privilege (str): The privilege.

        Returns:
            bool: The answer.
        """
        query = text(f"SELECT {function}(:user, :target, :privilege)")
        return bool(connection.execute(query, {"user": user, "target": target, "privilege": privilege}).scalar())

    ####################################################################################################################
    # Publicly Exposed Methods
    ####################################################################################################################

    def schema_differences(self, migrated: Engine, created: Engine) -> List[str]:
        """Find what a migrated database does not hold that a database made by ``create_all`` does, and the reverse.

        Args:
            migrated (Engine): The database the migrations built.
            created (Engine): The database ``metadata.create_all`` built.

        Returns:
            List[str]: One message per difference in the tables, columns (type, emptiness, default, generated
                expression, storage), constraints and indexes, empty when equal. ``alembic_version`` is left out.
        """
        left, right = self._catalogue(migrated), self._catalogue(created)
        found = [f"{name}: only the created database has it" for name in sorted(set(right) - set(left))]
        found += [f"{name}: only the migrated database has it" for name in sorted(set(left) - set(right))]
        found += [
            f"{name}: the migrated database has {left[name]!r}, the created one has {right[name]!r}"
            for name in sorted(set(left) & set(right))
            if left[name] != right[name]
        ]
        return found

    def right_differences(self, migrated: Engine, page: str, service_user: str, loader_user: str) -> List[str]:
        """Find the rights of the two users that the page of the database does not give.

        Args:
            migrated (Engine): The database the migrations built.
            page (str): The file name of the page, in the data model folder.
            service_user (str): The user of the service.
            loader_user (str): The user of the loader.

        Returns:
            List[str]: One message per table or schema where a user has more or less than the page gives.

        Notes:
            - Only the tables the migrated database holds are compared, so a table that a later ticket builds is left
              out.
        """
        loader = self._loader_rights((self.root / self.MODEL / page).read_text(encoding="utf-8"))
        arguments = {"system": sorted(self.SYSTEM), "left_out": sorted(self.LEFT_OUT)}
        with migrated.connect() as connection:
            built = {table for (table,) in connection.execute(text(self.TABLES), arguments)}
        tables = {
            name: table
            for name, table in DataModelScanner(self.root).tables().items()
            if table.page.endswith(f"/{page}") and name in built
        }
        schemas: Set[str] = {name.split(".")[0] for name in tables}
        found: List[str] = []
        with migrated.connect() as connection:
            for schema in sorted(schemas):
                for user, wanted in ((service_user, True), (loader_user, bool(loader.get(schema)))):
                    if self._has(connection, "has_schema_privilege", user, schema, "USAGE") != wanted:
                        found.append(f"{schema}: {user} {'lacks' if wanted else 'has'} the usage of the schema")
                    if self._has(connection, "has_schema_privilege", user, schema, "CREATE"):
                        found.append(f"{schema}: {user} may create in the schema")
            for name, table in sorted(tables.items()):
                words = {
                    service_user: {self.PRIVILEGES[word] for word in table.rights if word in self.PRIVILEGES},
                    loader_user: {self.PRIVILEGES[word] for word in loader.get(name.split(".")[0], [])},
                }
                for user, granted in words.items():
                    for privilege in (*self.PRIVILEGES.values(), *self.OTHERS):
                        has = self._has(connection, "has_table_privilege", user, name, privilege)
                        if has != (privilege in granted):
                            found.append(f"{name}: {user} {'has' if has else 'lacks'} {privilege}, against the page")
        return found
