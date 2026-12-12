from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import (
    SEDevOpsAgentRightForbiddenError,
    SEDevOpsAgentRightsError,
)
from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.platform.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission, RightAction
from erp_models.schema.requests.agent.devops_agent.right_change import RightChange
from erp_models.schema.requests.platform.audit.query import AuditQuery

REPO = "acme/erp"


def change(permission: AgentPermission, action: RightAction, actor: ActorRole = ActorRole.MAINTAINER) -> RightChange:
    return RightChange(repository=REPO, permission=permission, action=action, actor=actor)


class TestDevOpsAgentRightsChanges:
    @pytest.mark.parametrize("actor", [ActorRole.MAINTAINER, ActorRole.HOSTING_ENGINEER])
    async def test_a_right_is_granted_by_either_role(
        self, service: DevOpsAgentService, rights: DevOpsAgentRepository, actor: ActorRole
    ) -> None:
        before = datetime.now(UTC)

        right = await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT, actor))

        assert isinstance(right, DevOpsAgentRight)
        assert right.granted is True
        assert right.changed_by is actor
        assert right.changed_at.tzinfo is not None
        assert before - timedelta(seconds=1) <= right.changed_at <= datetime.now(UTC) + timedelta(seconds=1)
        assert await rights.read(record=AgentRecord.RIGHT, repository=REPO, permission=AgentPermission.ISSUES) == right

    async def test_a_revoke_is_saved_as_a_right_not_granted(self, service: DevOpsAgentService) -> None:
        await service.change_right(change(AgentPermission.CONTENTS, RightAction.GRANT))

        right = await service.change_right(
            change(AgentPermission.CONTENTS, RightAction.REVOKE, ActorRole.HOSTING_ENGINEER)
        )

        assert right.granted is False
        assert right.changed_by is ActorRole.HOSTING_ENGINEER

    async def test_a_revoke_of_a_right_never_granted_is_saved_too(self, service: DevOpsAgentService) -> None:
        right = await service.change_right(change(AgentPermission.ISSUES, RightAction.REVOKE))

        assert right.granted is False
        assert await service.rights(REPO) == [right]

    async def test_the_rights_of_a_repository_are_listed_with_the_last_change_of_each(
        self, service: DevOpsAgentService
    ) -> None:
        await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT))
        await service.change_right(change(AgentPermission.CONTENTS, RightAction.GRANT))
        await service.change_right(change(AgentPermission.ISSUES, RightAction.REVOKE))
        await service.change_right(
            RightChange(
                repository="acme/other",
                permission=AgentPermission.PULL_REQUESTS,
                action=RightAction.GRANT,
                actor=ActorRole.MAINTAINER,
            )
        )

        listed = await service.rights(REPO)

        assert [(r.permission, r.granted) for r in listed] == [
            (AgentPermission.CONTENTS, True),
            (AgentPermission.ISSUES, False),
        ]

    async def test_a_repository_without_rights_lists_none(self, service: DevOpsAgentService) -> None:
        assert await service.rights(REPO) == []

    async def test_a_change_is_recorded_in_the_audit(self, service: DevOpsAgentService, audit: AuditService) -> None:
        await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT, ActorRole.HOSTING_ENGINEER))

        entries = (await audit.list(AuditQuery(kind=AuditKind.RIGHT_CHANGED))).entries

        assert len(entries) == 1
        assert entries[0].decision is AuditDecision.ALLOWED
        assert entries[0].actor is ActorRole.HOSTING_ENGINEER
        assert entries[0].repository == REPO
        assert entries[0].subject == "issues"

    async def test_a_right_removed_by_the_hosting_engineer_is_applied_once_saved(
        self, service: DevOpsAgentService, rights: DevOpsAgentRepository
    ) -> None:
        await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT, ActorRole.MAINTAINER))
        granted = await rights.read(record=AgentRecord.RIGHT, repository=REPO, permission=AgentPermission.ISSUES)
        assert granted is not None
        assert granted.granted is True

        await service.change_right(change(AgentPermission.ISSUES, RightAction.REVOKE, ActorRole.HOSTING_ENGINEER))

        assert [r.granted for r in await service.rights(REPO)] == [False]
        revoked = await rights.read(record=AgentRecord.RIGHT, repository=REPO, permission=AgentPermission.ISSUES)
        assert revoked is not None
        assert revoked.granted is False

    @pytest.mark.parametrize(
        "permission",
        [
            AgentPermission.MERGE,
            AgentPermission.DEPLOY,
            AgentPermission.SET_READY,
            AgentPermission.REMOVE_APPROVAL_LABEL,
        ],
    )
    async def test_a_forbidden_right_is_refused_recorded_and_never_saved(
        self, service: DevOpsAgentService, audit: AuditService, permission: AgentPermission
    ) -> None:
        with pytest.raises(SEDevOpsAgentRightForbiddenError):
            await service.change_right(change(permission, RightAction.GRANT, ActorRole.HOSTING_ENGINEER))

        assert await service.rights(REPO) == []
        entries = (await audit.list(AuditQuery(kind=AuditKind.RIGHT_REFUSED))).entries
        assert len(entries) == 1
        assert entries[0].decision is AuditDecision.REFUSED
        assert entries[0].actor is ActorRole.HOSTING_ENGINEER
        assert entries[0].repository == REPO
        assert entries[0].subject == permission.value
        assert (await audit.list(AuditQuery(kind=AuditKind.RIGHT_CHANGED))).total == 0

    async def test_a_revoke_of_a_forbidden_right_is_saved(self, service: DevOpsAgentService) -> None:
        right = await service.change_right(change(AgentPermission.MERGE, RightAction.REVOKE))

        assert right.granted is False

    async def test_the_forbidden_error_belongs_to_the_rights_errors(self) -> None:
        assert issubclass(SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError)
