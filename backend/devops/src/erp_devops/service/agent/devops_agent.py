from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from logging import Logger, getLogger
from typing import List, Optional, Set, Tuple

# First-party imports
from erp_devops.service.agent.exceptions import SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRunDuplicateError
from erp_devops.service.bases.auditing import AuditingService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.exceptions import (
    SEDevOpsAgentRunAlreadyStoredError,
)
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.agent.devops_agent.run.enums import ReadTarget, WriteKind
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.platform.audit.entry import AuditEntry
from erp_models.records.platform.audit.enums import AuditDecision, AuditKind
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission, RightAction
from erp_models.schema.requests.agent.devops_agent.right_change import RightChange
from erp_models.schema.requests.github.read.read import ReadRequest


class DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]):
    """Keep one record per agent run, decide what an agent may read and write, change its rights, and audit it.

    Attributes:
        database (Database): The open database the runs, the rights and the audit are stored in.
        devops_agent_repository (DevOpsAgentRepository): Where the runs and the rights are stored.
        audit (AuditRepository): Where the run, its reads, its writes and the changes of rights are recorded.
        logger (Logger): Logger instance.

    Notes:
        - It covers BR-F25-11, BR-F25-04, UC-F25-17, BR-F25-05 and D435.
        - The commands are ``authorise``, ``decide_read`` and ``decide_write``, and the rights: ``right`` gives the
          one in force for a permission, ``rights`` lists those of a repository and ``change_right`` grants or
          revokes one.
        - **Granting MERGE, DEPLOY, SET_READY or REMOVE_APPROVAL_LABEL is always refused**, audited as
          ``RIGHT_REFUSED``, and nothing is saved (BR-F25-05, D435).
        - The rule stays in code, not in a catalogue: BR-F25-05 says 'Configurable: No', so no setting may loosen it.
        - A revoke is always saved, whatever the permission.
        - The audit order is the run, then each read, then each write, in the order of the run.
        - **A missing or revoked right means REFUSED** (least rights, BR-F25-04, D435).
        - **A masked copy is read only for the customer the run serves, whatever the rights.**
        - **A refused read or write is audited, never dropped.**
        - **A duplicate run audits nothing.**
        - A run is stored in one transaction: the run, one read of the rights of its repository, and one insert of
          every entry. A change of right and its entry are one transaction too.
        - **A refused grant stays audited**: its entry is stored, then the error is raised.
        - **No reference is ever logged**, only the run id and counts.
        - ``list`` answers the runs of one request, as a list: its signature overrides the base one with
          ``# type: ignore[override]``. ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, since a run
          is recorded once.
    """

    def __init__(
        self,
        database: Database,
        devops_agent_repository: Optional[DevOpsAgentRepository] = None,
        audit_repository: Optional[AuditRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            database (Database): The open database the runs, the rights and the audit are stored in.
            devops_agent_repository (Optional[DevOpsAgentRepository]): Where the runs and the rights are stored.
                By default, one on the database.
            audit_repository (Optional[AuditRepository]): Where the run, its reads, its writes and the changes of
                rights are recorded. By default, one on the database.
            logger (Optional[Logger]): Logger instance.
        """
        self.database = database
        self.devops_agent_repository = (
            devops_agent_repository if devops_agent_repository else DevOpsAgentRepository(database)
        )
        audit_repository = audit_repository if audit_repository else AuditRepository(database)
        super().__init__(audit_repository, logger)
        self.logger = logger if logger else getLogger(__name__)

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
                self.logger.info("A branch write needs the permission contents.")
                return AgentPermission.CONTENTS
            case WriteKind.PULL_REQUEST:
                self.logger.info("A pull request write needs the permission pull requests.")
                return AgentPermission.PULL_REQUESTS
            case WriteKind.ISSUE | WriteKind.COMMENT:
                self.logger.info("An issue or comment write needs the permission issues.")
                return AgentPermission.ISSUES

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
                self.logger.info("The permission %s is forbidden to the agents.", permission.value)
                return True
            case _:
                self.logger.info("The permission %s may be granted to the agents.", permission.value)
                return False

    def _read_decision(
        self,
        run_customer_ref: Optional[RecordId],
        target: ReadTarget,
        target_customer_ref: Optional[RecordId],
        granted: Set[AgentPermission],
    ) -> AuditDecision:
        """Decide a read from the permissions in force.

        Args:
            run_customer_ref (Optional[RecordId]): The customer the run serves.
            target (ReadTarget): What is read.
            target_customer_ref (Optional[RecordId]): The customer whose masked copy is read.
            granted (Set[AgentPermission]): The permissions in force on the repository.

        Returns:
            AuditDecision: ALLOWED or REFUSED.
        """
        match target:
            case ReadTarget.REPOSITORY | ReadTarget.SPECS:
                self.logger.info("The read of the repository or the specs is allowed.")
                return AuditDecision.ALLOWED
            case ReadTarget.MASKED_COPY:
                self.logger.info("The read of a masked copy is checked against the customer and the rights.")
                if run_customer_ref is None or run_customer_ref != target_customer_ref:
                    self.logger.debug("Masked copy read refused: not the customer of the run.")
                    return AuditDecision.REFUSED
                if AgentPermission.MASKED_COPY_READ not in granted:
                    self.logger.debug("Masked copy read refused: no right in force.")
                    return AuditDecision.REFUSED
                self.logger.debug("Masked copy read allowed.")
                return AuditDecision.ALLOWED

    def _write_decision(self, kind: WriteKind, granted: Set[AgentPermission]) -> AuditDecision:
        """Decide a write from the permissions in force.

        Args:
            kind (WriteKind): What is written.
            granted (Set[AgentPermission]): The permissions in force on the repository.

        Returns:
            AuditDecision: ALLOWED or REFUSED.
        """
        permission = self._permission_for(kind)
        if permission in granted:
            self.logger.debug("Write of kind %s allowed.", kind.value)
            return AuditDecision.ALLOWED
        self.logger.debug("Write of kind %s refused: no right %s in force.", kind.value, permission.value)
        return AuditDecision.REFUSED

    async def _granted(self, repository: str) -> Set[AgentPermission]:
        """Read the permissions in force on a repository, with one read.

        Args:
            repository (str): The repository, as ``owner/name``.

        Returns:
            Set[AgentPermission]: The permissions whose last right is granted.
        """
        rights = await self.devops_agent_repository.list(record=AgentRecord.RIGHT, repository=repository)
        granted = {right.permission for right in rights if right.granted}
        self.logger.debug("%d permissions are in force on a repository.", len(granted))
        return granted

    async def _audit_run(self, run: DevOpsAgentRun) -> int:
        """Audit a run, its reads and its writes, in that order, with one read of the rights and one insert.

        Args:
            run (DevOpsAgentRun): The run stored.

        Returns:
            int: How many reads and writes were refused.
        """
        granted = await self._granted(run.repository)
        entries = [
            self._entry(
                AuditKind.RUN_RECORDED,
                AuditDecision.ALLOWED,
                run_id=run.run_id,
                request=run.request,
                repository=run.repository,
                subject=run.workflow,
            )
        ]
        refused = 0
        for read in run.reads:
            decision = self._read_decision(run.customer_ref, read.target, read.customer_ref, granted)
            refused += decision is AuditDecision.REFUSED
            entries.append(
                self._entry(
                    AuditKind.READ,
                    decision,
                    run_id=run.run_id,
                    request=run.request,
                    repository=run.repository,
                    subject=read.reference,
                )
            )
        for write in run.writes:
            decision = self._write_decision(write.kind, granted)
            refused += decision is AuditDecision.REFUSED
            entries.append(
                self._entry(
                    AuditKind.WRITE,
                    decision,
                    run_id=run.run_id,
                    request=run.request,
                    repository=run.repository,
                    subject=write.reference,
                )
            )
        await self.audit.create(entries)
        self.logger.info("Audited run %s, %d refused.", run.run_id, refused)
        return refused

    ############################
    # Publicly Exposed Methods #
    ############################

    async def decide_read(
        self,
        repository: str,
        run_customer_ref: Optional[RecordId],
        target: ReadTarget,
        target_customer_ref: Optional[RecordId],
    ) -> AuditDecision:
        """Decide whether a read is allowed.

        Args:
            repository (str): The repository, as ``owner/name``.
            run_customer_ref (Optional[RecordId]): The customer the run serves.
            target (ReadTarget): What is read.
            target_customer_ref (Optional[RecordId]): The customer whose masked copy is read.

        Returns:
            AuditDecision: ALLOWED or REFUSED.
        """
        self.logger.info("Start deciding a read of the target %s on %s.", target.value, repository)
        granted: Set[AgentPermission] = set()
        if (
            target is ReadTarget.MASKED_COPY
            and run_customer_ref is not None
            and run_customer_ref == target_customer_ref
        ):
            granted = await self._granted(repository)
        return self._read_decision(run_customer_ref, target, target_customer_ref, granted)

    async def decide_write(self, repository: str, kind: WriteKind) -> AuditDecision:
        """Decide whether a write is allowed.

        Args:
            repository (str): The repository, as ``owner/name``.
            kind (WriteKind): What is written.

        Returns:
            AuditDecision: ALLOWED or REFUSED.
        """
        self.logger.info("Start deciding a write of the kind %s on %s.", kind.value, repository)
        return self._write_decision(kind, await self._granted(repository))

    async def authorise(self, request: ReadRequest) -> AuditEntry:
        """Decide a read an agent asks to make, and record it, whatever the decision.

        Args:
            request (ReadRequest): The read asked.

        Returns:
            AuditEntry: The READ entry recorded.
        """
        self.logger.info(
            "Start authorising a read of the target %s for the run %s.", request.target.value, request.run_id
        )
        async with self.database.transaction():
            decision = await self.decide_read(
                request.repository, request.run_customer_ref, request.target, request.target_customer_ref
            )
            entry = await self._record(
                AuditKind.READ,
                decision,
                run_id=request.run_id,
                request=request.request,
                repository=request.repository,
                subject=request.reference,
            )
        if decision is AuditDecision.REFUSED:
            self.logger.warning(
                "Read of target %s refused for run %s: not allowed by the rights or the customer.",
                request.target.value,
                request.run_id,
            )
        return entry

    async def get(self, key: RecordId) -> Optional[DevOpsAgentRun]:
        """Give one run.

        Args:
            key (RecordId): The run identifier.

        Returns:
            Optional[DevOpsAgentRun]: The run, or ``None`` when no run has this identifier.
        """
        self.logger.info("Start reading the agent run %s.", key)
        run = await self.devops_agent_repository.read(key)
        self.logger.debug("Looked for agent run %s: %s.", key, "found" if run is not None else "not found")
        return run

    async def create(self, payload: DevOpsAgentRun) -> DevOpsAgentRun:
        """Store one run and audit it with each of its reads and writes.

        Args:
            payload (DevOpsAgentRun): The run to record.

        Returns:
            DevOpsAgentRun: The run stored.

        Raises:
            SEDevOpsAgentRunDuplicateError: If a run of the same run id is already recorded.
        """
        self.logger.info("Start recording the agent run %s.", payload.run_id)
        try:
            async with self.database.transaction():
                await self.devops_agent_repository.create(payload)
                refused = await self._audit_run(payload)
        except SEDevOpsAgentRunAlreadyStoredError as error:
            self.logger.error("Agent run %s is already recorded.", payload.run_id)
            raise SEDevOpsAgentRunDuplicateError(f"Agent run {payload.run_id.value!r} is already recorded.") from error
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

    async def update(self, key: RecordId, change: NoPayload) -> DevOpsAgentRun:
        """Refuse the change of a run: a run is recorded once.

        Args:
            key (RecordId): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            DevOpsAgentRun: Never returned, the operation always raises.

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

    async def list(self, query: int) -> List[DevOpsAgentRun]:  # type: ignore[override]
        """List the runs of one request, in recorded order.

        Args:
            query (int): The request number.

        Returns:
            List[DevOpsAgentRun]: The runs, empty when there are none.
        """
        self.logger.info("Start listing the agent runs of the request %d.", query)
        runs = await self.devops_agent_repository.list(query)
        self.logger.debug("Listed %d agent runs for request %d.", len(runs), query)
        return runs

    async def rights(self, repository: str) -> List[DevOpsAgentRight]:
        """List the rights in force on one repository.

        Args:
            repository (str): The repository, as ``owner/name``.

        Returns:
            List[DevOpsAgentRight]: The last saved right of each permission.
        """
        self.logger.info("Start listing the rights of %s.", repository)
        found = await self.devops_agent_repository.list(record=AgentRecord.RIGHT, repository=repository)
        self.logger.debug("Listed %d rights for %s.", len(found), repository)
        return found

    async def right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]:
        """Give the right in force for one permission of one repository.

        Args:
            key (Tuple[str, AgentPermission]): The repository, as ``owner/name``, and the permission.

        Returns:
            Optional[DevOpsAgentRight]: The last right saved, or ``None`` when none was.
        """
        self.logger.info("Start reading the right of a permission of %s.", key[0])
        return await self.devops_agent_repository.read(record=AgentRecord.RIGHT, repository=key[0], permission=key[1])

    async def change_right(self, change: RightChange) -> DevOpsAgentRight:
        """Grant or revoke one permission, save it and audit it.

        Args:
            change (RightChange): The change asked.

        Returns:
            DevOpsAgentRight: The right saved.

        Raises:
            SEDevOpsAgentRightForbiddenError: When a forbidden permission is granted.
        """
        self.logger.info("Start changing the right %s of %s.", change.permission.value, change.repository)
        if change.action is RightAction.GRANT and self._is_forbidden(change.permission):
            async with self.database.transaction():
                await self._record(
                    AuditKind.RIGHT_REFUSED,
                    AuditDecision.REFUSED,
                    repository=change.repository,
                    subject=change.permission.value,
                    actor=change.actor,
                )
            self.logger.error("Refused to grant %s on %s to the agents.", change.permission.value, change.repository)
            raise SEDevOpsAgentRightForbiddenError(
                f"Invalid permission: {change.permission.value!r}. "  # noqa: E501
                "Must stay with the maintainers."
            )
        right = DevOpsAgentRight(
            repository=change.repository,
            permission=change.permission,
            granted=change.action is RightAction.GRANT,
            changed_by=change.actor,
            changed_at=datetime.now(UTC),
        )
        async with self.database.transaction():
            await self.devops_agent_repository.create(right)
            await self._record(
                AuditKind.RIGHT_CHANGED,
                AuditDecision.ALLOWED,
                repository=change.repository,
                subject=change.permission.value,
                actor=change.actor,
            )
        self.logger.info("Saved %s of %s on %s.", change.action.value, change.permission.value, change.repository)
        return right
