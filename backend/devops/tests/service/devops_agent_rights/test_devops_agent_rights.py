from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest

from erp_devops.models.audit.audit_query import AuditQuery
from erp_devops.models.audit.enums import ActorRole, AuditDecision, AuditKind
from erp_devops.models.devops_agent_rights.devops_agent_right import DevopsAgentRight
from erp_devops.models.rights.enums import AgentPermission, RightAction
from erp_devops.models.rights.right_change import RightChange
from erp_devops.service.audit.audit import AuditService
from erp_devops.service.devops_agent_rights.devops_agent_rights import DevopsAgentRightsService
from erp_devops.service.devops_agent_rights.exceptions.devops_agent_rights_errors import (
    SEDevopsAgentRightForbiddenError,
    SEDevopsAgentRightsError,
)
from erp_devops.storage.devops_agent_right.devops_agent_right import DevopsAgentRightRepository

REPO = "acme/erp"


def change(permission: AgentPermission, action: RightAction, actor: ActorRole = ActorRole.MAINTAINER) -> RightChange:
    return RightChange(repository=REPO, permission=permission, action=action, actor=actor)


class TestDevopsAgentRightsService:
    @pytest.mark.parametrize("actor", [ActorRole.MAINTAINER, ActorRole.HOSTING_ENGINEER])
    async def test_a_right_is_granted_by_either_role(
        self, service: DevopsAgentRightsService, rights: DevopsAgentRightRepository, actor: ActorRole
    ) -> None:
        before = datetime.now(UTC)

        right = await service.create(change(AgentPermission.ISSUES, RightAction.GRANT, actor))

        assert isinstance(right, DevopsAgentRight)
        assert right.granted is True
        assert right.changed_by is actor
        assert right.changed_at.tzinfo is not None
        assert before - timedelta(seconds=1) <= right.changed_at <= datetime.now(UTC) + timedelta(seconds=1)
        assert await rights.read((REPO, AgentPermission.ISSUES)) == right

    async def test_a_revoke_is_saved_as_a_right_not_granted(self, service: DevopsAgentRightsService) -> None:
        await service.create(change(AgentPermission.CONTENTS, RightAction.GRANT))

        right = await service.create(change(AgentPermission.CONTENTS, RightAction.REVOKE, ActorRole.HOSTING_ENGINEER))

        assert right.granted is False
        assert right.changed_by is ActorRole.HOSTING_ENGINEER

    async def test_a_revoke_of_a_right_never_granted_is_saved_too(self, service: DevopsAgentRightsService) -> None:
        right = await service.create(change(AgentPermission.ISSUES, RightAction.REVOKE))

        assert right.granted is False
        assert await service.list(REPO) == [right]

    async def test_the_rights_of_a_repository_are_listed_with_the_last_change_of_each(
        self, service: DevopsAgentRightsService
    ) -> None:
        await service.create(change(AgentPermission.ISSUES, RightAction.GRANT))
        await service.create(change(AgentPermission.CONTENTS, RightAction.GRANT))
        await service.create(change(AgentPermission.ISSUES, RightAction.REVOKE))
        await service.create(
            RightChange(
                repository="acme/other",
                permission=AgentPermission.PULL_REQUESTS,
                action=RightAction.GRANT,
                actor=ActorRole.MAINTAINER,
            )
        )

        listed = await service.list(REPO)

        assert [(r.permission, r.granted) for r in listed] == [
            (AgentPermission.CONTENTS, True),
            (AgentPermission.ISSUES, False),
        ]

    async def test_a_repository_without_rights_lists_none(self, service: DevopsAgentRightsService) -> None:
        assert await service.list(REPO) == []

    async def test_a_change_is_recorded_in_the_audit(
        self, service: DevopsAgentRightsService, audit: AuditService
    ) -> None:
        await service.create(change(AgentPermission.ISSUES, RightAction.GRANT, ActorRole.HOSTING_ENGINEER))

        entries = (await audit.list(AuditQuery(kind=AuditKind.RIGHT_CHANGED))).entries

        assert len(entries) == 1
        assert entries[0].decision is AuditDecision.ALLOWED
        assert entries[0].actor is ActorRole.HOSTING_ENGINEER
        assert entries[0].repository == REPO
        assert entries[0].subject == "issues"

    async def test_a_right_removed_by_the_hosting_engineer_is_applied_once_saved(
        self, service: DevopsAgentRightsService, rights: DevopsAgentRightRepository
    ) -> None:
        await service.create(change(AgentPermission.ISSUES, RightAction.GRANT, ActorRole.MAINTAINER))
        granted = await rights.read((REPO, AgentPermission.ISSUES))
        assert granted is not None
        assert granted.granted is True

        await service.create(change(AgentPermission.ISSUES, RightAction.REVOKE, ActorRole.HOSTING_ENGINEER))

        assert [r.granted for r in await service.list(REPO)] == [False]
        revoked = await rights.read((REPO, AgentPermission.ISSUES))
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
        self, service: DevopsAgentRightsService, audit: AuditService, permission: AgentPermission
    ) -> None:
        with pytest.raises(SEDevopsAgentRightForbiddenError):
            await service.create(change(permission, RightAction.GRANT, ActorRole.HOSTING_ENGINEER))

        assert await service.list(REPO) == []
        entries = (await audit.list(AuditQuery(kind=AuditKind.RIGHT_REFUSED))).entries
        assert len(entries) == 1
        assert entries[0].decision is AuditDecision.REFUSED
        assert entries[0].actor is ActorRole.HOSTING_ENGINEER
        assert entries[0].repository == REPO
        assert entries[0].subject == permission.value
        assert (await audit.list(AuditQuery(kind=AuditKind.RIGHT_CHANGED))).total == 0

    async def test_a_revoke_of_a_forbidden_right_is_saved(self, service: DevopsAgentRightsService) -> None:
        right = await service.create(change(AgentPermission.MERGE, RightAction.REVOKE))

        assert right.granted is False

    async def test_the_forbidden_error_belongs_to_the_rights_errors(self) -> None:
        assert issubclass(SEDevopsAgentRightForbiddenError, SEDevopsAgentRightsError)
