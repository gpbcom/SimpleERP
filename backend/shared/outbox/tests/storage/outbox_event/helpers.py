from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from typing import ClassVar, Dict, List, Tuple, Union

# Third-party imports
import sqlalchemy
from pydantic import JsonValue
from sqlalchemy import text

# First-party imports
from erp_outbox.storage.outbox_event.outbox_event_table import OutboxEventTable


class OutboxEventDatabase:
    """Read and write the table ``outbox_event`` of one schema, and describe its columns and keys from the catalogue.

    Attributes:
        TYPES (Dict[str, str]): The PostgreSQL type name that each type of the specification page stands for.
        COLUMNS_SQL (str): The query that lists the columns of the table, with their type and emptiness.
        KEYS_SQL (str): The query that lists the primary key, the unique keys and the indexes of the table.
        schema (str): The schema that holds the table.
        outbox (OutboxEventTable): The table under test.
        engine (sqlalchemy.Engine): The engine of the test database.
    """

    TYPES: ClassVar[Dict[str, str]] = {
        "bigint": "bigint",
        "text": "text",
        "timestamptz": "timestamp with time zone",
        "jsonb": "jsonb",
    }
    COLUMNS_SQL: ClassVar[str] = """
        SELECT a.attname, pg_catalog.format_type(a.atttypid, a.atttypmod), NOT a.attnotnull
        FROM pg_catalog.pg_attribute a
        JOIN pg_catalog.pg_class c ON c.oid = a.attrelid
        JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
        WHERE n.nspname = :schema AND c.relname = 'outbox_event' AND a.attnum > 0 AND NOT a.attisdropped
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
        WHERE n.nspname = :schema AND t.relname = 'outbox_event'
    """

    def __init__(self, url: str, schema: str) -> None:
        """Build the table description and the engine, without connecting.

        Args:
            url (str): The URL of the test database.
            schema (str): The schema that holds the table.
        """
        self.schema = schema
        self.outbox = OutboxEventTable(schema)
        self.engine = sqlalchemy.create_engine(url)

    def create(self) -> None:
        """Create the table, its constraints and its indexes in the schema."""
        self.outbox.metadata.create_all(self.engine)

    def dispose(self) -> None:
        """Release the pool of the engine."""
        self.engine.dispose()

    def insert(self, values: Dict[str, Union[JsonValue, datetime]]) -> None:
        """Insert one row in its own committed transaction.

        Args:
            values (Dict[str, Union[JsonValue, datetime]]): The value of each column to write.
        """
        with self.engine.begin() as connection:
            connection.execute(self.outbox.table.insert().values(**values))

    def row(self, **changes: Union[JsonValue, datetime]) -> Dict[str, Union[JsonValue, datetime]]:
        """Build the values of a valid event, with the given columns changed.

        Args:
            **changes (Union[JsonValue, datetime]): The columns to set instead of the defaults, or to add.

        Returns:
            Dict[str, Union[JsonValue, datetime]]: The values of one row, ready for ``insert``.
        """
        row: Dict[str, Union[JsonValue, datetime]] = {
            "event_id": "evt-1",
            "event_type": "customer-created",
            "company_id": "C-TEST-1",
            "occurred_at": datetime(2026, 1, 1, tzinfo=UTC),
            "payload": {"name": "Acme"},
        }
        row.update(changes)
        return row

    def columns(self) -> List[Tuple[str, str, bool]]:
        """Read the columns of the table from the catalogue of the database.

        Returns:
            List[Tuple[str, str, bool]]: The name, the type and the emptiness of each column, in table order.
        """
        with self.engine.connect() as connection:
            rows = connection.execute(text(self.COLUMNS_SQL), {"schema": self.schema}).all()
        return [(name, type_, bool(empty)) for name, type_, empty in rows]

    def keys(self) -> List[Tuple[str, str, Tuple[str, ...]]]:
        """Read the primary key, the unique keys and the indexes of the table from the catalogue.

        Returns:
            List[Tuple[str, str, Tuple[str, ...]]]: The kind, the condition and the columns of each one, sorted.
        """
        with self.engine.connect() as connection:
            rows = connection.execute(text(self.KEYS_SQL), {"schema": self.schema}).all()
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
            List[str]: The name of each table that the schema holds.
        """
        with self.engine.connect() as connection:
            return list(
                connection.execute(
                    text("SELECT table_name FROM information_schema.tables WHERE table_schema = :schema"),
                    {"schema": self.schema},
                ).scalars()
            )
