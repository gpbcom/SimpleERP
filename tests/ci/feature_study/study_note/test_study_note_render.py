from __future__ import annotations

from pathlib import Path

from tests.ci.feature_study.study_note.helpers import CODE_PATH, REF, REPO, SPEC_ID, SPEC_PATH, a_note, run_render

HEADINGS = ["## Study note", "**Request:** #42", "### Specs read", "### Code read", "### Summary", "### Outcome"]


class TestStudyNoteRender:
    def test_the_note_opens_with_its_marker(self, tmp_path: Path) -> None:
        result = run_render(tmp_path, a_note("new-need"), "render")
        assert result.returncode == 0
        assert result.stdout.splitlines()[0] == "<!-- study-note -->"

    def test_the_parts_come_in_order(self, tmp_path: Path) -> None:
        text = run_render(tmp_path, a_note("new-need"), "render").stdout
        positions = [text.index(heading) for heading in HEADINGS]
        assert positions == sorted(positions)

    def test_a_page_is_a_link_with_its_id_as_text(self, tmp_path: Path) -> None:
        text = run_render(tmp_path, a_note("new-need"), "render").stdout
        assert f"[{SPEC_ID}](https://github.com/{REPO}/blob/{REF}/{SPEC_PATH})" in text

    def test_a_page_without_an_id_is_still_a_link(self, tmp_path: Path) -> None:
        note = a_note("new-need")
        note["specs_read"] = [{"path": SPEC_PATH}]
        text = run_render(tmp_path, note, "render").stdout
        assert f"https://github.com/{REPO}/blob/{REF}/{SPEC_PATH})" in text

    def test_a_code_file_is_a_link(self, tmp_path: Path) -> None:
        text = run_render(tmp_path, a_note("new-need"), "render").stdout
        assert f"https://github.com/{REPO}/blob/{REF}/{CODE_PATH}" in text

    def test_the_summary_and_the_outcome_are_written(self, tmp_path: Path) -> None:
        text = run_render(tmp_path, a_note("already-met"), "render").stdout
        assert "The area is covered by the page and the demo plugin." in text
        assert "already-met" in text[text.index("### Outcome") :]

    def test_an_unknown_area_note_prints_nothing_and_exits_one(self, tmp_path: Path) -> None:
        result = run_render(tmp_path, a_note("unknown-area"), "render")
        assert result.returncode == 1
        assert result.stdout == ""
