from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.storage.request.exceptions import (
    SERequestIntakeRecordStorageError,
    SERequestIntakeRecordUnreadableError,
)
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from tests.storage.request.request.helpers import EXAMPLES, PNG_BYTES, TEXT, a_record


class TestReads:
    def test_an_unreadable_refusal_is_a_storage_error(self) -> None:
        assert issubclass(SERequestIntakeRecordUnreadableError, SERequestIntakeRecordStorageError)

    async def test_the_text_the_examples_and_the_screenshot_bytes_are_kept_exactly(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        await repository.create(a_record())

        loaded = await repository.read(RecordId(value="sub-1"))

        assert loaded is not None
        assert loaded.submission.request.text == TEXT
        assert loaded.submission.examples == EXAMPLES
        assert loaded.submission.screenshot is not None
        assert loaded.submission.screenshot.png_bytes == PNG_BYTES

    async def test_records_of_different_submissions_stay_apart(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        first, second = a_record("sub-1", text="One."), a_record("sub-2", text="Two.")
        await repository.create(first)
        await repository.create(second)

        assert await repository.read(RecordId(value="sub-1")) == first
        assert await repository.read(RecordId(value="sub-2")) == second

    async def test_a_second_repository_on_the_folder_reads_what_the_first_wrote(self, tmp_path: Path) -> None:
        record = a_record()
        await RequestRepository(tmp_path).create(record)

        assert await RequestRepository(tmp_path).read(RecordId(value="sub-1")) == record

    async def test_an_unknown_id_gives_none(self, tmp_path: Path) -> None:
        assert await RequestRepository(tmp_path).read(RecordId(value="absent")) is None

    async def test_an_absent_folder_gives_none(self, tmp_path: Path) -> None:
        assert await RequestRepository(tmp_path / "never-made").read(RecordId(value="sub-1")) is None

    @pytest.mark.parametrize(
        "content",
        ["{not json", "", "[1, 2]", '{"submission": 1}', "{}"],
        ids=["bad-json", "empty", "a-list", "wrong-shape", "empty-object"],
    )
    async def test_a_corrupt_file_is_refused(self, tmp_path: Path, content: str) -> None:
        (tmp_path / "sub-1.json").write_text(content, encoding="utf-8")

        with pytest.raises(SERequestIntakeRecordUnreadableError):
            await RequestRepository(tmp_path).read(RecordId(value="sub-1"))

    async def test_a_file_that_is_not_utf8_is_refused(self, tmp_path: Path) -> None:
        (tmp_path / "sub-1.json").write_bytes(b"\xff\xfe\x00 not utf8")

        with pytest.raises(SERequestIntakeRecordUnreadableError):
            await RequestRepository(tmp_path).read(RecordId(value="sub-1"))

    async def test_a_corrupt_file_keeps_its_cause(self, tmp_path: Path) -> None:
        (tmp_path / "sub-1.json").write_text("{not json", encoding="utf-8")

        with pytest.raises(SERequestIntakeRecordUnreadableError) as raised:
            await RequestRepository(tmp_path).read(RecordId(value="sub-1"))

        assert raised.value.__cause__ is not None
