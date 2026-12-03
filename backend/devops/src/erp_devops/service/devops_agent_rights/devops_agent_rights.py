from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger
from pathlib import Path
from typing import List, Optional, Tuple

# First-party imports
from erp_devops.entities.services.auditing import AuditingService
from erp_devops.models.audit.enums import AuditDecision, AuditKind
from erp_devops.models.devops_agent_rights.devops_agent_right import DevopsAgentRight
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.rights.enums import AgentPermission, RightAction
from erp_devops.models.rights.right_change import RightChange
from erp_devops.models.store.store_config import StoreConfig
from erp_devops.service.devops_agent_rights.exceptions.devops_agent_rights_errors import (
    SEDevopsAgentRightForbiddenError,
)
from erp_devops.storage.audit.audit import AuditRepository
from erp_devops.storage.devops_agent_right.devops_agent_right import DevopsAgentRightRepository


class DevopsAgentRightsService(
    AuditingService[DevopsAgentRight, Tuple[str, AgentPermission], RightChange, NoPayload, str]
):
    """Change the rights of the agents on a repository, and audit each change (UC-F25-17, BR-F25-05, D435).

    Attributes:
        store (StoreConfig): Where the rights and the audit are stored.
        rights (DevopsAgentRightRepository): Where the rights are saved.
        audit (AuditRepository): Where each change or refusal is recorded.
        logger (Logger): Logger instance.

    Notes:
        - **Granting MERGE, DEPLOY, SET_READY or REMOVE_APPROVAL_LABEL is always refused**, audited as
          ``RIGHT_REFUSED``, and nothing is saved (BR-F25-05, D435).
        - The rule stays in code, not in a catalogue: BR-F25-05 says 'Configurable: No', so no setting may loosen it.
        - A revoke is always saved, whatever the permission.
        - ``create`` grants or revokes, and ``list`` answers the rights in force on a repository, as a list: its
          signature overrides the base one with ``# type: ignore[override]``. ``update`` and ``delete`` raise
          ``SEOperationNotSupportedError``, since a change is a new right.
    """

    def __init__(
        self,
        store: StoreConfig,
        rights: Optional[DevopsAgentRightRepository] = None,
        audit: Optional[AuditRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            store (StoreConfig): Where the rights and the audit are stored.
            rights (Optional[DevopsAgentRightRepository]): Where the rights are saved. By default, one on the rights
                file of the store.
            audit (Optional[AuditRepository]): Where each change or refusal is recorded. By default, one on the audit
                file of the store.
            logger (Optional[Logger]): Logger instance.
        """
        self.store = store
        self.rights = rights if rights else DevopsAgentRightRepository(Path(store.rights_path), logger)
        audit = audit if audit else AuditRepository(Path(store.audit_path), logger)
        super().__init__(audit, logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _is_forbidden(self, permission: AgentPermission) -> bool:
        """Tell whether a permission may never be granted to the agents.

        Args:
            permission (AgentPermission): The permission asked.

        Returns:
            bool: ``True`` for MERGE, DEPLOY, SET_READY and REMOVE_APPROVAL_LABEL.
        """
        match permission:
            case (
                AgentPermission.MERGE
                | AgentPermission.DEPLOY
                | AgentPermission.SET_READY
                | AgentPermission.REMOVE_APPROVAL_LABEL
            ):
                return True
            case _:
                return False

    ############################
    # Publicly Exposed Methods #
    ############################

    async def get(self, key: Tuple[str, AgentPermission]) -> Optional[DevopsAgentRight]:
        """Give the right in force for one permission of one repository.

        Args:
            key (Tuple[str, AgentPermission]): The repository, as ``owner/name``, and the permission.

        Returns:
            Optional[DevopsAgentRight]: The last right saved, or ``None`` when none was.
        """
        return await self.rights.read(key)

    async def create(self, payload: RightChange) -> DevopsAgentRight:
        """Grant or revoke one permission, save it and audit it.

        Args:
            payload (RightChange): The change asked.

        Returns:
            DevopsAgentRight: The right saved.

        Raises:
            SEDevopsAgentRightForbiddenError: When a forbidden permission is granted.
        """
        if payload.action is RightAction.GRANT and self._is_forbidden(payload.permission):
            await self._record(
                AuditKind.RIGHT_REFUSED,
                AuditDecision.REFUSED,
                repository=payload.repository,
                subject=payload.permission.value,
                actor=payload.actor,
            )
            self.logger.error("Refused to grant %s on %s to the agents.", payload.permission.value, payload.repository)
            raise SEDevopsAgentRightForbiddenError(
                f"Invalid permission: {payload.permission.value!r}. "  # noqa: E501
                "Must stay with the maintainers."
            )
        right = DevopsAgentRight(
            repository=payload.repository,
            permission=payload.permission,
            granted=payload.action is RightAction.GRANT,
            changed_by=payload.actor,
            changed_at=datetime.now(UTC),
        )
        await self.rights.create(right)
        await self._record(
            AuditKind.RIGHT_CHANGED,
            AuditDecision.ALLOWED,
            repository=payload.repository,
            subject=payload.permission.value,
            actor=payload.actor,
        )
        self.logger.info("Saved %s of %s on %s.", payload.action.value, payload.permission.value, payload.repository)
        return right

    async def update(self, key: Tuple[str, AgentPermission], change: NoPayload) -> DevopsAgentRight:
        """Refuse the change of a right: a change is a new right, made with ``create``.

        Args:
            key (Tuple[str, AgentPermission]): The repository and the permission.
            change (NoPayload): Nothing.

        Returns:
            DevopsAgentRight: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("update")

    async def delete(self, key: Tuple[str, AgentPermission]) -> None:
        """Refuse the deletion of a right: a right is revoked, never deleted.

        Args:
            key (Tuple[str, AgentPermission]): The repository and the permission.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        raise self._unsupported("delete")

    async def list(self, query: str) -> List[DevopsAgentRight]:  # type: ignore[override]
        """List the rights in force on one repository.

        Args:
            query (str): The repository, as ``owner/name``.

        Returns:
            List[DevopsAgentRight]: The last saved right of each permission.
        """
        found = await self.rights.list(query)
        self.logger.debug("Listed %d rights for %s.", len(found), query)
        return found
