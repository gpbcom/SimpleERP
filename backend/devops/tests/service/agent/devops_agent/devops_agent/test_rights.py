from __future__ import annotations

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import SEDevOpsAgentRightForbiddenError
from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission, RightAction
from erp_models.schema.requests.agent.devops_agent.right_change import RightChange
from erp_models.schema.requests.platform.audit.query import AuditQuery

REPO = "acme/erp"


def change(permission: AgentPermission, action: RightAction, actor: ActorRole = ActorRole.MAINTAINER) -> RightChange:
    """Build the change of one right of the repository ``acme/erp``.

    Args:
        permission (AgentPermission): The permission to change.
        action (RightAction): Whether to grant or revoke it.
        actor (ActorRole): The role that makes the change.

    Returns:
        The change request.
    """
    return RightChange(repository=REPO, permission=permission, action=action, actor=actor)


class TestDevOpsAgentRights:
    """The tests of how the agent service grants, revokes, reads and audits the rights of a repository."""

    @pytest.fixture
    def service(self, database: Database) -> DevOpsAgentService:
        """Build the agent service with the repositories it makes itself from the database.

        Args:
            database (Database): The open database of the test.

        Returns:
            The service.
        """
        return DevOpsAgentService(database)

    @pytest.fixture
    def audit(self, database: Database) -> AuditService:
        """Build the audit service with the repository it makes itself from the database.

        Args:
            database (Database): The open database of the test.

        Returns:
            The service.
        """
        return AuditService(database)

    async def test_the_repositories_are_built_on_the_database(
        self, service: DevOpsAgentService, database: Database
    ) -> None:
        """Check that a right granted through the service is saved in the database it was built on.

        Args:
            service (DevOpsAgentService): The service under test.
            database (Database): The open database of the test.
        """
        await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT))

        saved = await DevOpsAgentRepository(database).read(
            record=AgentRecord.RIGHT, repository=REPO, permission=AgentPermission.ISSUES
        )

        assert saved is not None
        assert saved.granted is True

    @pytest.mark.parametrize("actor", [ActorRole.MAINTAINER, ActorRole.HOSTING_ENGINEER])
    async def test_a_right_is_granted_then_listed_and_read(self, service: DevOpsAgentService, actor: ActorRole) -> None:
        """Check that a granted right is returned with the actor who changed it, and is then listed and read back.

        Args:
            service (DevOpsAgentService): The service under test.
            actor (ActorRole): The role that grants the right.
        """
        right = await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT, actor))

        assert isinstance(right, DevOpsAgentRight)
        assert right.granted is True
        assert right.changed_by is actor
        assert await service.rights(REPO) == [right]
        assert await service.right((REPO, AgentPermission.ISSUES)) == right

    async def test_a_right_never_granted_reads_as_none(self, service: DevOpsAgentService) -> None:
        """Check that a right never granted reads as ``None`` and that the list of rights is empty.

        Args:
            service (DevOpsAgentService): The service under test.
        """
        assert await service.right((REPO, AgentPermission.CONTENTS)) is None
        assert await service.rights(REPO) == []

    async def test_a_revoke_is_saved(self, service: DevOpsAgentService) -> None:
        """Check that revoking a granted right saves it as not granted.

        Args:
            service (DevOpsAgentService): The service under test.
        """
        await service.change_right(change(AgentPermission.CONTENTS, RightAction.GRANT))

        right = await service.change_right(
            change(AgentPermission.CONTENTS, RightAction.REVOKE, ActorRole.HOSTING_ENGINEER)
        )

        assert right.granted is False
        assert await service.right((REPO, AgentPermission.CONTENTS)) == right
        assert [r.granted for r in await service.rights(REPO)] == [False]

    @pytest.mark.parametrize(
        "permission",
        [
            AgentPermission.MERGE,
            AgentPermission.DEPLOY,
            AgentPermission.SET_READY,
            AgentPermission.REMOVE_APPROVAL_LABEL,
        ],
    )
    async def test_a_forbidden_grant_is_refused_audited_and_never_saved(
        self, service: DevOpsAgentService, audit: AuditService, permission: AgentPermission
    ) -> None:
        """Check that granting a forbidden permission raises, saves nothing and leaves one refused audit entry for it.

        Args:
            service (DevOpsAgentService): The service under test.
            audit (AuditService): The audit service of the test.
            permission (AgentPermission): The forbidden permission.
        """
        with pytest.raises(SEDevOpsAgentRightForbiddenError):
            await service.change_right(change(permission, RightAction.GRANT, ActorRole.HOSTING_ENGINEER))

        assert await service.rights(REPO) == []
        entries = (await audit.list(AuditQuery(kind=AuditKind.RIGHT_REFUSED))).entries
        assert len(entries) == 1
        assert entries[0].decision is AuditDecision.REFUSED
        assert entries[0].repository == REPO
        assert entries[0].subject == permission.value

    async def test_a_right_changed_and_its_audit_are_stored_together(
        self, service: DevOpsAgentService, audit: AuditService
    ) -> None:
        """Check that granting a right stores the right and one ``right-changed`` audit entry.

        Args:
            service (DevOpsAgentService): The service under test.
            audit (AuditService): The audit service of the test.
        """
        await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT))

        assert len((await audit.list(AuditQuery(kind=AuditKind.RIGHT_CHANGED))).entries) == 1
        assert [r.permission for r in await service.rights(REPO)] == [AgentPermission.ISSUES]
