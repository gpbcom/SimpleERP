from __future__ import annotations

# Standard library imports
from abc import ABC
from collections.abc import Hashable
from logging import Logger, getLogger
from typing import Dict, List, Optional, Type

# Third-party imports
import sqlalchemy
from pydantic import JsonValue
from sqlalchemy import RowMapping, Select

# First-party imports
from common_storage_lib.database.statements import Statements
from common_storage_lib.tables.base.table import TableBase
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.database import Database


class SqlRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT], ABC
):
    """The base of the repositories kept in PostgreSQL, with the helpers that run a statement through ``Statements``.

    Attributes:
        database (Database): The open database the statements run on, never opened by the repository.
        statements (Statements): The statement helpers of the library, on this database.
        logger (Logger): Logger instance.

    Notes:
        - Each helper joins the transaction open in the current task, or opens and commits its own.
        - **The statements are SQLAlchemy expressions, never text.**
    """

    def __init__(self, database: Database, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            database (Database): The open database the statements run on.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.database = database
        self.statements = Statements(database)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _values_of(self, row: TableBase) -> Dict[str, JsonValue]:
        """Give the column values of a row an adapter made, leaving out the columns the server fills.

        Args:
            row (TableBase): The row.

        Returns:
            Dict[str, JsonValue]: The value of each column the server or SQLAlchemy does not fill.

        Notes:
            - The rule is the library's ``Statements.column_values``, held once.
        """
        self.logger.debug("Give the columns of a row of %s.", type(row).__name__)
        return dict(self.statements.column_values(row))

    async def _all(self, statement: sqlalchemy.Executable) -> List[RowMapping]:
        """Run a statement and read every row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            List[RowMapping]: The rows, empty when none matches.
        """
        self.logger.debug("Run a statement for all its rows.")
        return [row._mapping for row in await self.statements.rows(statement)]

    async def _one(self, statement: sqlalchemy.Executable) -> Optional[RowMapping]:
        """Run a statement and read its first row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            Optional[RowMapping]: The first row, or ``None`` when none matches.
        """
        self.logger.debug("Run a statement for its first row.")
        row = await self.statements.first(statement)
        return None if row is None else row._mapping

    async def _run(self, statement: sqlalchemy.Executable) -> int:
        """Run a statement that changes rows.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            int: The number of rows it changed.
        """
        self.logger.debug("Run a statement that changes rows.")
        return await self.statements.execute(statement)

    async def _add(self, rows: List[TableBase]) -> int:
        """Insert rows, one statement per table.

        Args:
            rows (List[TableBase]): The rows to insert.

        Returns:
            int: The number of rows inserted.
        """
        self.logger.debug("Add %d rows.", len(rows))
        return await self.statements.add(rows)

    async def _records[RowT: TableBase](self, table: Type[RowT], statement: Select) -> List[RowT]:
        """Run a select and read its rows as rows of a table class.

        Args:
            table (Type[RowT]): The table class of the rows.
            statement (Select): The select to run.

        Returns:
            List[RowT]: The rows, empty when none matches.
        """
        self.logger.debug("Run a statement for the rows of %s.", table.__name__)
        return await self.statements.records(table, statement)
