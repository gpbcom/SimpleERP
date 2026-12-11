from __future__ import annotations

from typing import List, Optional

import sqlalchemy
from sqlalchemy import RowMapping

from erp_devops.storage.bases.sql import SqlRepository
from erp_models.base.no_payload import NoPayload


class SampleSqlRepository(SqlRepository[str, str, str, NoPayload, str]):
    """A concrete repository for the tests: its three helpers are public, and every operation is unsupported."""

    async def all_rows(self, statement: sqlalchemy.Executable) -> List[RowMapping]:
        """Run a statement and read every row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            The rows of the result.
        """
        return await self._all(statement)

    async def one_row(self, statement: sqlalchemy.Executable) -> Optional[RowMapping]:
        """Run a statement and read its first row.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            The row, or ``None`` when there is none.
        """
        return await self._one(statement)

    async def run_statement(self, statement: sqlalchemy.Executable) -> int:
        """Run a statement that writes.

        Args:
            statement (sqlalchemy.Executable): The statement to run.

        Returns:
            The number of rows the statement changed.
        """
        return await self._run(statement)

    async def create(self, payload: str) -> str:
        """Refuse to create a record.

        Args:
            payload (str): The record to create.

        Returns:
            Nothing, because it always raises.

        Raises:
            SEOperationNotSupportedError: Always, because ``create`` is not offered by this repository.
        """
        raise self._unsupported("create")

    async def read(self, key: str) -> Optional[str]:
        """Refuse to read a record.

        Args:
            key (str): The key of the record.

        Returns:
            Nothing, because it always raises.

        Raises:
            SEOperationNotSupportedError: Always, because ``read`` is not offered by this repository.
        """
        raise self._unsupported("read")

    async def update(self, key: str, change: NoPayload) -> str:
        """Refuse to update a record.

        Args:
            key (str): The key of the record.
            change (NoPayload): The change to apply.

        Returns:
            Nothing, because it always raises.

        Raises:
            SEOperationNotSupportedError: Always, because ``update`` is not offered by this repository.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse to delete a record.

        Args:
            key (str): The key of the record.

        Raises:
            SEOperationNotSupportedError: Always, because ``delete`` is not offered by this repository.
        """
        raise self._unsupported("delete")

    async def list(self, query: str) -> List[str]:
        """Refuse to list records.

        Args:
            query (str): The query of the list.

        Returns:
            Nothing, because it always raises.

        Raises:
            SEOperationNotSupportedError: Always, because ``list`` is not offered by this repository.
        """
        raise self._unsupported("list")
