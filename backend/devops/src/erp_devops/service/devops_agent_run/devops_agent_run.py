from __future__ import annotations

# Standard library imports
from logging import Logger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_devops.entities.services.auditing import AuditingService
from erp_devops.models.audit.audit_entry import AuditEntry
from erp_devops.models.audit.enums import AuditDecision, AuditKind
from erp_devops.models.devops_agent_runs.devops_agent_run import DevopsAgentRun
from erp_devops.models.devops_agent_runs.enums import ReadTarget, WriteKind
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.reads.read import ReadRequest
from erp_devops.models.rights.enums import AgentPermission
from erp_devops.models.store.store_config import StoreConfig
from erp_devops.service.devops_agent_run.exceptions.devops_agent_run_errors import SEDevopsAgentRunDuplicateError
from erp_devops.storage.audit.audit import AuditRepository
from erp_devops.storage.devops_agent_right.devops_agent_right import DevopsAgentRightRepository
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository
from erp_devops.storage.devops_agent_run.exceptions.devops_agent_run_storage_errors import (
    SEDevopsAgentRunAlreadyStoredError,
)


class DevopsAgentRunService(AuditingService[DevopsAgentRun, str, DevopsAgentRun, NoPayload, int]):
    """Keep one record per agent run, decide what an agent may read and write, and audit it (BR-F25-11, BR-F25-04).

    Attributes:
        store (StoreConfig): Where the runs, the rights and the audit are stored.
        runs (DevopsAgentRunRepository): Where the runs are stored.
        rights (DevopsAgentRightRepository): Where the rights in force are read.
        audit (AuditRepository): Where the run, its reads and its writes are recorded.
        logger (Logger): Logger instance.

    Notes:
        - The commands are ``authorise``, ``decide_read`` and ``decide_write``.
        - The audit order is the run, then each read, then each write, in the order of the run.
        - **A missing or revoked right means REFUSED** (least rights, BR-F25-04, D435).
        - **A masked copy is read only for the customer the run serves, whatever the rights.**
        - **A refused read or write is audited, never dropped.**
        - **A duplicate run audits nothing.**
        - **No reference is ever logged**, only the run id and counts.
        - ``list`` answers the runs of one request, as a list: its signature overrides the base one with
          ``# type: ignore[override]``. ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, since a run
          is recorded once.
    """

    def __init__(
        self,
        store: StoreConfig,
        runs: Optional[DevopsAgentRunRepository] = None,
        rights: Optional[DevopsAgentRightRepository] = None,
        audit: Optional[AuditRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            store (StoreConfig): Where the runs, the rights and the audit are stored.
            runs (Optional[DevopsAgentRunRepository]): Where the runs are stored. By default, one on the runs file of
                the store.
            rights (Optional[DevopsAgentRightRepository]): Where the rights in force are read. By default, one on the
                rights file of the store.
            audit (Optional[AuditRepository]): Where the run, its reads and its writes are recorded. By default, one
                on the audit file of the store.
            logger (Optional[Logger]): Logger instance.
        """
        self.store = store
        self.runs = runs if runs else DevopsAgentRunRepository(Path(store.runs_path), logger)
        self.rights = rights if rights else DevopsAgentRightRepository(Path(store.rights_path), logger)
        audit = audit if audit else AuditRepository(Path(store.audit_path), logger)
        super().__init__(audit, logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _permission_for(self, kind: WriteKind) -> AgentPermission:
        """Give the permission a kind of write needs.

        Args:
            kind (WriteKind): What is written.

        Returns:
            AgentPermission: The permission.

        Notes:
            BRANCH needs CONTENTS, PULL_REQUEST needs PULL_REQUESTS, and ISSUE and COMMENT need ISSUES (D435).
        """
        match kind:
            case WriteKind.BRANCH:
                return AgentPermission.CONTENTS
            case WriteKind.PULL_REQUEST:
                return AgentPermission.PULL_REQUESTS
            case WriteKind.ISSUE | WriteKind.COMMENT:
                return AgentPermission.ISSUES

    async def _is_granted(self, repository: str, permission: AgentPermission) -> bool:
        """Tell whether a permission is granted on a repository.

        Args:
            repository (str): The repository, as ``owner/name``.
            permission (AgentPermission): The permission.

        Returns:
            bool: ``False`` when no right was saved or the last one is revoked.
        """
        right = await self.rights.read((repository, permission))
        granted = right is not None and right.granted
        self.logger.debug("Permission %s on a repository is granted: %s.", permission.value, granted)
        return granted

    async def _audit_run(self, run: DevopsAgentRun) -> int:
        """Audit a run, its reads and its writes, in that order.

        Args:
            run (DevopsAgentRun): The run stored.

        Returns:
            int: How many reads and writes were refused.
        """
        await self._record(
            AuditKind.RUN_RECORDED,
            AuditDecision.ALLOWED,
            run_id=run.run_id,
            request=run.request,
            repository=run.repository,
            subject=run.workflow,
        )
        refused = 0
        for read in run.reads:
            decision = await self.decide_read(run.repository, run.customer_ref, read.target, read.customer_ref)
            refused += decision is AuditDecision.REFUSED
            await self._record(
                AuditKind.READ,
                decision,
                run_id=run.run_id,
                request=run.request,
                repository=run.repository,
                subject=read.reference,
            )
        for write in run.writes:
            decision = await self.decide_write(run.repository, write.kind)
            refused += decision is AuditDecision.REFUSED
            await self._record(
                AuditKind.WRITE,
                decision,
                run_id=run.run_id,
                request=run.request,
                repository=run.repository,
                subject=write.reference,
            )
        self.logger.info("Audited run %s, %d refused.", run.run_id, refused)
        return refused

    ############################
    # Publicly Exposed Methods #
    ############################

    async def decide_read(
        self,
        repository: str,
        run_customer_ref: Optional[str],
        target: ReadTarget,
        target_customer_ref: Optional[str],
    ) -> AuditDecision:
        """Decide whether a read is allowed.

        Args:
            repository (str): The repository, as ``owner/name``.
            run_customer_ref (Optional[str]): The customer the run serves.
            target (ReadTarget): What is read.
            target_customer_ref (Optional[str]): The customer whose masked copy is read.

        Returns:
            AuditDecision: ALLOWED or REFUSED.
        """
        match target:
            case ReadTarget.REPOSITORY | ReadTarget.SPECS:
                self.logger.debug("Read of %s allowed.", target.value)
                return AuditDecision.ALLOWED
            case ReadTarget.MASKED_COPY:
                if run_customer_ref is None or run_customer_ref != target_customer_ref:
                    self.logger.debug("Masked copy read refused: not the customer of the run.")
                    return AuditDecision.REFUSED
                if not await self._is_granted(repository, AgentPermission.MASKED_COPY_READ):
                    self.logger.debug("Masked copy read refused: no right in force.")
                    return AuditDecision.REFUSED
                self.logger.debug("Masked copy read allowed.")
                return AuditDecision.ALLOWED

    async def decide_write(self, repository: str, kind: WriteKind) -> AuditDecision:
        """Decide whether a write is allowed.

        Args:
            repository (str): The repository, as ``owner/name``.
            kind (WriteKind): What is written.

        Returns:
            AuditDecision: ALLOWED or REFUSED.
        """
        permission = self._permission_for(kind)
        if await self._is_granted(repository, permission):
            self.logger.debug("Write of kind %s allowed.", kind.value)
            return AuditDecision.ALLOWED
        self.logger.debug("Write of kind %s refused: no right %s in force.", kind.value, permission.value)
        return AuditDecision.REFUSED

    async def authorise(self, request: ReadRequest) -> AuditEntry:
        """Decide a read an agent asks to make, and record it, whatever the decision.

        Args:
            request (ReadRequest): The read asked.

        Returns:
            AuditEntry: The READ entry recorded.
        """
        decision = await self.decide_read(
            request.repository, request.run_customer_ref, request.target, request.target_customer_ref
        )
        if decision is AuditDecision.REFUSED:
            self.logger.warning(
                "Read of target %s refused for run %s: not allowed by the rights or the customer.",
                request.target.value,
                request.run_id,
            )
        return await self._record(
            AuditKind.READ,
            decision,
            run_id=request.run_id,
            request=request.request,
            repository=request.repository,
            subject=request.reference,
        )

    async def get(self, key: str) -> Optional[DevopsAgentRun]:
        """Give one run.

        Args:
            key (str): The run identifier.

        Returns:
            Optional[DevopsAgentRun]: The run, or ``None`` when no run has this identifier.
        """
        run = await self.runs.read(key)
        self.logger.debug("Looked for agent run %s: %s.", key, "found" if run is not None else "not found")
        return run

    async def create(self, payload: DevopsAgentRun) -> DevopsAgentRun:
        """Store one run and audit it with each of its reads and writes.

        Args:
            payload (DevopsAgentRun): The run to record.

        Returns:
            DevopsAgentRun: The run stored.

        Raises:
            SEDevopsAgentRunDuplicateError: If a run of the same run id is already recorded.
        """
        try:
            await self.runs.create(payload)
        except SEDevopsAgentRunAlreadyStoredError as error:
            self.logger.error("Agent run %s is already recorded.", payload.run_id)
            raise SEDevopsAgentRunDuplicateError(f"Agent run {payload.run_id!r} is already recorded.") from error
        refused = await self._audit_run(payload)
        self.logger.info(
            "Recorded agent run %s: %d reads, %d writes, %d refused, %d turns, %d input tokens, %d output tokens, "
            "cost %s USD.",
            payload.run_id,
            len(payload.reads),
            len(payload.writes),
            refused,
            payload.turns,
            payload.input_tokens,
            payload.output_tokens,
            payload.cost_usd,
        )
        return payload

    async def update(self, key: str, change: NoPayload) -> DevopsAgentRun:
        """Refuse the change of a run: a run is recorded once.

        Args:
            key (str): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            DevopsAgentRun: Never returned, the operation always raises.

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

    async def list(self, query: int) -> List[DevopsAgentRun]:  # type: ignore[override]
        """List the runs of one request, in recorded order.

        Args:
            query (int): The request number.

        Returns:
            List[DevopsAgentRun]: The runs, empty when there are none.
        """
        runs = await self.runs.list(query)
        self.logger.debug("Listed %d agent runs for request %d.", len(runs), query)
        return runs
