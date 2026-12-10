from __future__ import annotations

import os
from pathlib import Path

import pytest

from erp_devops.storage.request.exceptions import SERequestIntakeRecordUnreadableError
from erp_devops.storage.request.request import RequestRepository
from erp_models.ids.record_id import RecordId
from erp_models.records.request.intake.query import IntakeRecordQuery
from tests.storage.request.request.helpers import a_record


class TestListing:
    async def test_a_repository_with_no_folder_lists_nothing(self, tmp_path: Path) -> None:
        assert await RequestRepository(tmp_path / "never-made").list(IntakeRecordQuery()) == []

    async def test_an_empty_folder_lists_nothing(self, tmp_path: Path) -> None:
        assert await RequestRepository(tmp_path).list(IntakeRecordQuery()) == []

    async def test_every_record_is_listed_by_submission_id(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        for submission_id in ("sub-0003", "sub-0001", "sub-0002"):
            await repository.create(a_record(submission_id))

        listed = await repository.list(IntakeRecordQuery())

        assert [str(record.submission.submission_id) for record in listed] == ["sub-0001", "sub-0002", "sub-0003"]
        assert listed[0] == a_record("sub-0001")

    async def test_the_last_written_record_comes_first_when_asked(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        for index, submission_id in enumerate(("sub-0001", "sub-0002", "sub-0003")):
            await repository.create(a_record(submission_id))
            os.utime(tmp_path / f"{submission_id}.json", (1_700_000_000 + index, 1_700_000_000 + index))
        os.utime(tmp_path / "sub-0001.json", (1_700_000_100, 1_700_000_100))

        listed = await repository.list(IntakeRecordQuery(recently_changed_first=True))

        assert [str(record.submission.submission_id) for record in listed] == ["sub-0001", "sub-0003", "sub-0002"]

    async def test_a_record_updated_again_is_listed_once(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        await repository.create(a_record("sub-0001"))
        await repository.update(RecordId(value="sub-0001"), a_record("sub-0001", text="Changed."))

        listed = await repository.list(IntakeRecordQuery())

        assert len(listed) == 1
        assert listed[0].submission.request.text == "Changed."

    async def test_a_temporary_file_of_a_write_in_progress_is_not_a_record(self, tmp_path: Path) -> None:
        repository = RequestRepository(tmp_path)
        await repository.create(a_record("sub-0001"))
        (tmp_path / ".record-abc123.tmp").write_text("{", encoding="utf-8")

        listed = await repository.list(IntakeRecordQuery())

        assert [str(record.submission.submission_id) for record in listed] == ["sub-0001"]

    @pytest.mark.parametrize("recently_changed_first", [False, True])
    async def test_a_file_that_is_not_a_record_stops_the_listing(
        self, tmp_path: Path, recently_changed_first: bool
    ) -> None:
        repository = RequestRepository(tmp_path)
        await repository.create(a_record("sub-0001"))
        (tmp_path / "sub-0002.json").write_text("not json", encoding="utf-8")

        with pytest.raises(SERequestIntakeRecordUnreadableError):
            await repository.list(IntakeRecordQuery(recently_changed_first=recently_changed_first))
