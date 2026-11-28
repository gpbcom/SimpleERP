from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.storage.secrets.exceptions import SESecretError, SESecretUnreadableError
from erp_devops.storage.secrets.secret_file_reader import SecretFileReader
from tests.support.logs.log_capture import LogCapture


class TestSecretFileReader:
    def test_the_content_of_the_file_is_read(self, tmp_path: Path) -> None:
        (tmp_path / "token").write_text("s3cret-value", encoding="utf-8")

        assert SecretFileReader(tmp_path).read("token") == "s3cret-value"

    def test_the_surrounding_whitespace_is_stripped(self, tmp_path: Path) -> None:
        (tmp_path / "token").write_text("  s3cret-value\n\n", encoding="utf-8")

        assert SecretFileReader(tmp_path).read("token") == "s3cret-value"

    def test_text_in_utf8_is_read_as_written(self, tmp_path: Path) -> None:
        (tmp_path / "token").write_text("clé-été\n", encoding="utf-8")

        assert SecretFileReader(tmp_path).read("token") == "clé-été"

    def test_a_multi_line_secret_keeps_its_inner_lines(self, tmp_path: Path) -> None:
        (tmp_path / "key").write_text("line one\nline two\n", encoding="utf-8")

        assert SecretFileReader(tmp_path).read("key") == "line one\nline two"

    def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SESecretUnreadableError):
            SecretFileReader(tmp_path).read("absent")

    def test_a_missing_folder_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SESecretUnreadableError):
            SecretFileReader(tmp_path / "absent").read("token")

    @pytest.mark.parametrize("content", ["", "   \n\t\n"], ids=["empty", "blank"])
    def test_an_empty_file_is_refused(self, tmp_path: Path, content: str) -> None:
        (tmp_path / "token").write_text(content, encoding="utf-8")

        with pytest.raises(SESecretUnreadableError):
            SecretFileReader(tmp_path).read("token")

    @pytest.mark.parametrize("key", ["../token", "sub/token", "/etc/passwd", "..", "a/../token"])
    def test_a_key_that_is_not_a_plain_file_name_is_refused(self, tmp_path: Path, key: str) -> None:
        (tmp_path / "token").write_text("s3cret-value", encoding="utf-8")
        (tmp_path / "sub").mkdir()
        (tmp_path / "sub" / "token").write_text("s3cret-value", encoding="utf-8")

        with pytest.raises(SESecretUnreadableError):
            SecretFileReader(tmp_path / "sub").read(key)

    def test_a_folder_in_place_of_a_file_is_refused(self, tmp_path: Path) -> None:
        (tmp_path / "token").mkdir()

        with pytest.raises(SESecretUnreadableError):
            SecretFileReader(tmp_path).read("token")

    def test_the_unreadable_error_is_a_secret_error(self, tmp_path: Path) -> None:
        with pytest.raises(SESecretError):
            SecretFileReader(tmp_path).read("absent")

    def test_the_value_is_never_logged(self, tmp_path: Path) -> None:
        (tmp_path / "token").write_text("s3cret-value", encoding="utf-8")

        with LogCapture() as logs:
            SecretFileReader(tmp_path).read("token")

        assert not logs.contains("s3cret-value")

    def test_the_value_is_not_in_the_error_or_the_logs_of_a_refusal(self, tmp_path: Path) -> None:
        (tmp_path / "sub").mkdir()
        (tmp_path / "sub" / "token").write_text("s3cret-value", encoding="utf-8")

        with LogCapture() as logs, pytest.raises(SESecretUnreadableError) as raised:
            SecretFileReader(tmp_path).read("sub/token")

        assert "s3cret-value" not in str(raised.value)
        assert not logs.contains("s3cret-value")
