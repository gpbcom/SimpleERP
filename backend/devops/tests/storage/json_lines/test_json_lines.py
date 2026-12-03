from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.storage.json_lines.exceptions.json_lines_file_errors import (
    SEJsonLinesFileError,
    SEJsonLinesFileUnreadableError,
    SEJsonLinesFileUnwritableError,
)
from tests.support.json_lines.sample_json_lines import SampleJsonLinesRepository


class TestJsonLinesRepository:
    def test_the_file_errors_share_one_family(self) -> None:
        assert issubclass(SEJsonLinesFileUnreadableError, SEJsonLinesFileError)
        assert issubclass(SEJsonLinesFileUnwritableError, SEJsonLinesFileError)

    def test_a_missing_file_has_no_lines(self, tmp_path: Path) -> None:
        assert SampleJsonLinesRepository(tmp_path / "x.jsonl").read_all_lines() == []

    def test_lines_are_read_back_in_the_order_appended(self, tmp_path: Path) -> None:
        repository = SampleJsonLinesRepository(tmp_path / "x.jsonl")

        repository.append_line("one")
        repository.append_line("two")

        assert repository.read_all_lines() == ["one", "two"]
        assert (tmp_path / "x.jsonl").read_text(encoding="utf-8") == "one\ntwo\n"

    def test_empty_lines_are_skipped(self, tmp_path: Path) -> None:
        path = tmp_path / "x.jsonl"
        path.write_text("one\n\n  \ntwo\n", encoding="utf-8")

        assert SampleJsonLinesRepository(path).read_all_lines() == ["one", "two"]

    def test_the_parent_folders_are_created(self, tmp_path: Path) -> None:
        path = tmp_path / "a" / "b" / "x.jsonl"

        SampleJsonLinesRepository(path).append_line("one")

        assert path.is_file()

    @pytest.mark.parametrize("line", ["a\nb", "a\rb", "a\r\nb"])
    def test_a_line_holding_a_line_break_is_refused(self, tmp_path: Path, line: str) -> None:
        path = tmp_path / "x.jsonl"

        with pytest.raises(SEJsonLinesFileUnwritableError):
            SampleJsonLinesRepository(path).append_line(line)

        assert not path.exists()

    def test_a_parent_that_is_a_file_makes_the_write_refused(self, tmp_path: Path) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            SampleJsonLinesRepository(parent / "x.jsonl").append_line("one")

    def test_a_folder_at_the_path_makes_the_write_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "x.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnwritableError):
            SampleJsonLinesRepository(path).append_line("one")

    def test_a_folder_at_the_path_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "x.jsonl"
        path.mkdir()

        with pytest.raises(SEJsonLinesFileUnreadableError):
            SampleJsonLinesRepository(path).read_all_lines()

    def test_a_file_that_is_not_utf8_makes_the_read_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "x.jsonl"
        path.write_bytes(b"\xff\xfe\xfa\n")

        with pytest.raises(SEJsonLinesFileUnreadableError):
            SampleJsonLinesRepository(path).read_all_lines()

    def test_the_error_log_never_holds_the_line(self, tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
        parent = tmp_path / "parent"
        parent.write_text("not a folder", encoding="utf-8")

        with pytest.raises(SEJsonLinesFileUnwritableError):
            SampleJsonLinesRepository(parent / "x.jsonl").append_line("secret")

        assert "secret" not in caplog.text

    async def test_the_async_operations_use_the_helpers(self, tmp_path: Path) -> None:
        repository = SampleJsonLinesRepository(tmp_path / "x.jsonl")

        await repository.create("alpha")

        assert await repository.read("alpha") == "alpha"
        assert await repository.list("alp") == ["alpha"]
