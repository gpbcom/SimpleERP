from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import List, Optional

import pytest

from erp_devops.storage.copy.copy import CopyRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.records.copy.read import CopyRead


class TestCopyReads:
    def a_read(
        self, run_id: str = "run-1", minute: int = 0, tool: str = "copy_logs", refused: bool = False
    ) -> CopyRead:
        return CopyRead(
            run_id=RecordId(value=run_id),
            company_id=CompanyId(value="C-laptop-seeded"),
            tool=tool,
            outcome=ReadOutcome.REFUSED if refused else ReadOutcome.SERVED,
            read_at=datetime(2027, 3, 1, 10, minute, tzinfo=UTC),
            reason="Another company." if refused else None,
        )

    def a_repository(self, tmp_path: Path, audit: str = "audit.jsonl") -> CopyRepository:
        return CopyRepository(tmp_path / "copies", tmp_path / audit)

    async def test_create_copy_read_gives_back_the_read_saved(self, tmp_path: Path) -> None:
        read = self.a_read()

        assert await self.a_repository(tmp_path).create_copy_read(read) == read

    async def test_no_audit_file_means_no_reads(self, tmp_path: Path) -> None:
        assert await self.a_repository(tmp_path).list_copy_reads(None) == []

    async def test_each_append_adds_one_json_line_to_audit_path(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)

        await repository.create_copy_read(self.a_read(minute=0))
        await repository.create_copy_read(self.a_read(minute=1))

        assert len((tmp_path / "audit.jsonl").read_text(encoding="utf-8").splitlines()) == 2

    async def test_an_append_never_rewrites_the_earlier_bytes(self, tmp_path: Path) -> None:
        path = tmp_path / "audit.jsonl"
        repository = self.a_repository(tmp_path)
        await repository.create_copy_read(self.a_read(minute=0))
        before = path.read_bytes()

        await repository.create_copy_read(self.a_read(minute=1, refused=True))

        assert path.read_bytes().startswith(before)
        assert len(path.read_bytes()) > len(before)

    async def test_the_reads_come_back_in_the_order_they_were_appended(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        reads = [self.a_read(minute=0), self.a_read(minute=1, tool="drop_table", refused=True), self.a_read(minute=2)]
        for read in reads:
            await repository.create_copy_read(read)

        assert await repository.list_copy_reads(None) == reads

    @pytest.mark.parametrize(
        ("run_id", "expected"),
        [
            (RecordId(value="run-1"), [0, 2]),
            (RecordId(value="run-2"), [1]),
            (RecordId(value="run-3"), []),
            (None, [0, 1, 2]),
        ],
    )
    async def test_the_reads_are_filtered_by_run(
        self, tmp_path: Path, run_id: Optional[RecordId], expected: List[int]
    ) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_copy_read(self.a_read("run-1", minute=0))
        await repository.create_copy_read(self.a_read("run-2", minute=1))
        await repository.create_copy_read(self.a_read("run-1", minute=2))

        assert [read.read_at.minute for read in await repository.list_copy_reads(run_id)] == expected

    async def test_a_run_never_read_is_not_found(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        await repository.create_copy_read(self.a_read("run-1"))

        assert await repository.read_copy_read(RecordId(value="run-9")) is None

    async def test_a_run_read_is_found_by_its_run(self, tmp_path: Path) -> None:
        repository = self.a_repository(tmp_path)
        first = self.a_read("run-1", minute=0)
        await repository.create_copy_read(first)
        await repository.create_copy_read(self.a_read("run-2", minute=1))

        assert await repository.read_copy_read(RecordId(value="run-1")) == first

    async def test_the_audit_folder_is_created_when_missing(self, tmp_path: Path) -> None:
        await self.a_repository(tmp_path, "deep/audit.jsonl").create_copy_read(self.a_read())

        assert (tmp_path / "deep" / "audit.jsonl").is_file()
