from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import pytest

from erp_devops.storage.copy.copy_repository import CopyRepository
from erp_devops.storage.copy.exceptions import SECopyStorageUnreadableError
from tests.storage.copy.copy_repository.helpers import a_read


class TestReadRecords:
    def repository(self, tmp_path: Path, audit: str = "audit.jsonl") -> CopyRepository:
        return CopyRepository(tmp_path / "source", tmp_path / "copies", tmp_path / audit)

    def test_no_audit_file_means_no_reads(self, tmp_path: Path) -> None:
        assert self.repository(tmp_path).reads() == []

    def test_each_append_adds_one_json_line(self, tmp_path: Path) -> None:
        repository = self.repository(tmp_path)

        repository.append_read(a_read(minute=0))
        repository.append_read(a_read(minute=1))

        assert len((tmp_path / "audit.jsonl").read_text(encoding="utf-8").splitlines()) == 2

    def test_an_append_never_rewrites_the_earlier_bytes(self, tmp_path: Path) -> None:
        path = tmp_path / "audit.jsonl"
        repository = self.repository(tmp_path)
        repository.append_read(a_read(minute=0))
        before = path.read_bytes()

        repository.append_read(a_read(minute=1, refused=True))

        assert path.read_bytes().startswith(before)
        assert len(path.read_bytes()) > len(before)

    def test_the_reads_come_back_in_the_order_they_were_appended(self, tmp_path: Path) -> None:
        repository = self.repository(tmp_path)
        reads = [a_read(minute=0), a_read(minute=1, tool="drop_table", refused=True), a_read(minute=2)]
        for read in reads:
            repository.append_read(read)

        assert repository.reads() == reads

    @pytest.mark.parametrize(
        ("run_id", "expected"),
        [("run-1", [0, 2]), ("run-2", [1]), ("run-3", []), (None, [0, 1, 2])],
    )
    def test_the_reads_are_filtered_by_run(self, tmp_path: Path, run_id: Optional[str], expected: List[int]) -> None:
        repository = self.repository(tmp_path)
        repository.append_read(a_read("run-1", minute=0))
        repository.append_read(a_read("run-2", minute=1))
        repository.append_read(a_read("run-1", minute=2))

        assert [read.read_at.minute for read in repository.reads(run_id)] == expected

    def test_the_audit_folder_is_created_when_missing(self, tmp_path: Path) -> None:
        self.repository(tmp_path, "deep/audit.jsonl").append_read(a_read())

        assert (tmp_path / "deep" / "audit.jsonl").is_file()

    def test_a_line_that_is_not_a_read_is_refused(self, tmp_path: Path) -> None:
        (tmp_path / "audit.jsonl").write_text("{not json\n", encoding="utf-8")

        with pytest.raises(SECopyStorageUnreadableError):
            self.repository(tmp_path).reads()
