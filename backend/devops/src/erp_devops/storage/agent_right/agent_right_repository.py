from __future__ import annotations

# Standard library imports
import asyncio
from typing import Dict, List, Optional, Tuple

# Third-party imports
from pydantic import ValidationError

# First-party imports
from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.rights.agent_right import AgentRight
from erp_devops.models.rights.enums import AgentPermission
from erp_devops.models.rights.exceptions import SEInvalidAgentRightException
from erp_devops.storage.agent_right.exceptions import SEAgentRightRecordUnreadableError
from erp_devops.storage.json_lines.json_lines_repository import JsonLinesRepository


class AgentRightRepository(JsonLinesRepository[AgentRight, Tuple[str, AgentPermission], AgentRight, NoPayload, str]):
    """Keep the history of the agents' rights, and answer with the last saved one (UC-F25-17).

    Attributes:
        path (Path): The append-only file holding one line per change.
        logger (Logger): Logger instance.

    Notes:
        - The key of a right is its repository, as ``owner/name``, and its permission.
        - Each change is appended, so the history stays for the audit.
        - The last line saved for a repository and a permission is the right in force.
        - A right is never updated or deleted, a change is a new line: both raise ``SEOperationNotSupportedError``.
        - A line that does not validate stops the read with ``SEAgentRightRecordUnreadableError``.
        - The blocking file work runs through ``asyncio.to_thread``.
    """

    ############################
    # Internal Helpers Methods #
    ############################

    def _parse_all(self, lines: List[str]) -> List[AgentRight]:
        """Read every stored line as a change of right.

        Args:
            lines (List[str]): The stored lines.

        Returns:
            List[AgentRight]: The changes, in stored order.

        Raises:
            SEAgentRightRecordUnreadableError: If a line is not a valid right.
        """
        rights: List[AgentRight] = []
        for number, line in enumerate(lines, start=1):
            try:
                rights.append(AgentRight.model_validate_json(line))
            except (ValidationError, SEInvalidAgentRightException) as error:
                self.logger.error("Stored line %d is not a valid agent right.", number)
                raise SEAgentRightRecordUnreadableError(f"Stored line {number} is not a valid agent right.") from error
        self.logger.debug("Read %d agent right changes.", len(rights))
        return rights

    def _last_per_permission(self, rights: List[AgentRight], repository: str) -> Dict[AgentPermission, AgentRight]:
        """Keep the last saved right of each permission of one repository.

        Args:
            rights (List[AgentRight]): Every stored change, in stored order.
            repository (str): The repository, as ``owner/name``.

        Returns:
            Dict[AgentPermission, AgentRight]: The last right per permission.
        """
        last: Dict[AgentPermission, AgentRight] = {}
        for right in rights:
            if right.repository == repository:
                last[right.permission] = right
        return last

    def _permission_value(self, right: AgentRight) -> str:
        """Give the sort key of a right.

        Args:
            right (AgentRight): The right.

        Returns:
            str: The value of its permission.
        """
        return right.permission.value

    async def _all(self) -> List[AgentRight]:
        """Read every stored change, off the event loop.

        Returns:
            List[AgentRight]: The changes, in stored order.

        Raises:
            SEAgentRightRecordUnreadableError: If a line is not a valid right.
            SEJsonLinesFileUnreadableError: If the file cannot be read.
        """
        lines = await asyncio.to_thread(self._read_lines)
        return self._parse_all(lines)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: AgentRight) -> AgentRight:
        """Append one change of right.

        Args:
            payload (AgentRight): The right to save.

        Returns:
            AgentRight: The right saved.

        Raises:
            SEJsonLinesFileUnwritableError: If the line cannot be written.
        """
        await asyncio.to_thread(self._append, payload.model_dump_json())
        self.logger.info("Saved the right %s of %s.", payload.permission.value, payload.repository)
        return payload

    async def read(self, key: Tuple[str, AgentPermission]) -> Optional[AgentRight]:
        """Find the last saved right of one permission of one repository.

        Args:
            key (Tuple[str, AgentPermission]): The repository, as ``owner/name``, and the permission.

        Returns:
            Optional[AgentRight]: The right, or ``None`` when none was saved.

        Raises:
            SEAgentRightRecordUnreadableError: If a line is not a valid right.
        """
        repository, permission = key
        found = self._last_per_permission(await self._all(), repository).get(permission)
        if found is None:
            self.logger.debug("No right %s saved for %s.", permission.value, repository)
        return found

    async def update(self, key: Tuple[str, AgentPermission], change: NoPayload) -> AgentRight:
        """Refuse the change of a right: a change is a new line.

        Args:
            key (Tuple[str, AgentPermission]): The repository and the permission.
            change (NoPayload): Nothing.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: Tuple[str, AgentPermission]) -> None:
        """Refuse the deletion of a right: the history stays for the audit.

        Args:
            key (Tuple[str, AgentPermission]): The repository and the permission.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: str) -> List[AgentRight]:
        """List the last saved right of each permission of one repository.

        Args:
            query (str): The repository, as ``owner/name``.

        Returns:
            List[AgentRight]: The rights, sorted by permission value, empty when there are none.

        Raises:
            SEAgentRightRecordUnreadableError: If a line is not a valid right.
        """
        last = self._last_per_permission(await self._all(), query)
        rights = sorted(last.values(), key=self._permission_value)
        self.logger.debug("Found %d rights for %s.", len(rights), query)
        return rights
