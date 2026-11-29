from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.feature_study.study_note.helpers import a_note, run_script, write_note


class TestStudyNoteOutcome:
    @pytest.mark.parametrize("outcome", ["new-need", "already-met", "unknown-area"])
    def test_the_outcome_is_printed_alone_on_one_line(self, tmp_path: Path, outcome: str) -> None:
        path = write_note(tmp_path, a_note(outcome))
        result = run_script(["outcome", "--note", str(path)])
        assert result.returncode == 0
        assert result.stdout == f"{outcome}\n"
