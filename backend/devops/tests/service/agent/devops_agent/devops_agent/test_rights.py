from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_devops.service.agent.exceptions import SEDevOpsAgentRightForbiddenError
from erp_devops.service.platform.audit import AuditService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.platform.audit import AuditRepository
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.records.agent.devops_agent_right.devops_agent_right import DevOpsAgentRight
from erp_models.records.platform.audit_entry.enums import ActorRole, AuditDecision, AuditKind
from erp_models.schema.requests.agent.right_change.enums import AgentPermission, RightAction
from erp_models.schema.requests.agent.right_change.right_change import RightChange
from erp_models.schema.requests.platform.audit_query.audit_query import AuditQuery

REPO = "acme/erp"


def change(permission: AgentPermission, action: RightAction, actor: ActorRole = ActorRole.MAINTAINER) -> RightChange:
    return RightChange(repository=REPO, permission=permission, action=action, actor=actor)


class TestDevOpsAgentRights:
    @pytest.fixture
    def store(self, tmp_path: Path) -> StoreConfig:
        return StoreConfig(
            runs_path=str(tmp_path / "runs.jsonl"),
            rights_path=str(tmp_path / "rights.jsonl"),
            audit_path=str(tmp_path / "audit.jsonl"),
        )

    @pytest.fixture
    def service(self, store: StoreConfig) -> DevOpsAgentService:
        return DevOpsAgentService(store)

    @pytest.fixture
    def audit(self, store: StoreConfig) -> AuditService:
        return AuditService(store, AuditRepository(Path(store.audit_path)))

    async def test_the_repositories_are_built_on_the_files_of_the_store(
        self, service: DevOpsAgentService, store: StoreConfig
    ) -> None:
        await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT))

        repository = DevOpsAgentRepository(Path(store.runs_path), Path(store.rights_path))
        saved = await repository.read_right((REPO, AgentPermission.ISSUES))

        assert saved is not None
        assert saved.granted is True

    @pytest.mark.parametrize("actor", [ActorRole.MAINTAINER, ActorRole.HOSTING_ENGINEER])
    async def test_a_right_is_granted_then_listed_and_read(self, service: DevOpsAgentService, actor: ActorRole) -> None:
        right = await service.change_right(change(AgentPermission.ISSUES, RightAction.GRANT, actor))

        assert isinstance(right, DevOpsAgentRight)
        assert right.granted is True
        assert right.changed_by is actor
        assert await service.rights(REPO) == [right]
        assert await service.right((REPO, AgentPermission.ISSUES)) == right

    async def test_a_right_never_granted_reads_as_none(self, service: DevOpsAgentService) -> None:
        assert await service.right((REPO, AgentPermission.CONTENTS)) is None
        assert await service.rights(REPO) == []

    async def test_a_revoke_is_saved(self, service: DevOpsAgentService) -> None:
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
        with pytest.raises(SEDevOpsAgentRightForbiddenError):
            await service.change_right(change(permission, RightAction.GRANT, ActorRole.HOSTING_ENGINEER))

        assert await service.rights(REPO) == []
        entries = (await audit.list(AuditQuery(kind=AuditKind.RIGHT_REFUSED))).entries
        assert len(entries) == 1
        assert entries[0].decision is AuditDecision.REFUSED
        assert entries[0].repository == REPO
        assert entries[0].subject == permission.value
