from __future__ import annotations

# Standard library imports
from abc import ABC
from collections.abc import Hashable
from logging import Logger, getLogger
from typing import List, Optional

# Third-party imports
import sqlalchemy
from sqlalchemy import RowMapping

# First-party imports
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.database import Database


class SqlRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](
    BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT], ABC
):
    """The base of the repositories kept in PostgreSQL, with the three helpers that run a statement.

    Attributes:
        database (Database): The open database the statements run on, never opened by the repository.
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
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    async def _all(self, statement: sqlalchemy.Executable) -> List[RowMapping]:
        """Run a statement and read every row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            List[RowMapping]: The rows, empty when none matches.
        """
        self.logger.debug("Run a statement for all its rows.")
        async with self.database.connection() as connection:
            result = await connection.execute(statement)
            return list(result.mappings().all())

    async def _one(self, statement: sqlalchemy.Executable) -> Optional[RowMapping]:
        """Run a statement and read its first row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            Optional[RowMapping]: The first row, or ``None`` when none matches.
        """
        self.logger.debug("Run a statement for its first row.")
        async with self.database.connection() as connection:
            result = await connection.execute(statement)
            return result.mappings().first()

    async def _run(self, statement: sqlalchemy.Executable) -> int:
        """Run a statement that changes rows.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            int: The number of rows it changed.
        """
        self.logger.debug("Run a statement that changes rows.")
        async with self.database.connection() as connection:
            result = await connection.execute(statement)
            return int(result.rowcount)
