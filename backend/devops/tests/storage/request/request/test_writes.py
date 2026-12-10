from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.storage.request.exceptions import (
    SERequestIntakeRecordStorageError,
    SERequestIntakeRecordUnwritableError,
)
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from tests.storage.request.request.helpers import a_record


class TestWrites:
    def test_an_unwritable_refusal_is_a_storage_error(self) -> None:
        assert issubclass(SERequestIntakeRecordUnwritableError, SERequestIntakeRecordStorageError)

    async def test_a_created_record_is_returned_and_read_back_equal(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        record = a_record()

        created = await repository.create(record)

        assert created == record
        assert await repository.read(RecordId(value="sub-1")) == record

    async def test_a_record_is_written_as_utf8_json_named_after_its_submission(self, tmp_path: Path) -> None:
        record = a_record()

        await RequestRepository(tmp_path).create(record)

        assert (tmp_path / "sub-1.json").read_text(encoding="utf-8") == record.model_dump_json()

    async def test_an_update_replaces_the_stored_record(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        await repository.create(a_record(text="First text."))
        second = a_record(text="Second text.", examples=[], with_screenshot=False)

        updated = await repository.update(RecordId(value="sub-1"), second)

        assert updated == second
        assert await repository.read(RecordId(value="sub-1")) == second
        assert [path.name for path in tmp_path.iterdir()] == ["sub-1.json"]

    async def test_no_temporary_file_is_left_behind(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)

        await repository.create(a_record("sub-1"))
        await repository.update(RecordId(value="sub-1"), a_record("sub-1", text="Again."))
        await repository.create(a_record("sub-2"))

        assert sorted(path.name for path in tmp_path.iterdir()) == ["sub-1.json", "sub-2.json"]

    async def test_the_progress_of_a_record_survives_a_restart(self, tmp_path: Path) -> None:
        record = a_record().model_copy(update={"feature_number": 7, "ticket_number": 8, "filed": True})
        await RequestRepository(tmp_path).create(record)

        loaded = await RequestRepository(tmp_path).read(RecordId(value="sub-1"))

        assert loaded is not None
        assert (loaded.feature_number, loaded.ticket_number, loaded.filed) == (7, 8, True)

    async def test_the_folder_is_created_when_it_is_missing(self, tmp_path: Path) -> None:
        records_dir = tmp_path / "deep" / "records"

        await RequestRepository(records_dir).create(a_record())

        assert (records_dir / "sub-1.json").is_file()

    @pytest.mark.parametrize("operation", ["create", "update"])
    @pytest.mark.parametrize("inner", [False, True], ids=["folder-is-a-file", "below-a-file"])
    async def test_a_folder_that_cannot_be_written_is_refused_with_its_cause(
        self, tmp_path: Path, operation: str, inner: bool
    ) -> None:
        blocker = tmp_path / "records"
        blocker.write_text("not a folder", encoding="utf-8")
        repository = RequestRepository(blocker / "inner" if inner else blocker)

        arguments = {"create": (a_record(),), "update": ("sub-1", a_record())}[operation]

        with pytest.raises(SERequestIntakeRecordUnwritableError) as raised:
            await getattr(repository, operation)(*arguments)

        assert raised.value.__cause__ is not None

    async def test_a_failed_create_keeps_the_record_already_stored(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        record = a_record()
        await repository.create(record)
        (tmp_path / "sub-2.json").mkdir()

        with pytest.raises(SERequestIntakeRecordUnwritableError):
            await repository.create(a_record("sub-2"))

        assert await repository.read(RecordId(value="sub-1")) == record
        assert sorted(path.name for path in tmp_path.iterdir()) == ["sub-1.json", "sub-2.json"]
