from __future__ import annotations

import sqlalchemy

from erp_devops.storage.bases.database import Database


class TicketRows:
    """The rows of ``devops.user_ticket``, added and counted through a ``Database`` as the service user does.

    Attributes:
        database (Database): The open database the rows are in.
    """

    def __init__(self, database: Database) -> None:
        """Initialise the rows.

        Args:
            database (Database): The open database the rows are in.
        """
        self.database = database

    async def add(self, number: int) -> None:
        """Add one ticket.

        Args:
            number (int): The number of the ticket, which is its GitHub id too.
        """
        async with self.database.connection() as connection:
            await connection.execute(
                sqlalchemy.text("INSERT INTO devops.user_ticket (number, github_id) VALUES (:number, :number)"),
                {"number": number},
            )

    async def count(self) -> int:
        """Count the tickets.

        Returns:
            int: The number of rows.
        """
        async with self.database.connection() as connection:
            result = await connection.execute(sqlalchemy.text("SELECT count(*) FROM devops.user_ticket"))
            return int(result.scalar_one())

    async def backend_pid(self) -> int:
        """Read which server process answers the current connection.

        Returns:
            int: The process id of the PostgreSQL backend.
        """
        async with self.database.connection() as connection:
            result = await connection.execute(sqlalchemy.text("SELECT pg_backend_pid()"))
            return int(result.scalar_one())
