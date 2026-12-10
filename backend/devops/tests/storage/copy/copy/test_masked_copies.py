from __future__ import annotations

import json
from pathlib import Path

import pytest

from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy.exceptions import SECopyStorageUnreadableError
from erp_models.ids.record_id import RecordId
from tests.storage.copy.copy.helpers import a_copy, a_repository


class TestMaskedCopies:
    async def test_a_saved_copy_is_read_back_equal(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)

        await repository.create(a_copy())

        assert await repository.read(RecordId(value="run-1")) == a_copy()

    async def test_saving_writes_one_file_named_after_the_run_and_creates_the_folder(self, tmp_path: Path) -> None:
        repository = CopyRepository(tmp_path / "deep" / "copies", tmp_path / "audit.jsonl")

        await repository.create(a_copy())

        assert (tmp_path / "deep" / "copies" / "run-1.json").is_file()

    async def test_a_run_never_saved_has_no_copy(self, tmp_path: Path) -> None:
        assert await a_repository(tmp_path).read(RecordId(value="run-9")) is None

    async def test_a_second_save_for_the_same_run_replaces_the_first(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_copy(logs=("old",)))

        await repository.create(a_copy(logs=("new",)))

        assert await repository.read(RecordId(value="run-1")) == a_copy(logs=("new",))
        assert len(list((tmp_path / "copies").iterdir())) == 1

    async def test_the_copies_of_two_runs_stay_apart(self, tmp_path: Path) -> None:
        repository = a_repository(tmp_path)
        await repository.create(a_copy("run-1"))
        await repository.create(a_copy("run-2"))

        assert await repository.read(RecordId(value="run-1")) == a_copy("run-1")
        assert await repository.read(RecordId(value="run-2")) == a_copy("run-2")

    @pytest.mark.parametrize("content", ["{not json", "[]", '{"run_id": "run-1"}', ""])
    async def test_an_unreadable_file_is_refused(self, tmp_path: Path, content: str) -> None:
        folder = tmp_path / "copies"
        folder.mkdir()
        (folder / "run-1.json").write_text(content, encoding="utf-8")

        with pytest.raises(SECopyStorageUnreadableError):
            await a_repository(tmp_path).read(RecordId(value="run-1"))

    async def test_the_stored_file_holds_the_ids_as_plain_texts(self, tmp_path: Path) -> None:
        await a_repository(tmp_path).create(a_copy())

        stored = json.loads((tmp_path / "copies" / "run-1.json").read_text(encoding="utf-8"))

        assert stored["run_id"] == "run-1"
        assert stored["company_id"] == "C-laptop-seeded"

    async def test_a_file_written_before_the_change_is_read_back(self, tmp_path: Path) -> None:
        folder = tmp_path / "copies"
        folder.mkdir()
        legacy = {
            "run_id": "run-1",
            "company_id": "C-laptop-seeded",
            "country": "FR",
            "state": "ready",
            "refreshed_at": "2027-03-01T10:00:00Z",
            "records": {"customers": [{"id": "CU-1", "name": "[masked]"}]},
            "logs": ["one line"],
            "events": [{"kind": "invoice.failed"}],
            "metrics": {"error_rate": 0.02},
        }
        (folder / "run-1.json").write_text(json.dumps(legacy), encoding="utf-8")

        assert await a_repository(tmp_path).read(RecordId(value="run-1")) == a_copy()

    @pytest.mark.parametrize("run_id", ["../run-1", "a/b"])
    async def test_a_run_id_that_cannot_name_a_file_is_refused(self, tmp_path: Path, run_id: str) -> None:
        with pytest.raises(SECopyStorageUnreadableError):
            await a_repository(tmp_path).read(RecordId(value=run_id))
