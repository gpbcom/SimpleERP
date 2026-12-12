from __future__ import annotations

import sqlalchemy

from erp_devops.storage.bases.database import Database


class TicketRows:
    """A test helper that writes and reads ``devops.user_ticket`` through the connection of the service user.

    Attributes:
        database (Database): The open database that holds the table.
    """

    def __init__(self, database: Database) -> None:
        """Keep the database.

        Args:
            database (Database): The open database that holds the table.
        """
        self.database = database

    async def add(self, number: int) -> None:
        """Insert a ticket whose GitHub id equals its number.

        Args:
            number (int): The number of the ticket.
        """
        insert = sqlalchemy.text("INSERT INTO devops.user_ticket (number, github_id) VALUES (:n, :n)")
        async with self.database.connection() as connection:
            await connection.execute(insert, {"n": number})

    async def count(self) -> int:
        """Count the rows of the table.

        Returns:
            int: The number of tickets stored.
        """
        query = sqlalchemy.text("SELECT count(*) FROM devops.user_ticket")
        async with self.database.connection() as connection:
            return int((await connection.execute(query)).scalar_one())

    async def backend_pid(self) -> int:
        """Ask PostgreSQL for the process id of the backend serving this connection.

        Returns:
            int: The process id.
        """
        query = sqlalchemy.text("SELECT pg_backend_pid()")
        async with self.database.connection() as connection:
            return int((await connection.execute(query)).scalar_one())
