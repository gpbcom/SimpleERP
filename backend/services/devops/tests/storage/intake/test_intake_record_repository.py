from __future__ import annotations

import base64
from pathlib import Path
from typing import ClassVar, List, Optional

import pytest

from erp_devops.models.intake.enums import IntakeRoute
from erp_devops.models.intake.intake_record import IntakeRecord
from erp_devops.models.intake.intake_submission import IntakeSubmission
from erp_devops.models.intake.screenshots.masked_screenshot import MaskedScreenshot
from erp_devops.models.requests.bug_or_feature_request import BugOrFeatureRequest
from erp_devops.storage.intake.exceptions import (
    SEIntakeRecordStorageError,
    SEIntakeRecordUnreadableError,
    SEIntakeRecordUnwritableError,
)
from erp_devops.storage.intake.intake_record_repository import IntakeRecordRepository


class TestIntakeRecordRepository:
    PNG_BYTES: ClassVar[bytes] = b"\x89PNG\r\n\x1a\n" + bytes(range(256)) + b"\x00\xff end"
    TEXT: ClassVar[str] = "The invoice total is wrong, café été."

    def a_record(
        self,
        submission_id: str = "sub-1",
        text: str = "The invoice total is wrong, café été.",
        examples: Optional[List[str]] = None,
        with_screenshot: bool = True,
    ) -> IntakeRecord:
        screenshot = (
            MaskedScreenshot(png_base64=base64.b64encode(self.PNG_BYTES).decode("ascii")) if with_screenshot else None
        )
        submission = IntakeSubmission(
            submission_id=submission_id,
            request=BugOrFeatureRequest(company="Acme", reporter="Ada", kind="bug", text=text),
            examples=["Invoice 12", "Invoice 13 ünïcode"] if examples is None else examples,
            security=False,
            company_sectors=["SC09"],
            screenshot=screenshot,
        )
        return IntakeRecord(submission=submission, route=IntakeRoute.PUBLIC_ISSUE)

    def test_a_saved_record_is_loaded_back_equal(self, tmp_path: Path) -> None:
        repository = IntakeRecordRepository(tmp_path)
        record = self.a_record()

        repository.save(record)

        assert repository.load("sub-1") == record

    def test_the_text_the_examples_and_the_screenshot_bytes_are_kept_exactly(self, tmp_path: Path) -> None:
        repository = IntakeRecordRepository(tmp_path)
        repository.save(self.a_record())

        loaded = repository.load("sub-1")

        assert loaded is not None
        assert loaded.submission.request.text == self.TEXT
        assert loaded.submission.examples == ["Invoice 12", "Invoice 13 ünïcode"]
        assert loaded.submission.screenshot is not None
        assert loaded.submission.screenshot.png_bytes == self.PNG_BYTES

    def test_a_record_is_written_as_utf8_json_named_after_its_submission(self, tmp_path: Path) -> None:
        record = self.a_record()

        IntakeRecordRepository(tmp_path).save(record)

        path = tmp_path / "sub-1.json"
        assert path.read_text(encoding="utf-8") == record.model_dump_json()

    def test_a_second_save_replaces_the_first(self, tmp_path: Path) -> None:
        repository = IntakeRecordRepository(tmp_path)
        repository.save(self.a_record(text="First text."))
        second = self.a_record(text="Second text.", examples=[], with_screenshot=False)

        repository.save(second)

        assert repository.load("sub-1") == second
        assert [path.name for path in tmp_path.iterdir()] == ["sub-1.json"]

    def test_no_temporary_file_is_left_behind(self, tmp_path: Path) -> None:
        repository = IntakeRecordRepository(tmp_path)

        repository.save(self.a_record("sub-1"))
        repository.save(self.a_record("sub-1", text="Again."))
        repository.save(self.a_record("sub-2"))

        assert sorted(path.name for path in tmp_path.iterdir()) == ["sub-1.json", "sub-2.json"]

    def test_records_of_different_submissions_stay_apart(self, tmp_path: Path) -> None:
        repository = IntakeRecordRepository(tmp_path)
        first, second = self.a_record("sub-1", text="One."), self.a_record("sub-2", text="Two.")

        repository.save(first)
        repository.save(second)

        assert repository.load("sub-1") == first
        assert repository.load("sub-2") == second

    def test_a_second_repository_on_the_folder_reads_what_the_first_saved(self, tmp_path: Path) -> None:
        record = self.a_record()
        IntakeRecordRepository(tmp_path).save(record)

        assert IntakeRecordRepository(tmp_path).load("sub-1") == record

    def test_the_progress_of_a_record_survives_a_restart(self, tmp_path: Path) -> None:
        record = self.a_record().model_copy(update={"feature_number": 7, "ticket_number": 8, "filed": True})
        IntakeRecordRepository(tmp_path).save(record)

        loaded = IntakeRecordRepository(tmp_path).load("sub-1")

        assert loaded is not None
        assert (loaded.feature_number, loaded.ticket_number, loaded.filed) == (7, 8, True)

    def test_the_folder_is_created_when_it_is_missing(self, tmp_path: Path) -> None:
        records_dir = tmp_path / "deep" / "records"

        IntakeRecordRepository(records_dir).save(self.a_record())

        assert (records_dir / "sub-1.json").is_file()

    def test_an_absent_record_gives_none(self, tmp_path: Path) -> None:
        assert IntakeRecordRepository(tmp_path).load("absent") is None

    def test_an_absent_folder_gives_none(self, tmp_path: Path) -> None:
        assert IntakeRecordRepository(tmp_path / "never-made").load("sub-1") is None

    @pytest.mark.parametrize(
        "content",
        ["{not json", "", "[1, 2]", '{"submission": 1}', "{}"],
        ids=["bad-json", "empty", "a-list", "wrong-shape", "empty-object"],
    )
    def test_a_corrupt_file_is_refused(self, tmp_path: Path, content: str) -> None:
        (tmp_path / "sub-1.json").write_text(content, encoding="utf-8")

        with pytest.raises(SEIntakeRecordUnreadableError):
            IntakeRecordRepository(tmp_path).load("sub-1")

    def test_a_file_that_is_not_utf8_is_refused(self, tmp_path: Path) -> None:
        (tmp_path / "sub-1.json").write_bytes(b"\xff\xfe\x00 not utf8")

        with pytest.raises(SEIntakeRecordUnreadableError):
            IntakeRecordRepository(tmp_path).load("sub-1")

    def test_a_folder_that_is_a_file_cannot_be_written(self, tmp_path: Path) -> None:
        blocker = tmp_path / "records"
        blocker.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEIntakeRecordUnwritableError):
            IntakeRecordRepository(blocker).save(self.a_record())

    def test_a_folder_below_a_file_cannot_be_made(self, tmp_path: Path) -> None:
        blocker = tmp_path / "records"
        blocker.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEIntakeRecordUnwritableError):
            IntakeRecordRepository(blocker / "inner").save(self.a_record())

    def test_a_failed_save_keeps_the_record_already_stored(self, tmp_path: Path) -> None:
        repository = IntakeRecordRepository(tmp_path)
        record = self.a_record()
        repository.save(record)
        (tmp_path / "sub-2.json").mkdir()

        with pytest.raises(SEIntakeRecordUnwritableError):
            repository.save(self.a_record("sub-2"))

        assert repository.load("sub-1") == record
        assert sorted(path.name for path in tmp_path.iterdir()) == ["sub-1.json", "sub-2.json"]

    @pytest.mark.parametrize("error", [SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError])
    def test_each_refusal_is_a_storage_error(self, error: type[Exception]) -> None:
        assert issubclass(error, SEIntakeRecordStorageError)

    def test_a_corrupt_file_keeps_its_cause(self, tmp_path: Path) -> None:
        (tmp_path / "sub-1.json").write_text("{not json", encoding="utf-8")

        with pytest.raises(SEIntakeRecordUnreadableError) as raised:
            IntakeRecordRepository(tmp_path).load("sub-1")

        assert raised.value.__cause__ is not None

    def test_an_unwritable_folder_keeps_its_cause(self, tmp_path: Path) -> None:
        blocker = tmp_path / "records"
        blocker.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEIntakeRecordUnwritableError) as raised:
            IntakeRecordRepository(blocker).save(self.a_record())

        assert raised.value.__cause__ is not None
