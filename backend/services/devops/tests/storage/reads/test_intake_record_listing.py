from __future__ import annotations

import os
from pathlib import Path

import pytest

from erp_devops.storage.intake.exceptions import SEIntakeRecordUnreadableError
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository
from tests.storage.reads.helpers import a_record


class TestIntakeRecordListing:
    def test_a_repository_with_no_folder_lists_nothing(self, repository: IntakeRecordRepository) -> None:
        assert repository.list_records() == []

    def test_an_empty_folder_lists_nothing(self, tmp_path: Path) -> None:
        folder = tmp_path / "records"
        folder.mkdir()
        assert IntakeRecordRepository(folder).list_records() == []

    def test_every_saved_record_is_listed_by_submission_id(self, repository: IntakeRecordRepository) -> None:
        for submission_id in ("sub-0003", "sub-0001", "sub-0002"):
            repository.save(a_record(submission_id))

        listed = repository.list_records()

        assert [record.submission.submission_id for record in listed] == ["sub-0001", "sub-0002", "sub-0003"]
        assert listed[0] == a_record("sub-0001")

    def test_a_record_saved_again_is_listed_once(self, repository: IntakeRecordRepository) -> None:
        repository.save(a_record("sub-0001"))
        repository.save(a_record("sub-0001", feature=5))

        listed = repository.list_records()

        assert len(listed) == 1
        assert listed[0].feature_number == 5

    def test_a_temporary_file_of_a_save_in_progress_is_not_a_record(
        self, repository: IntakeRecordRepository, tmp_path: Path
    ) -> None:
        repository.save(a_record("sub-0001"))
        (tmp_path / "records" / ".record-abc123.tmp").write_text("{", encoding="utf-8")

        assert [record.submission.submission_id for record in repository.list_records()] == ["sub-0001"]

    def test_a_file_that_is_not_a_record_stops_the_listing(
        self, repository: IntakeRecordRepository, tmp_path: Path
    ) -> None:
        repository.save(a_record("sub-0001"))
        (tmp_path / "records" / "sub-0002.json").write_text("not json", encoding="utf-8")

        with pytest.raises(SEIntakeRecordUnreadableError):
            repository.list_records()

    def test_the_time_a_record_changed_is_its_file_time(
        self, repository: IntakeRecordRepository, tmp_path: Path
    ) -> None:
        repository.save(a_record("sub-0001"))
        os.utime(tmp_path / "records" / "sub-0001.json", (1_700_000_000, 1_700_000_000))

        assert repository.modified_at("sub-0001") == 1_700_000_000

    def test_the_time_of_a_missing_record_is_none(self, repository: IntakeRecordRepository) -> None:
        assert repository.modified_at("sub-0009") is None
