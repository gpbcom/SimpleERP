from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.storage.copy.copy_repository import CopyRepository
from erp_devops.storage.copy.exceptions import SECopyStorageUnreadableError
from tests.storage.copy.copy_repository.helpers import a_copy, a_repository


class TestMaskedCopies:
    async def test_a_saved_copy_is_read_back_equal(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)

        await repository.create(a_copy())

        assert await repository.read("run-1") == a_copy()

    async def test_saving_writes_one_file_named_after_the_run_and_creates_the_folder(self, tmp_path: Path) -> None:
        repository = CopyRepository(tmp_path / "source", tmp_path / "deep" / "copies", tmp_path / "audit.jsonl")

        await repository.create(a_copy())

        assert (tmp_path / "deep" / "copies" / "run-1.json").is_file()

    async def test_a_run_never_saved_has_no_copy(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).read("run-9") is None

    async def test_a_second_save_for_the_same_run_replaces_the_first(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_copy(logs=("old",)))

        await repository.create(a_copy(logs=("new",)))

        assert await repository.read("run-1") == a_copy(logs=("new",))
        assert len(list((tmp_path / "copies").iterdir())) == 1

    async def test_the_copies_of_two_runs_stay_apart(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_copy("run-1"))
        await repository.create(a_copy("run-2"))

        assert await repository.read("run-1") == a_copy("run-1")
        assert await repository.read("run-2") == a_copy("run-2")

    async def test_the_blocking_read_gives_the_same_copy(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_copy())

        assert repository.saved_copy("run-1") == a_copy()
        assert repository.saved_copy("run-9") is None

    @pytest.mark.parametrize("content", ["{not json", "[]", '{"run_id": "run-1"}', ""])
    async def test_an_unreadable_file_is_refused(self, tmp_path: Path, content: str) -> None:
        folder = tmp_path / "copies"
        folder.mkdir()
        (folder / "run-1.json").write_text(content, encoding="utf-8")

        with pytest.raises(SECopyStorageUnreadableError):
            await a_repository(tmp_path).read("run-1")
