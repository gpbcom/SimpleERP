from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger
from pathlib import Path
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.entities.repositories.base import BaseRepository
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.request_budgets.exceptions.request_budget_exceptions import SEInvalidRequestBudgetException
from erp_devops.models.request_budgets.request_budget import RequestBudget
from erp_devops.storage.json_lines.json_lines import JsonLinesRepository
from erp_devops.storage.request_budget.exceptions import SERequestBudgetRecordUnreadableError


class RequestBudgetRepository(
    JsonLinesRepository[RequestBudget, int, RequestBudget, NoPayload, int],
    BaseRepository[RequestBudget, int, RequestBudget, NoPayload, int],
):
    """Keep every version of the budget of each request, append-only (D398, BR-F25-11, UC-F25-18).

    Attributes:
        path (Path): The append-only file holding one line per budget version.
        logger (Logger): Logger instance.

    Notes:
        - The key of a budget is its request number: ``read`` gives the last version saved and ``list`` every version.
        - A new version is appended and never overwrites an older one, so the budgets stay audited.
        - ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read with ``SERequestBudgetRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A line's content is never logged, only the request number and counts.**
    """

    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            path (Path): The append-only file the records are stored in.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(path, logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse(self, line: str) -> RequestBudget:
        """Read one stored line as a budget.

        Args:
            line (str): The stored line.

        Returns:
            RequestBudget: The budget.

        Raises:
            SERequestBudgetRecordUnreadableError: If the line is not a valid budget.
        """
        try:
            return RequestBudget.model_validate_json(line)
        except (ValidationError, SEInvalidRequestBudgetException) as error:
            self.logger.error("Cannot read a budget line: %s.", type(error).__name__)
            raise SERequestBudgetRecordUnreadableError("Cannot read a budget line.") from error

    async def _all(self) -> List[RequestBudget]:
        """Read every stored budget version, off the event loop.

        Returns:
            List[RequestBudget]: The versions, oldest first.

        Raises:
            SERequestBudgetRecordUnreadableError: If a line is not a valid budget.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored request budgets.")
        lines = await asyncio.to_thread(self._read_lines)
        return [self._parse(line) for line in lines]

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestBudget) -> RequestBudget:
        """Append one budget version.

        Args:
            payload (RequestBudget): The version to keep.

        Returns:
            RequestBudget: The version kept.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.debug("Appending a budget version for request %d.", payload.request)
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Appended a budget version for request %d.", payload.request)
        return payload

    async def read(self, key: int) -> Optional[RequestBudget]:
        """Find the latest budget of a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestBudget]: The last version saved, or ``None`` when there is none.

        Raises:
            SERequestBudgetRecordUnreadableError: If a stored line is not a valid budget.
        """
        versions = await self.list(key)
        if not versions:
            self.logger.debug("No budget for request %d.", key)
            return None
        return versions[-1]

    async def update(self, key: int, change: NoPayload) -> RequestBudget:
        """Refuse the change of a version: a new version is appended instead.

        Args:
            key (int): The request number.
            change (NoPayload): Nothing.

        Returns:
            RequestBudget: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse the deletion of a version: the versions stay for the audit.

        Args:
            key (int): The request number.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: int) -> List[RequestBudget]:
        """List the versions of the budget of one request, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestBudget]: The versions, empty when there are none.

        Raises:
            SERequestBudgetRecordUnreadableError: If a stored line is not a valid budget.
        """
        versions = [budget for budget in await self._all() if budget.request == query]
        self.logger.debug("Found %d budget versions for request %d.", len(versions), query)
        return versions
