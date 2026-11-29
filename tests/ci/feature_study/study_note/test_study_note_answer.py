from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.feature_study.study_note.helpers import ANSWER, CODE_PATH, REF, REPO, a_note, run_render


class TestStudyNoteAnswer:
    def test_the_answer_is_followed_by_a_link_to_what_meets_the_need(self, tmp_path: Path) -> None:
        result = run_render(tmp_path, a_note("already-met"), "answer")
        assert result.returncode == 0
        lines = result.stdout.strip().splitlines()
        assert lines[0] == ANSWER
        assert f"https://github.com/{REPO}/blob/{REF}/{CODE_PATH}" in lines[-1]

    @pytest.mark.parametrize("outcome", ["new-need", "unknown-area"])
    def test_any_other_outcome_has_no_answer(self, tmp_path: Path, outcome: str) -> None:
        result = run_render(tmp_path, a_note(outcome), "answer")
        assert result.returncode == 1
        assert result.stdout == ""
