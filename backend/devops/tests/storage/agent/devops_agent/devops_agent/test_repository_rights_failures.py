from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.exceptions import (
    SEDevOpsAgentRightRecordUnreadableError,
    SEDevOpsAgentRightStorageError,
)
from erp_devops.storage.bases.exceptions.json_lines_file_errors import (
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)
from erp_models.records.agent.devops_agent_right.devops_agent_right import DevOpsAgentRight
from erp_models.records.platform.audit_entry.enums import ActorRole
from erp_models.schema.requests.agent.right_change.enums import AgentPermission


class TestDevOpsAgentRepositoryRightsFailures:
    def a_right(self) -> DevOpsAgentRight:
        return DevOpsAgentRight(
            repository="acme/shop",
            permission=AgentPermission.CONTENTS,
            granted=True,
            changed_by=ActorRole.MAINTAINER,
            changed_at=datetime(2026, 1, 1, 10, 0, tzinfo=UTC),
        )

    def a_repository(self, rights_path: Path) -> DevOpsAgentRepository:
        return DevOpsAgentRepository(rights_path.with_name("runs.jsonl"), rights_path)

    def test_the_refusal_is_an_agent_right_storage_error(self) -> None:
        assert issubclass(SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError)

    @pytest.mark.parametrize("line", ["not json", "[]", '{"repository": "acme/shop"}', '{"granted": "yes"}'])
    async def test_a_stored_line_that_does_not_validate_is_refused(self, tmp_path: Path, line: str) -> None:
        path = tmp_path / "rights.jsonl"
        path.write_text(line + "\n", encoding="utf-8")

        with pytest.raises(SEDevOpsAgentRightRecordUnreadableError):
            await self.a_repository(path).list_rights("acme/shop")

    async def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            await self.a_repository(parent / "rights.jsonl").create_right(self.a_right())

    async def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "rights.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await self.a_repository(path).read_right(("acme/shop", AgentPermission.CONTENTS))

    async def test_a_file_that_is_not_utf8_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "rights.jsonl"
        path.write_bytes(b"\xff\xfe\xfa\n")

        with pytest.raises(SEJsonLinesFileUnreadableError):
            await self.a_repository(path).read_right(("acme/shop", AgentPermission.CONTENTS))
