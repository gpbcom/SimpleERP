from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from typing import ClassVar, Dict, List, Tuple, Union

# Third-party imports
import sqlalchemy
from pydantic import JsonValue
from sqlalchemy import text

# First-party imports
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.outbox.event import OutboxEventTable
from common_storage_lib.tables.outbox.value import OutboxEventValueTable


class OutboxEventDatabase:
    """Create the two outbox tables in one schema, write them, and describe them from the catalogue of the database.

    Attributes:
        TYPES (Dict[str, str]): The PostgreSQL type name that each type of the specification page stands for.
        COLUMNS_SQL (str): The query that lists the columns of a table, with their type and emptiness.
        KEYS_SQL (str): The query that lists the primary key, the unique keys and the indexes of a table.
        schema (str): The schema that holds the tables.
        engine (sqlalchemy.Engine): The engine of the test database, which translates ``outbox`` to ``schema``.
    """

    TYPES: ClassVar[Dict[str, str]] = {
        "bigint": "bigint",
        "text": "text",
        "numeric": "numeric",
        "boolean": "boolean",
        "timestamptz": "timestamp with time zone",
    }
    COLUMNS_SQL: ClassVar[str] = """
        SELECT a.attname, pg_catalog.format_type(a.atttypid, a.atttypmod), NOT a.attnotnull
        FROM pg_catalog.pg_attribute a
        JOIN pg_catalog.pg_class c ON c.oid = a.attrelid
        JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
        WHERE n.nspname = :schema AND c.relname = :name AND a.attnum > 0 AND NOT a.attisdropped
        ORDER BY a.attnum
    """
    KEYS_SQL: ClassVar[str] = """
        SELECT x.indisprimary, x.indisunique, pg_catalog.pg_get_expr(x.indpred, x.indrelid),
            (SELECT array_agg(a.attname ORDER BY k.ord)
             FROM unnest(x.indkey) WITH ORDINALITY AS k(attnum, ord)
             JOIN pg_catalog.pg_attribute a ON a.attrelid = x.indrelid AND a.attnum = k.attnum)
        FROM pg_catalog.pg_index x
        JOIN pg_catalog.pg_class t ON t.oid = x.indrelid
        JOIN pg_catalog.pg_namespace n ON n.oid = t.relnamespace
        WHERE n.nspname = :schema AND t.relname = :name
    """

    def __init__(self, url: str, schema: str) -> None:
        """Build the engine, without connecting.

        Args:
            url (str): The URL of the test database.
            schema (str): The schema that holds the tables.
        """
        self.schema = schema
        self.engine = sqlalchemy.create_engine(url).execution_options(
            schema_translate_map={OutboxEventTable.SCHEMA: schema}
        )

    def create(self) -> None:
        """Create the event table, then its value table, with their constraints and indexes, in the schema."""
        TableBase.metadata.create_all(self.engine, tables=[OutboxEventTable.__table__, OutboxEventValueTable.__table__])

    def dispose(self) -> None:
        """Release the pool of the engine."""
        self.engine.dispose()

    def insert(self, values: Dict[str, Union[JsonValue, datetime]]) -> None:
        """Insert one event in its own committed transaction.

        Args:
            values (Dict[str, Union[JsonValue, datetime]]): The value of each column to write.
        """
        with self.engine.begin() as connection:
            connection.execute(OutboxEventTable.__table__.insert().values(**values))

    def insert_value(self, values: Dict[str, Union[JsonValue, datetime]]) -> None:
        """Insert one value row in its own committed transaction.

        Args:
            values (Dict[str, Union[JsonValue, datetime]]): The value of each column to write.
        """
        with self.engine.begin() as connection:
            connection.execute(OutboxEventValueTable.__table__.insert().values(**values))

    def row(self, **changes: Union[JsonValue, datetime]) -> Dict[str, Union[JsonValue, datetime]]:
        """Build the values of a valid event, with the given columns changed.

        Args:
            **changes (Union[JsonValue, datetime]): The columns to set instead of the defaults, or to add.

        Returns:
            Dict[str, Union[JsonValue, datetime]]: The values of one event, ready for ``insert``.
        """
        row: Dict[str, Union[JsonValue, datetime]] = {
            "event_id": "evt-1",
            "event_type": "customer-created",
            "company_id": "C-TEST-1",
            "occurred_at": datetime(2026, 1, 1, tzinfo=UTC),
        }
        row.update(changes)
        return row

    def value(self, **changes: Union[JsonValue, datetime]) -> Dict[str, Union[JsonValue, datetime]]:
        """Build the values of a valid text value row of the event ``evt-1``, with the given columns changed.

        Args:
            **changes (Union[JsonValue, datetime]): The columns to set instead of the defaults, or to add.

        Returns:
            Dict[str, Union[JsonValue, datetime]]: The values of one row, ready for ``insert_value``.
        """
        row: Dict[str, Union[JsonValue, datetime]] = {
            "event_id": "evt-1",
            "path": "/name",
            "kind": "text",
            "text_value": "Acme",
        }
        row.update(changes)
        return row

    def count(self, table: str) -> int:
        """Count the rows of one table of the schema.

        Args:
            table (str): The name of the table.

        Returns:
            int: The number of rows.
        """
        with self.engine.connect() as connection:
            return int(connection.execute(text(f'SELECT count(*) FROM "{self.schema}"."{table}"')).scalar_one())

    def delete_events(self) -> None:
        """Delete every event, in its own committed transaction."""
        with self.engine.begin() as connection:
            connection.execute(OutboxEventTable.__table__.delete())

    def columns(self, table: str) -> List[Tuple[str, str, bool]]:
        """Read the columns of a table from the catalogue of the database.

        Args:
            table (str): The name of the table.

        Returns:
            List[Tuple[str, str, bool]]: The name, the type and the emptiness of each column, in table order.
        """
        with self.engine.connect() as connection:
            rows = connection.execute(text(self.COLUMNS_SQL), {"schema": self.schema, "name": table}).all()
        return [(name, type_, bool(empty)) for name, type_, empty in rows]

    def keys(self, table: str) -> List[Tuple[str, str, Tuple[str, ...]]]:
        """Read the primary key, the unique keys and the indexes of a table from the catalogue.

        Args:
            table (str): The name of the table.

        Returns:
            List[Tuple[str, str, Tuple[str, ...]]]: The kind, the condition and the columns of each one, sorted.
        """
        with self.engine.connect() as connection:
            rows = connection.execute(text(self.KEYS_SQL), {"schema": self.schema, "name": table}).all()
        keys: List[Tuple[str, str, Tuple[str, ...]]] = []
        for primary, unique, predicate, columns in rows:
            kind = "primary key" if primary else "unique" if unique else "index"
            where = (predicate or "").lower()
            while where.startswith("(") and where.endswith(")"):
                where = where[1:-1]
            keys.append((kind, where, tuple(columns)))
        return sorted(keys)

    def tables(self) -> List[str]:
        """List the tables of the schema.

        Returns:
            List[str]: The name of each table that the schema holds, sorted.
        """
        with self.engine.connect() as connection:
            return sorted(
                connection.execute(
                    text("SELECT table_name FROM information_schema.tables WHERE table_schema = :schema"),
                    {"schema": self.schema},
                ).scalars()
            )
