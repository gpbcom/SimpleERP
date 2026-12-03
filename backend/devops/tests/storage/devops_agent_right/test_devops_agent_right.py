from __future__ import annotations

import asyncio
from datetime import UTC, datetime
from pathlib import Path

import pytest

from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.devops_agent_rights.devops_agent_right import DevopsAgentRight
from erp_devops.models.rights.enums import AgentPermission
from erp_devops.storage.devops_agent_right.devops_agent_right import DevopsAgentRightRepository
from erp_devops.storage.devops_agent_right.exceptions.devops_agent_right_storage_errors import (
    SEDevopsAgentRightRecordUnreadableError,
    SEDevopsAgentRightStorageError,
)
from erp_devops.storage.json_lines.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)


def a_right(
    permission: AgentPermission = AgentPermission.CONTENTS,
    granted: bool = True,
    repository: str = "acme/shop",
    minute: int = 0,
) -> DevopsAgentRight:
    return DevopsAgentRight(
        repository=repository,
        permission=permission,
        granted=granted,
        changed_by=ActorRole.MAINTAINER,
        changed_at=datetime(2026, 1, 1, 10, minute, tzinfo=UTC),
    )


def a_repository(tmp_path: Path) -> DevopsAgentRightRepository:
    return DevopsAgentRightRepository(tmp_path / "rights.jsonl")


class TestDevopsAgentRightRepository:
    def test_the_refusal_is_an_agent_right_storage_error(self) -> None:
        assert issubclass(SEDevopsAgentRightRecordUnreadableError, SEDevopsAgentRightStorageError)

    async def test_a_saved_right_is_read(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        right = a_right()

        await repository.create(right)

        assert await repository.read(("acme/shop", AgentPermission.CONTENTS)) == right

    async def test_a_right_never_saved_is_not_found(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).read(("acme/shop", AgentPermission.CONTENTS)) is None

    async def test_a_revoke_saved_over_a_grant_is_what_read_returns(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_right(granted=True, minute=0))
        await repository.create(a_right(granted=False, minute=1))

        found = await repository.read(("acme/shop", AgentPermission.CONTENTS))

        assert found is not None
        assert found.granted is False

    async def test_a_grant_saved_over_a_revoke_is_what_read_returns(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_right(granted=False, minute=0))
        await repository.create(a_right(granted=True, minute=1))

        found = await repository.read(("acme/shop", AgentPermission.CONTENTS))

        assert found is not None
        assert found.granted is True

    async def test_each_change_is_kept_as_its_own_line(self, tmp_path: Path) -> None:
        path = tmp_path / "rights.jsonl"
        repository = DevopsAgentRightRepository(path)

        await repository.create(a_right(granted=True, minute=0))
        await repository.create(a_right(granted=False, minute=1))

        assert len(path.read_text(encoding="utf-8").splitlines()) == 2

    async def test_read_judges_one_permission_and_one_repository_only(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_right(permission=AgentPermission.ISSUES))
        await repository.create(a_right(repository="acme/other"))

        assert await repository.read(("acme/shop", AgentPermission.CONTENTS)) is None

    async def test_the_last_right_saved_per_permission_is_listed(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_right(permission=AgentPermission.CONTENTS, granted=True, minute=0))
        await repository.create(a_right(permission=AgentPermission.CONTENTS, granted=False, minute=1))
        await repository.create(a_right(permission=AgentPermission.ISSUES, granted=True, minute=2))

        listed = await repository.list("acme/shop")

        assert [(right.permission, right.granted) for right in listed] == [
            (AgentPermission.CONTENTS, False),
            (AgentPermission.ISSUES, True),
        ]

    async def test_the_rights_are_listed_sorted_by_permission_value(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        for permission in (AgentPermission.PULL_REQUESTS, AgentPermission.CONTENTS, AgentPermission.ISSUES):
            await repository.create(a_right(permission=permission))

        listed = await repository.list("acme/shop")

        assert [right.permission.value for right in listed] == ["contents", "issues", "pull_requests"]

    async def test_only_the_rights_of_the_repository_asked_are_listed(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_right(repository="acme/shop"))
        await repository.create(a_right(repository="acme/other", permission=AgentPermission.ISSUES))

        assert [right.permission for right in await repository.list("acme/other")] == [AgentPermission.ISSUES]

    async def test_a_repository_without_rights_lists_none(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).list("acme/shop") == []

    async def test_rights_survive_a_new_repository_on_the_same_file(self, tmp_path: Path) -> None:
        right = a_right()
        await a_repository(tmp_path).create(right)

        assert await a_repository(tmp_path).list("acme/shop") == [right]

    @pytest.mark.parametrize("line", ["not json", "[]", '{"repository": "acme/shop"}', '{"granted": "yes"}'])
    async def test_a_stored_line_that_does_not_validate_is_refused(self, tmp_path: Path, line: str) -> None:
        path = tmp_path / "rights.jsonl"
        path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SEDevopsAgentRightRecordUnreadableError):
            await DevopsAgentRightRepository(path).list("acme/shop")

    async def test_a_right_holding_a_line_break_is_refused(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await asyncio.to_thread(repository._append, "a\nb")

    async def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await DevopsAgentRightRepository(parent / "rights.jsonl").create(a_right())

    async def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "rights.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await DevopsAgentRightRepository(path).read(("acme/shop", AgentPermission.CONTENTS))

    async def test_a_file_that_is_not_utf8_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "rights.jsonl"
        path.write_bytes(b"\xff\xfe\xfa\n")

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await DevopsAgentRightRepository(path).read(("acme/shop", AgentPermission.CONTENTS))
