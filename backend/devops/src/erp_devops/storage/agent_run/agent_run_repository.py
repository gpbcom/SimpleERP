from __future__ import annotations

# Standard library imports
import asyncio
from typing import List, Optional

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.runs.agent_run import AgentRun
from erp_devops.storage.agent_run.exceptions import SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError
from erp_devops.storage.json_lines.json_lines_repository import JsonLinesRepository


class AgentRunRepository(JsonLinesRepository[AgentRun, str, AgentRun, NoPayload, int]):
    """Keep one record per agent run, found by run id and by request number (E-F25-10, BR-F25-11).

    Attributes:
        path (Path): The append-only file holding one line per run.
        logger (Logger): Logger instance.

    Notes:
        - The key of a run is its run id, and a list is asked with a request number.
        - Each line is ``run.model_dump_json()`` and nothing more.
        - A run is never updated or deleted: both raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read with ``SEAgentRunRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A record's content is never logged, only the run id and counts.**
    """

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_all(self, lines: List[str]) -> List[AgentRun]:
        """Read every stored line as a run.

        Args:
            lines (List[str]): The stored lines.

        Returns:
            List[AgentRun]: The runs, in stored order.

        Raises:
            SEAgentRunRecordUnreadableError: If a line is not a valid run.
        """
        runs: List[AgentRun] = []
        for number, line in enumerate(lines, start=1):
            try:
                runs.append(AgentRun.model_validate_json(line))
            except ValidationError as error:
                self.logger.error("Stored line %d is not a valid agent run.", number)
                raise SEAgentRunRecordUnreadableError(f"Stored line {number} is not a valid agent run.") from error
        self.logger.debug("Read %d agent runs.", len(runs))
        return runs

    async def _all(self) -> List[AgentRun]:
        """Read every stored run, off the event loop.

        Returns:
            List[AgentRun]: The runs, in stored order.

        Raises:
            SEAgentRunRecordUnreadableError: If a line is not a valid run.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        lines = await asyncio.to_thread(self._read_lines)
        return self._parse_all(lines)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: AgentRun) -> AgentRun:
        """Store one run.

        Args:
            payload (AgentRun): The run to store.

        Returns:
            AgentRun: The run stored.

        Raises:
            SEAgentRunAlreadyStoredError: If a run of the same run id is already stored.
            SEAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        if await self.read(payload.run_id) is not None:
            self.logger.error("Agent run %s is already stored.", payload.run_id)
            raise SEAgentRunAlreadyStoredError(f"Agent run {payload.run_id!r} is already stored.")
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Stored agent run %s.", payload.run_id)
        return payload

    async def read(self, key: str) -> Optional[AgentRun]:
        """Find one run by its run id.

        Args:
            key (str): The run identifier.

        Returns:
            Optional[AgentRun]: The run, or ``None`` when there is none.

        Raises:
            SEAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        for run in await self._all():
            if run.run_id == key:
                return run
        self.logger.debug("No agent run %s.", key)
        return None

    async def update(self, key: str, change: NoPayload) -> AgentRun:
        """Refuse the change of a run: a run is recorded once.

        Args:
            key (str): The run identifier.
            change (NoPayload): Nothing.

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

    async def list_all(self) -> List[AgentRun]:
        """List every stored run, in stored order.

        Returns:
            List[AgentRun]: The runs, empty when there are none.

        Raises:
            SEAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        return await self._all()

    async def list(self, query: int) -> List[AgentRun]:
        """List the runs of one request, in stored order.

        Args:
            query (int): The request number.

        Returns:
            List[AgentRun]: The runs, empty when there are none.

        Raises:
            SEAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        runs = [run for run in await self.list_all() if run.request == query]
        self.logger.debug("Found %d agent runs for request %d.", len(runs), query)
        return runs
