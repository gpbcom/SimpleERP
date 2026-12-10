from __future__ import annotations

import logging
from datetime import UTC, datetime
from pathlib import Path

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.records.agent.devops_agent.right import DevOpsAgentRight
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.schema.requests.agent.devops_agent.enums import AgentPermission


class TestDevOpsAgentRepositoryRights:
    def a_right(
        self,
        permission: AgentPermission = AgentPermission.CONTENTS,
        granted: bool = True,
        repository: str = "acme/shop",
        minute: int = 0,
    ) -> DevOpsAgentRight:
        return DevOpsAgentRight(
            repository=repository,
            permission=permission,
            granted=granted,
            changed_by=ActorRole.MAINTAINER,
            changed_at=datetime(2026, 1, 1, 10, minute, tzinfo=UTC),
        )

    def a_repository(self, tmp_path: Path) -> DevOpsAgentRepository:
        return DevOpsAgentRepository(tmp_path / "runs.jsonl", tmp_path / "rights.jsonl")

    async def test_create_right_gives_back_the_right_saved(self, tmp_path: Path) -> None:
        right = self.a_right()

        assert await self.a_repository(tmp_path).create_right(right) == right

    async def test_create_right_appends_one_line_per_change_to_rights_path(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)

        await repository.create_right(self.a_right(granted=True, minute=0))
        await repository.create_right(self.a_right(granted=False, minute=1))

        assert len((tmp_path / "rights.jsonl").read_text(encoding="utf-8").splitlines()) == 2

    async def test_a_saved_right_is_read(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        right = self.a_right()
        await repository.create_right(right)

        assert await repository.read_right(("acme/shop", AgentPermission.CONTENTS)) == right

    async def test_a_right_never_saved_is_not_found(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).read_right(("acme/shop", AgentPermission.CONTENTS)) is None

    async def test_the_last_right_saved_wins_when_it_revokes(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_right(self.a_right(granted=True, minute=0))
        await repository.create_right(self.a_right(granted=False, minute=1))

        found = await repository.read_right(("acme/shop", AgentPermission.CONTENTS))

        assert found is not None
        assert found.granted is False

    async def test_the_last_right_saved_wins_when_it_grants(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_right(self.a_right(granted=False, minute=0))
        await repository.create_right(self.a_right(granted=True, minute=1))

        found = await repository.read_right(("acme/shop", AgentPermission.CONTENTS))

        assert found is not None
        assert found.granted is True

    async def test_read_right_judges_one_permission_and_one_repository_only(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_right(self.a_right(permission=AgentPermission.ISSUES))
        await repository.create_right(self.a_right(repository="acme/other"))

        assert await repository.read_right(("acme/shop", AgentPermission.CONTENTS)) is None

    async def test_the_rights_in_force_are_listed_one_per_permission(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_right(self.a_right(permission=AgentPermission.CONTENTS, granted=True, minute=0))
        await repository.create_right(self.a_right(permission=AgentPermission.CONTENTS, granted=False, minute=1))
        await repository.create_right(self.a_right(permission=AgentPermission.ISSUES, granted=True, minute=2))

        listed = await repository.list_rights("acme/shop")

        assert [(right.permission, right.granted) for right in listed] == [
            (AgentPermission.CONTENTS, False),
            (AgentPermission.ISSUES, True),
        ]

    async def test_the_rights_are_listed_sorted_by_permission_value(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        for permission in (AgentPermission.PULL_REQUESTS, AgentPermission.CONTENTS, AgentPermission.ISSUES):
            await repository.create_right(self.a_right(permission=permission))

        listed = await repository.list_rights("acme/shop")

        assert [right.permission.value for right in listed] == ["contents", "issues", "pull_requests"]

    async def test_only_the_rights_of_the_repository_asked_are_listed(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_right(self.a_right(repository="acme/shop"))
        await repository.create_right(self.a_right(repository="acme/other", permission=AgentPermission.ISSUES))

        listed = await repository.list_rights("acme/other")

        assert [right.permission for right in listed] == [AgentPermission.ISSUES]

    async def test_a_repository_without_rights_lists_none(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).list_rights("acme/shop") == []

    async def test_rights_survive_a_new_repository_on_the_same_files(self, tmp_path: Path) -> None:
        right = self.a_right()
        await self.a_repository(tmp_path).create_right(right)

        assert await self.a_repository(tmp_path).list_rights("acme/shop") == [right]

    async def test_rights_write_nothing_to_runs_path(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path).create_right(self.a_right())

        assert not (tmp_path / "runs.jsonl").exists()

    async def test_runs_on_runs_path_are_left_untouched_by_rights(self, tmp_path: Path) -> None:
        runs_path = tmp_path / "runs.jsonl"
        runs_path.write_text("", encoding="utf-8")
        repository = self.a_repository(tmp_path)

        await repository.create_right(self.a_right())

        assert runs_path.read_bytes() == b""
        assert await repository.list(None) == []

    @pytest.mark.parametrize("operation", ["create_right", "read_right", "list_rights"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        repository = self.a_repository(tmp_path)

        with caplog.at_level(logging.DEBUG):
            match operation:
                case "create_right":
                    await repository.create_right(self.a_right())
                case "read_right":
                    await repository.read_right(("acme/shop", AgentPermission.CONTENTS))
                case _:
                    await repository.list_rights("acme/shop")

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
