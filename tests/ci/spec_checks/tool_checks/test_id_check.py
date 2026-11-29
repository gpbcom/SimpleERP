from __future__ import annotations

# Standard library imports
from pathlib import Path

# First-party imports
from tests.ci.spec_checks.tool_checks.helpers import BR_BODY, BR_PAGE, FEATURE, checks_of


class TestIdCheck:
    def test_a_clean_change_passes_every_check(self, tmp_path: Path) -> None:
        found = checks_of(tmp_path, {BR_PAGE: BR_BODY + "\nSee D443 and BR-F25-01.\n"})
        assert found == {"ids": [], "links": [], "templates": []}

    def test_an_unknown_id_is_listed_with_its_line(self, tmp_path: Path) -> None:
        page = FEATURE + "notes.md"
        found = checks_of(tmp_path, {page: "# Notes\n\nSee UC-F25-99 here.\n"})
        assert [(f["page"], f["line"]) for f in found["ids"]] == [(page, 3)]
        assert "UC-F25-99" in str(found["ids"][0]["message"])

    def test_an_id_of_a_page_that_exists_resolves(self, tmp_path: Path) -> None:
        found = checks_of(tmp_path, {FEATURE + "notes.md": "# Notes\n\nSee D443.\n"})
        assert found["ids"] == []

    def test_an_unchanged_broken_page_is_not_checked(self, tmp_path: Path) -> None:
        old = FEATURE + "old.md"
        found = checks_of(tmp_path, {FEATURE + "new.md": "# New\n"}, {old: "# Old\n\nUC-F25-99 [x](missing.md)\n"})
        assert found == {"ids": [], "links": [], "templates": []}
