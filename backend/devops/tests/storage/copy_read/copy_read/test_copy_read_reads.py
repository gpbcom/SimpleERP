from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import pytest

from erp_devops.storage.copy_read.copy_read import CopyReadRepository
from erp_devops.storage.copy_read.exceptions import SECopyReadUnreadableError
from tests.storage.copy_read.copy_read.helpers import a_read


class TestReads:
    def repository(self, tmp_path: Path, audit: str = "audit.jsonl") -> CopyReadRepository:
        return CopyReadRepository(tmp_path / audit)

    async def test_no_audit_file_means_no_reads(self, tmp_path: Path) -> None:
        assert await self.repository(tmp_path).list(None) == []

    async def test_each_append_adds_one_json_line(self, tmp_path: Path) -> None:
        repository = self.repository(tmp_path)

        await repository.create(a_read(minute=0))
        await repository.create(a_read(minute=1))

        assert len((tmp_path / "audit.jsonl").read_text(encoding="utf-8").splitlines()) == 2

    async def test_an_append_never_rewrites_the_earlier_bytes(self, tmp_path: Path) -> None:
        path = tmp_path / "audit.jsonl"
        repository = self.repository(tmp_path)
        await repository.create(a_read(minute=0))
        before = path.read_bytes()

        await repository.create(a_read(minute=1, refused=True))

        assert path.read_bytes().startswith(before)
        assert len(path.read_bytes()) > len(before)

    async def test_the_reads_come_back_in_the_order_they_were_appended(self, tmp_path: Path) -> None:
        repository = self.repository(tmp_path)
        reads = [a_read(minute=0), a_read(minute=1, tool="drop_table", refused=True), a_read(minute=2)]
        for read in reads:
            await repository.create(read)

        assert await repository.list(None) == reads

    @pytest.mark.parametrize(
        ("run_id", "expected"),
        [("run-1", [0, 2]), ("run-2", [1]), ("run-3", []), (None, [0, 1, 2])],
    )
    async def test_the_reads_are_filtered_by_run(
        self, tmp_path: Path, run_id: Optional[str], expected: List[int]
    ) -> None:
        repository = self.repository(tmp_path)
        await repository.create(a_read("run-1", minute=0))
        await repository.create(a_read("run-2", minute=1))
        await repository.create(a_read("run-1", minute=2))

        assert [read.read_at.minute for read in await repository.list(run_id)] == expected

    async def test_the_audit_folder_is_created_when_missing(self, tmp_path: Path) -> None:
        await self.repository(tmp_path, "deep/audit.jsonl").create(a_read())

        assert (tmp_path / "deep" / "audit.jsonl").is_file()

    async def test_a_line_that_is_not_a_read_is_refused(self, tmp_path: Path) -> None:
        (tmp_path / "audit.jsonl").write_text("{not json\n", encoding="utf-8")

        with pytest.raises(SECopyReadUnreadableError):
            await self.repository(tmp_path).list(None)
