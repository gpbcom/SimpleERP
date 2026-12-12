from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Dict, List, Optional, Tuple, Type

# Third-party imports
import sqlalchemy
from pydantic import JsonValue

# First-party imports
from common_storage_lib.database.database import Database
from common_storage_lib.tables.base.table import TableBase


class Statements:
    """The helpers that run a SQLAlchemy statement on the database, in the open transaction or in their own.

    Attributes:
        database (Database): The open database the statements run on, never opened by this class.
        logger (Logger): Logger instance.

    Notes:
        - Each helper joins the transaction open in the current task through ``Database.connection``, or opens and
          commits its own.
        - **The statements are SQLAlchemy expressions, never text.**
        - ``add`` sends one INSERT per table and per set of omitted columns, which is one per table when its rows
          leave the same columns to the server.
    """

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Initialise the helpers.

        Args:
            database (Database): The open database the statements run on.
            logger (Optional[Logger]): Logger instance.
        """
        self.database = database
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _values(self, row: TableBase) -> Tuple[Dict[str, JsonValue], Tuple[str, ...]]:
        """Read the columns of one table-class instance, and name the ones the server fills.

        Args:
            row (TableBase): The instance.

        Returns:
            Tuple[Dict[str, JsonValue], Tuple[str, ...]]: The values to insert, and the sorted names of the columns
            left out because they are ``None`` and have a server default, an identity or a default.

        Notes:
            - Runs for every event: the batch is logged at INFO by ``add``.
        """
        values = dict(self.column_values(row))
        names = [attribute.columns[0].key for attribute in sqlalchemy.inspect(type(row)).column_attrs]
        return values, tuple(sorted(name for name in names if name not in values))

    ############################
    # Publicly Exposed Methods #
    ############################

    def column_values(self, row: TableBase) -> Tuple[Tuple[str, JsonValue], ...]:
        """Give the column values of one table-class instance, leaving out the columns the server fills.

        Args:
            row (TableBase): The instance.

        Returns:
            Tuple[Tuple[str, JsonValue], ...]: The name and value of each column, in column order, but the ones that
            are ``None`` and have a server default, an identity or a default.

        Notes:
            - Pairs, never a dictionary, so that the public signature holds none (D590).
            - Runs for every event: the batch is logged at INFO by ``add`` and by the repositories that call
              ``_values_of``.
        """
        self.logger.debug("Reading the columns of one %s.", type(row).__name__)
        values: Dict[str, JsonValue] = {}
        for attribute in sqlalchemy.inspect(type(row)).column_attrs:
            column = attribute.columns[0]
            value = getattr(row, attribute.key)
            if value is None and (
                column.server_default is not None or column.identity is not None or column.default is not None
            ):
                self.logger.debug("Leave out the column %s, which the server fills.", column.key)
            else:
                values[column.key] = value
        return tuple(values.items())

    async def rows(self, statement: sqlalchemy.Executable) -> List[sqlalchemy.Row]:
        """Run a statement and read every row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            List[sqlalchemy.Row]: The rows, empty when none matches.
        """
        self.logger.info("Start reading all the rows of a statement.")
        async with self.database.connection() as connection:
            result = await connection.execute(statement)
            return list(result.all())

    async def first(self, statement: sqlalchemy.Executable) -> Optional[sqlalchemy.Row]:
        """Run a statement and read its first row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            Optional[sqlalchemy.Row]: The first row, or ``None`` when none matches.
        """
        self.logger.info("Start reading the first row of a statement.")
        async with self.database.connection() as connection:
            result = await connection.execute(statement)
            return result.first()

    async def execute(self, statement: sqlalchemy.Executable) -> int:
        """Run a statement that changes rows.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            int: The number of rows it changed.

        Notes:
            - An INSERT that returns its generated keys hides its row count, which is then the number of keys returned.
        """
        self.logger.info("Start running a statement that changes rows.")
        async with self.database.connection() as connection:
            result = await connection.execute(statement)
            if result.rowcount < 0 and isinstance(statement, sqlalchemy.Insert):
                self.logger.debug("Count the rows of an insert from the keys the server returned.")
                return len(result.inserted_primary_key_rows)
            return int(result.rowcount)

    async def add(self, rows: List[TableBase]) -> int:
        """Insert table-class instances, one INSERT per table in the order each table first appears.

        Args:
            rows (List[TableBase]): The instances to insert, of any tables.

        Returns:
            int: The number of rows inserted, 0 for an empty list that runs no statement.

        Notes:
            - A column left ``None`` that has a server default, an identity or a default is omitted, so that the
              server fills it.
        """
        self.logger.info("Start adding %d rows.", len(rows))
        groups: Dict[Tuple[Type[TableBase], Tuple[str, ...]], List[Dict[str, JsonValue]]] = {}
        for row in rows:
            values, omitted = self._values(row)
            groups.setdefault((type(row), omitted), []).append(values)
        if not groups:
            self.logger.debug("There is no row to add.")
            return 0
        added = 0
        async with self.database.connection() as connection:
            for (table, _omitted), group in groups.items():
                await connection.execute(sqlalchemy.insert(table), group)
                added += len(group)
        self.logger.info("Added %d rows.", added)
        return added

    async def records[RowT: TableBase](self, table: Type[RowT], statement: sqlalchemy.Select) -> List[RowT]:
        """Run a select of whole rows of one table and build one instance per row.

        Args:
            table (Type[RowT]): The table class of the rows.
            statement (sqlalchemy.Select): The select, of the whole rows of ``table``.

        Returns:
            List[RowT]: One instance per row, empty when none matches.
        """
        self.logger.info("Start reading the records of %s.", table.__name__)
        async with self.database.connection() as connection:
            result = await connection.execute(statement)
            return [table(**dict(mapping)) for mapping in result.mappings().all()]
