from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import JsonValue

from tests.ci.feature_study.study_note.helpers import (
    CODE_PATH,
    ISSUE,
    SCRIPT,
    SETTING_PATH,
    SPEC_PATH,
    a_note,
    make_repo,
    run_check,
    run_script,
    write_note,
)


class TestStudyNoteCheck:
    @pytest.mark.parametrize("outcome", ["new-need", "already-met", "unknown-area"])
    def test_a_valid_note_passes_in_silence(self, tmp_path: Path, outcome: str) -> None:
        result = run_check(tmp_path, a_note(outcome))
        assert SCRIPT.exists()
        assert (result.returncode, result.stdout, result.stderr) == (0, "", "")

    def test_an_unreadable_file_is_refused(self, tmp_path: Path) -> None:
        root = make_repo(tmp_path)
        arguments = ["check", "--note", str(tmp_path / "none.json"), "--issue", str(ISSUE), "--root", str(root)]
        result = run_script(arguments)
        assert result.returncode == 1
        assert result.stderr.strip()

    def test_text_that_is_not_json_is_refused(self, tmp_path: Path) -> None:
        root = make_repo(tmp_path)
        path = tmp_path / "note.json"
        path.write_text("not json", encoding="utf-8")
        result = run_script(["check", "--note", str(path), "--issue", str(ISSUE), "--root", str(root)])
        assert result.returncode == 1
        assert result.stderr.strip()

    def test_a_json_list_is_refused(self, tmp_path: Path) -> None:
        assert run_check(tmp_path, [1, 2]).returncode == 1

    @pytest.mark.parametrize("request_value", [True, "42", 43, 4.2, None])
    def test_a_request_that_is_not_the_issue_is_refused(self, tmp_path: Path, request_value: JsonValue) -> None:
        note = a_note("new-need")
        note["request"] = request_value
        result = run_check(tmp_path, note)
        assert result.returncode == 1
        assert result.stdout == ""
        assert "request" in result.stderr

    @pytest.mark.parametrize("outcome", ["done", "", None, 3])
    def test_an_unknown_outcome_is_refused(self, tmp_path: Path, outcome: JsonValue) -> None:
        note = a_note("new-need")
        note["outcome"] = outcome
        result = run_check(tmp_path, note)
        assert result.returncode == 1
        assert "outcome" in result.stderr

    @pytest.mark.parametrize("outcome", ["new-need", "already-met"])
    @pytest.mark.parametrize(
        ("key", "value"),
        [
            ("specs_read", []),
            ("code_read", []),
            ("summary", "   "),
            ("summary", ""),
            ("specs_read", [{"path": "/etc/passwd.md"}]),
            ("specs_read", [{"path": "docs/specs/../../secret.md"}]),
            ("specs_read", [{"path": "README.md"}]),
            ("specs_read", [{"path": "docs/specs/02-functional/f25-devops-agents/README.txt"}]),
            ("specs_read", [{"path": "docs/specs/missing.md"}]),
            ("code_read", [{"path": "/etc/passwd"}]),
            ("code_read", [{"path": "plugins/../README.md"}]),
            ("code_read", [{"path": SPEC_PATH}]),
            ("code_read", [{"path": "plugins/demo/src/missing.py"}]),
        ],
    )
    def test_a_study_that_is_not_backed_by_real_reads_is_refused(
        self, tmp_path: Path, outcome: str, key: str, value: JsonValue
    ) -> None:
        note = a_note(outcome)
        note[key] = value
        result = run_check(tmp_path, note)
        assert result.returncode == 1
        assert result.stdout == ""
        assert result.stderr.strip()

    def test_every_problem_is_printed_on_its_own_line(self, tmp_path: Path) -> None:
        note = a_note("new-need")
        note["specs_read"] = []
        note["code_read"] = []
        note["summary"] = ""
        result = run_check(tmp_path, note)
        assert result.returncode == 1
        assert len(result.stderr.strip().splitlines()) >= 3

    @pytest.mark.parametrize(
        "met_by",
        [
            {"kind": "database", "path": CODE_PATH},
            {"kind": "plugin", "path": "plugins/other/src/other.py"},
            {"kind": "setting"},
            "plugin",
            None,
        ],
    )
    def test_an_already_met_note_needs_a_valid_met_by(self, tmp_path: Path, met_by: JsonValue) -> None:
        note = a_note("already-met")
        note["met_by"] = met_by
        assert run_check(tmp_path, note).returncode == 1

    def test_an_already_met_note_without_met_by_is_refused(self, tmp_path: Path) -> None:
        note = a_note("already-met")
        del note["met_by"]
        assert run_check(tmp_path, note).returncode == 1

    @pytest.mark.parametrize("answer", ["", "  ", None])
    def test_an_already_met_note_needs_an_answer(self, tmp_path: Path, answer: JsonValue) -> None:
        note = a_note("already-met")
        note["answer"] = answer
        assert run_check(tmp_path, note).returncode == 1

    def test_an_already_met_note_may_cite_a_setting_it_read(self, tmp_path: Path) -> None:
        note = a_note("already-met")
        note["code_read"] = [{"path": CODE_PATH}, {"path": SETTING_PATH}]
        note["met_by"] = {"kind": "setting", "path": SETTING_PATH}
        assert run_check(tmp_path, note).returncode == 0

    def test_an_already_met_note_may_cite_a_spec_page_it_read(self, tmp_path: Path) -> None:
        note = a_note("already-met")
        note["met_by"] = {"kind": "setting", "path": SPEC_PATH}
        assert run_check(tmp_path, note).returncode == 0

    @pytest.mark.parametrize(("key", "value"), [("met_by", {"kind": "plugin", "path": CODE_PATH}), ("answer", "Done.")])
    def test_a_new_need_note_refuses_met_by_and_answer(self, tmp_path: Path, key: str, value: JsonValue) -> None:
        note = a_note("new-need")
        note[key] = value
        assert run_check(tmp_path, note).returncode == 1

    @pytest.mark.parametrize("outcome", ["new-need", "already-met", "unknown-area"])
    def test_an_unknown_key_is_refused(self, tmp_path: Path, outcome: str) -> None:
        note = a_note(outcome)
        note["extra"] = "x"
        result = run_check(tmp_path, note)
        assert result.returncode == 1
        assert "extra" in result.stderr

    def test_an_unknown_area_note_needs_only_request_and_outcome(self, tmp_path: Path) -> None:
        note = a_note("unknown-area")
        assert set(note) == {"request", "outcome"}
        assert run_check(tmp_path, note).returncode == 0

    def test_a_note_for_another_issue_is_refused(self, tmp_path: Path) -> None:
        root = make_repo(tmp_path)
        path = write_note(tmp_path, a_note("new-need"))
        result = run_script(["check", "--note", str(path), "--issue", "7", "--root", str(root)])
        assert result.returncode == 1
