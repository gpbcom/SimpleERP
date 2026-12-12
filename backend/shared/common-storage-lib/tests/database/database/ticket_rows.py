from __future__ import annotations

import sqlalchemy

from common_storage_lib.database.database import Database


class TicketRows:
    """Reads and writes ``devops.user_ticket`` through an open ``Database``, the way the service user would.

    Attributes:
        database (Database): The open database that holds the table.
    """

    def __init__(self, database: Database) -> None:
        """Keep the database to use.

        Args:
            database (Database): The open database that holds the table.
        """
        self.database = database

    async def add(self, number: int) -> None:
        """Insert one ticket row.

        Args:
            number (int): The ticket number, written as its GitHub id as well.
        """
        statement = sqlalchemy.text("INSERT INTO devops.user_ticket (number, github_id) VALUES (:number, :number)")
        async with self.database.connection() as connection:
            await connection.execute(statement, {"number": number})

    async def count(self) -> int:
        """Count the ticket rows.

        Returns:
            int: How many rows the table holds.
        """
        async with self.database.connection() as connection:
            counted = await connection.execute(sqlalchemy.text("SELECT count(*) FROM devops.user_ticket"))
            return int(counted.scalar_one())

    async def backend_pid(self) -> int:
        """Ask which server process serves the connection in use.

        Returns:
            int: The PostgreSQL backend process id.
        """
        async with self.database.connection() as connection:
            answer = await connection.execute(sqlalchemy.text("SELECT pg_backend_pid()"))
            return int(answer.scalar_one())
