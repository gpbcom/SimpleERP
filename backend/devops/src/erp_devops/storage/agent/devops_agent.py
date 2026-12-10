from __future__ import annotations

# Standard library imports
import asyncio
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.storage.agent.exceptions import (
    SEDevOpsAgentRightRecordUnreadableError,
    SEDevOpsAgentRunAlreadyStoredError,
    SEDevOpsAgentRunRecordUnreadableError,
)
from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.json_lines import JsonLinesRepository
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.exceptions import SEInvalidDevOpsAgentRightException
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission


class DevOpsAgentRepository(
    JsonLinesRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, Optional[int]],
    BaseRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, Optional[int]],
):
    """Keep one record per agent run, and the history of the rights of the agents (E-F25-10, BR-F25-11, UC-F25-17).

    Attributes:
        path (Path): The append-only file holding one line per run, ``runs_path``.
        rights_path (Path): The append-only file holding one line per change of right.
        logger (Logger): Logger instance.

    Notes:
        - The entity is the agent run: its key is its run id, and a list is asked with a request number, or with
          ``None`` for every run.
        - Each run line is ``run.model_dump_json()`` and nothing more.
        - **Unsupported:** ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, a run is recorded once
          and the records stay for the audit.
        - A line that does not validate stops the read with ``SEDevOpsAgentRunRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
        - **A record's content is never logged, only the run id and counts.**
        - The rights are the other records of the agent: ``create_right`` appends a change, and the last line saved
          for a repository and a permission is the right in force.
        - ``read_right`` gives the right in force of one permission of one repository, and ``list_rights`` gives
          the right in force of each permission of one repository, sorted by permission value.
        - A right line that does not validate stops the read with ``SEDevOpsAgentRightRecordUnreadableError``.
        - **A change of right is a new line:** the history stays for the audit.
    """

    def __init__(self, runs_path: Path, rights_path: Path, logger: Optional[Logger] = None) -> None:
        """Initialise the repository.

        Args:
            runs_path (Path): The append-only file the runs are stored in.
            rights_path (Path): The append-only file the changes of right are stored in.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(runs_path, logger)
        self.logger = logger if logger else getLogger(__name__)
        self.rights_path = rights_path

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_runs(self, lines: List[str]) -> List[DevOpsAgentRun]:
        """Read every stored line as a run.

        Args:
            lines (List[str]): The stored lines.

        Returns:
            List[DevOpsAgentRun]: The runs, in stored order.

        Raises:
            SEDevOpsAgentRunRecordUnreadableError: If a line is not a valid run.
        """
        runs: List[DevOpsAgentRun] = []
        for number, line in enumerate(lines, start=1):
            try:
                runs.append(DevOpsAgentRun.model_validate_json(line))
            except ValidationError as error:
                self.logger.error("Stored line %d is not a valid agent run.", number)
                raise SEDevOpsAgentRunRecordUnreadableError(
                    f"Stored line {number} is not a valid agent run."
                ) from error
        self.logger.debug("Read %d agent runs.", len(runs))
        return runs

    def _parse_rights(self, lines: List[str]) -> List[DevOpsAgentRight]:
        """Read every stored line as a change of right.

        Args:
            lines (List[str]): The stored lines.

        Returns:
            List[DevOpsAgentRight]: The changes, in stored order.

        Raises:
            SEDevOpsAgentRightRecordUnreadableError: If a line is not a valid right.
        """
        rights: List[DevOpsAgentRight] = []
        for number, line in enumerate(lines, start=1):
            try:
                rights.append(DevOpsAgentRight.model_validate_json(line))
            except (ValidationError, SEInvalidDevOpsAgentRightException) as error:
                self.logger.error("Stored line %d is not a valid agent right.", number)
                raise SEDevOpsAgentRightRecordUnreadableError(
                    f"Stored line {number} is not a valid agent right."
                ) from error
        self.logger.debug("Read %d agent right changes.", len(rights))
        return rights

    def _last_per_permission(
        self, rights: List[DevOpsAgentRight], repository: str
    ) -> Dict[AgentPermission, DevOpsAgentRight]:
        """Keep the last saved right of each permission of one repository.

        Args:
            rights (List[DevOpsAgentRight]): Every stored change, in stored order.
            repository (str): The repository, as ``owner/name``.

        Returns:
            Dict[AgentPermission, DevOpsAgentRight]: The last right per permission.
        """
        self.logger.debug("Keeping the last right of each permission of %s.", repository)
        last: Dict[AgentPermission, DevOpsAgentRight] = {}
        for right in rights:
            if right.repository == repository:
                last[right.permission] = right
        return last

    def _permission_value(self, right: DevOpsAgentRight) -> str:
        """Give the sort key of a right.

        Args:
            right (DevOpsAgentRight): The right.

        Returns:
            str: The value of its permission.
        """
        return right.permission.value

    async def _all_runs(self) -> List[DevOpsAgentRun]:
        """Read every stored run, off the event loop.

        Returns:
            List[DevOpsAgentRun]: The runs, in stored order.

        Raises:
            SEDevOpsAgentRunRecordUnreadableError: If a line is not a valid run.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored agent runs.")
        lines = await asyncio.to_thread(self._read_lines)
        return self._parse_runs(lines)

    async def _all_rights(self) -> List[DevOpsAgentRight]:
        """Read every stored change of right, off the event loop.

        Returns:
            List[DevOpsAgentRight]: The changes, in stored order.

        Raises:
            SEDevOpsAgentRightRecordUnreadableError: If a line is not a valid right.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        self.logger.debug("Reading every stored agent right changes.")
        lines = await asyncio.to_thread(self._read_lines, self.rights_path)
        return self._parse_rights(lines)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: DevOpsAgentRun) -> DevOpsAgentRun:
        """Store one run.

        Args:
            payload (DevOpsAgentRun): The run to store.

        Returns:
            DevOpsAgentRun: The run stored.

        Raises:
            SEDevOpsAgentRunAlreadyStoredError: If a run of the same run id is already stored.
            SEDevOpsAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        self.logger.info("Start storing the agent run %s.", payload.run_id)
        if await self.read(payload.run_id) is not None:
            self.logger.error("Agent run %s is already stored.", payload.run_id)
            raise SEDevOpsAgentRunAlreadyStoredError(f"Agent run {payload.run_id.value!r} is already stored.")
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Stored agent run %s.", payload.run_id)
        return payload

    async def read(self, key: RecordId) -> Optional[DevOpsAgentRun]:
        """Find one run by its run id.

        Args:
            key (RecordId): The run identifier.

        Returns:
            Optional[DevOpsAgentRun]: The run, or ``None`` when there is none.

        Raises:
            SEDevOpsAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        self.logger.info("Start reading the agent run %s.", key)
        for run in await self._all_runs():
            if run.run_id == key:
                return run
        self.logger.debug("No agent run %s.", key)
        return None

    async def update(self, key: RecordId, change: NoPayload) -> DevOpsAgentRun:
        """Refuse the change of a run: a run is recorded once.

        Args:
            key (RecordId): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            DevOpsAgentRun: Never returned, the call always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the update of the agent run %s.", key)
        raise self._unsupported("update")

    async def delete(self, key: RecordId) -> None:
        """Refuse the deletion of a run: the records stay for the audit.

        Args:
            key (RecordId): The run identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start refusing the deletion of the agent run %s.", key)
        raise self._unsupported("delete")

    async def list(self, query: Optional[int]) -> List[DevOpsAgentRun]:
        """List the runs of one request, or every run, in stored order.

        Args:
            query (Optional[int]): The request number, or ``None`` for every stored run.

        Returns:
            List[DevOpsAgentRun]: The runs, empty when there are none.

        Raises:
            SEDevOpsAgentRunRecordUnreadableError: If a stored line is not a valid run.
        """
        self.logger.info("Start listing the agent runs of the request %s.", query)
        every = await self._all_runs()
        if query is None:
            self.logger.debug("Found %d agent runs.", len(every))
            return every
        runs = [run for run in every if run.request == query]
        self.logger.debug("Found %d agent runs for request %d.", len(runs), query)
        return runs

    async def create_right(self, right: DevOpsAgentRight) -> DevOpsAgentRight:
        """Append one change of right.

        Args:
            right (DevOpsAgentRight): The right to save.

        Returns:
            DevOpsAgentRight: The right saved.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        self.logger.info("Start saving the right %s of %s.", right.permission.value, right.repository)
        await asyncio.to_thread(self._append, right.model_dump_json(), self.rights_path)
        self.logger.info("Saved the right %s of %s.", right.permission.value, right.repository)
        return right

    async def read_right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]:
        """Find the last saved right of one permission of one repository.

        Args:
            key (Tuple[str, AgentPermission]): The repository, as ``owner/name``, and the permission.

        Returns:
            Optional[DevOpsAgentRight]: The right, or ``None`` when none was saved.

        Raises:
            SEDevOpsAgentRightRecordUnreadableError: If a line is not a valid right.
        """
        self.logger.info("Start reading the right of a permission of a repository.")
        repository, permission = key
        found = self._last_per_permission(await self._all_rights(), repository).get(permission)
        if found is None:
            self.logger.debug("No right %s saved for %s.", permission.value, repository)
        return found

    async def list_rights(self, repository: str) -> List[DevOpsAgentRight]:
        """List the last saved right of each permission of one repository.

        Args:
            repository (str): The repository, as ``owner/name``.

        Returns:
            List[DevOpsAgentRight]: The rights, sorted by permission value, empty when there are none.

        Raises:
            SEDevOpsAgentRightRecordUnreadableError: If a line is not a valid right.
        """
        self.logger.info("Start listing the rights of %s.", repository)
        last = self._last_per_permission(await self._all_rights(), repository)
        rights = sorted(last.values(), key=self._permission_value)
        self.logger.debug("Found %d rights for %s.", len(rights), repository)
        return rights
