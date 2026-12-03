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
from erp_devops.models.devops_agent_runs.devops_agent_run import DevopsAgentRun
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.storage.devops_agent_run.exceptions.devops_agent_run_storage_errors import (
    SEDevopsAgentRunAlreadyStoredError,
    SEDevopsAgentRunRecordUnreadableError,
)
from erp_devops.storage.json_lines.json_lines import JsonLinesRepository


class DevopsAgentRunRepository(
    JsonLinesRepository[DevopsAgentRun, str, DevopsAgentRun, NoPayload, Optional[int]],
    BaseRepository[DevopsAgentRun, str, DevopsAgentRun, NoPayload, Optional[int]],
):
    """Keep one record per agent run, found by run id and by request number (E-F25-10, BR-F25-11).

    Attributes:
        path (Path): The append-only file holding one line per run.
        logger (Logger): Logger instance.

    Notes:
        - The key of a run is its run id, and a list is asked with a request number, or with ``None`` for every run.
        - Each line is ``run.model_dump_json()`` and nothing more.
        - A run is never changed or removed: ``update`` and ``delete`` raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read with ``SEDevopsAgentRunRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A record's content is never logged, only the run id and counts.**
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

    def _parse_all(self, lines: List[str]) -> List[DevopsAgentRun]:
        """Read every stored line as a run.

        Args:
            lines (List[str]): The stored lines.

        Returns:
            List[DevopsAgentRun]: The runs, in stored order.

        Raises:
            SEDevopsAgentRunRecordUnreadableError: If a line is not a valid run.
        """
        runs: List[DevopsAgentRun] = []
        for number, line in enumerate(lines, start=1):
            try:
                runs.append(DevopsAgentRun.model_validate_json(line))
            except ValidationError as error:
                self.logger.error("Stored line %d is not a valid agent run.", number)
                raise SEDevopsAgentRunRecordUnreadableError(
                    f"Stored line {number} is not a valid agent run."
                ) from error
        self.logger.debug("Read %d agent runs.", len(runs))
        return runs

    async def _all(self) -> List[DevopsAgentRun]:
        """Read every stored run, off the event loop.

        Returns:
            List[DevopsAgentRun]: The runs, in stored order.

        Raises:
            SEDevopsAgentRunRecordUnreadableError: If a line is not a valid run.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored agent runs.")
        lines = await asyncio.to_thread(self._read_lines)
        return self._parse_all(lines)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: DevopsAgentRun) -> DevopsAgentRun:
        """Store one run.

        Args:
            payload (DevopsAgentRun): The run to store.

        Returns:
            DevopsAgentRun: The run stored.

        Raises:
            SEDevopsAgentRunAlreadyStoredError: If a run of the same run id is already stored.
            SEDevopsAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        if await self.read(payload.run_id) is not None:
            self.logger.error("Agent run %s is already stored.", payload.run_id)
            raise SEDevopsAgentRunAlreadyStoredError(f"Agent run {payload.run_id!r} is already stored.")
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Stored agent run %s.", payload.run_id)
        return payload

    async def read(self, key: str) -> Optional[DevopsAgentRun]:
        """Find one run by its run id.

        Args:
            key (str): The run identifier.

        Returns:
            Optional[DevopsAgentRun]: The run, or ``None`` when there is none.

        Raises:
            SEDevopsAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        for run in await self._all():
            if run.run_id == key:
                return run
        self.logger.debug("No agent run %s.", key)
        return None

    async def update(self, key: str, change: NoPayload) -> DevopsAgentRun:
        """Refuse the change of a run: a run is recorded once.

        Args:
            key (str): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            DevopsAgentRun: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: str) -> None:
        """Refuse the deletion of a run: the records stay for the audit.

        Args:
            key (str): The run identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: Optional[int]) -> List[DevopsAgentRun]:
        """List the runs of one request, or every run, in stored order.

        Args:
            query (Optional[int]): The request number, or ``None`` for every stored run.

        Returns:
            List[DevopsAgentRun]: The runs, empty when there are none.

        Raises:
            SEDevopsAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        every = await self._all()
        if query is None:
            self.logger.debug("Found %d agent runs.", len(every))
            return every
        runs = [run for run in every if run.request == query]
        self.logger.debug("Found %d agent runs for request %d.", len(runs), query)
        return runs
