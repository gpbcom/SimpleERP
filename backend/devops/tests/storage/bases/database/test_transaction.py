from __future__ import annotations

import asyncio
from pathlib import Path
from typing import List

import pytest

from erp_devops.storage.bases.database import Database
from erp_models.configuration.platform.database import DatabaseConfig
from tests.storage.bases.database.ticket_rows import TicketRows


class TestDatabaseTransaction:
    """The tests of the transactions a ``Database`` runs."""

    async def hold_a_connection(self, database: Database, barrier: asyncio.Barrier, pids: List[int]) -> None:
        """Take the connection of a transaction, note its server process, and wait for the other task.

        Args:
            database (Database): The open database of the test.
            barrier (asyncio.Barrier): The barrier both tasks wait at.
            pids (List[int]): The list the server process id is appended to.
        """
        async with database.transaction():
            pids.append(await TicketRows(database).backend_pid())
            await barrier.wait()

    async def add_then_fail(self, database: Database, number: int) -> None:
        """Add one ticket in a transaction, then fail before the transaction ends.

        Args:
            database (Database): The open database of the test.
            number (int): The number of the ticket.

        Raises:
            RuntimeError: Always, once the work is done.
        """
        async with database.transaction():
            await TicketRows(database).add(number)
            raise RuntimeError("stop")

    async def add_nested_then_fail_outside(self, database: Database) -> None:
        """Add a ticket in a nested transaction, then fail in the outer one.

        Args:
            database (Database): The open database of the test.

        Raises:
            RuntimeError: Always, once the work is done.
        """
        async with database.transaction():
            async with database.transaction():
                await TicketRows(database).add(1)
            raise RuntimeError("stop")

    async def add_then_fail_nested(self, database: Database) -> None:
        """Add a ticket in a transaction, then add another in a nested one that fails.

        Args:
            database (Database): The open database of the test.

        Raises:
            RuntimeError: Always, once the work is done.
        """
        async with database.transaction():
            await TicketRows(database).add(1)
            async with database.transaction():
                await TicketRows(database).add(2)
                raise RuntimeError("stop")

    async def test_a_transaction_commits_when_it_ends_well(self, database: Database) -> None:
        """Check that the two tickets added in a transaction that ends well are both committed.

        Args:
            database (Database): The open database of the test.
        """
        async with database.transaction():
            await TicketRows(database).add(1)
            await TicketRows(database).add(2)
        assert await TicketRows(database).count() == 2

    async def test_a_transaction_rolls_back_every_write_when_it_fails(self, database: Database) -> None:
        """Check that a transaction that fails leaves no ticket.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(RuntimeError):
            await self.add_then_fail(database, 1)
        assert await TicketRows(database).count() == 0

    async def test_the_connections_of_one_transaction_are_the_same_one(self, database: Database) -> None:
        """Check that two calls in one transaction run on the same server process.

        Args:
            database (Database): The open database of the test.
        """
        async with database.transaction():
            first = await TicketRows(database).backend_pid()
            second = await TicketRows(database).backend_pid()
        assert first == second

    async def test_a_nested_transaction_joins_the_open_one(self, database: Database) -> None:
        """Check that a nested transaction runs on the server process of the outer one.

        Args:
            database (Database): The open database of the test.
        """
        async with database.transaction():
            outer = await TicketRows(database).backend_pid()
            async with database.transaction():
                inner = await TicketRows(database).backend_pid()
        assert outer == inner

    async def test_a_nested_transaction_that_ends_well_does_not_commit_before_the_outer_one(
        self, database: Database
    ) -> None:
        """Check that the work of a nested transaction is rolled back when the outer one fails.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(RuntimeError):
            await self.add_nested_then_fail_outside(database)
        assert await TicketRows(database).count() == 0

    async def test_a_failure_in_a_nested_transaction_rolls_back_the_whole_one(self, database: Database) -> None:
        """Check that a failure in a nested transaction rolls back the work of the outer one too.

        Args:
            database (Database): The open database of the test.
        """
        with pytest.raises(RuntimeError):
            await self.add_then_fail_nested(database)
        assert await TicketRows(database).count() == 0

    async def test_the_work_of_an_open_transaction_is_invisible_to_another_pool_until_it_commits(
        self, database: Database, database_config: DatabaseConfig, secrets_dir: Path
    ) -> None:
        """Check that another database on the same server sees no row until the transaction commits, and one row after.

        Args:
            database (Database): The open database of the test.
            database_config (DatabaseConfig): The configuration of the test database.
            secrets_dir (Path): The folder of the secrets.
        """
        other = Database(database_config, secrets_dir)
        await other.open()
        try:
            async with database.transaction():
                await TicketRows(database).add(1)
                seen_before = await TicketRows(other).count()
            seen_after = await TicketRows(other).count()
        finally:
            await other.close()
        assert [seen_before, seen_after] == [0, 1]

    async def test_two_tasks_do_not_share_a_connection(self, database: Database) -> None:
        """Check that two tasks that hold a transaction at once run on two different server processes.

        Args:
            database (Database): The open database of the test.
        """
        barrier = asyncio.Barrier(2)
        pids: List[int] = []

        await asyncio.gather(
            self.hold_a_connection(database, barrier, pids), self.hold_a_connection(database, barrier, pids)
        )
        assert len(set(pids)) == 2

    async def test_the_call_after_a_finished_transaction_runs_on_its_own_connection(self, database: Database) -> None:
        """Check that a row added after a transaction ended is committed with the one added inside it.

        Args:
            database (Database): The open database of the test.
        """
        async with database.transaction():
            await TicketRows(database).add(1)
        await TicketRows(database).add(2)
        assert await TicketRows(database).count() == 2
