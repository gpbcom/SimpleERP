from __future__ import annotations

# Standard library imports
from pathlib import Path

# First-party imports
from tests.ci.spec_checks.tool_checks.helpers import BR_PAGE, checks_of

D_PAGE = "docs/specs/06-decisions/technical/d444-another.md"


class TestTemplateCheck:
    def test_a_page_missing_a_section_is_listed(self, tmp_path: Path) -> None:
        found = checks_of(tmp_path, {BR_PAGE: "# BR-F25-01 Sample rule\n\n## Statement\n\nx\n\n## Examples\n\nx\n"})
        assert [f["page"] for f in found["templates"]] == [BR_PAGE]
        assert "Why" in str(found["templates"][0]["message"])

    def test_a_page_with_sections_out_of_order_is_listed(self, tmp_path: Path) -> None:
        body = "# BR-F25-01 Sample rule\n\n## Why\n\nx\n\n## Statement\n\nx\n\n## Examples\n\nx\n"
        found = checks_of(tmp_path, {BR_PAGE: body})
        assert [f["page"] for f in found["templates"]] == [BR_PAGE]

    def test_extra_sections_are_allowed(self, tmp_path: Path) -> None:
        body = "# BR-F25-01 Sample rule\n\n## Statement\n\n## Extra\n\n## Why\n\n## Examples\n"
        assert checks_of(tmp_path, {BR_PAGE: body})["templates"] == []

    def test_a_decision_page_is_checked_against_the_decision_template(self, tmp_path: Path) -> None:
        found = checks_of(tmp_path, {D_PAGE: "# D444 Another\n\n## Context\n\n## Choice\n"})
        assert [f["page"] for f in found["templates"]] == [D_PAGE]
        assert "Related" in str(found["templates"][0]["message"])

    def test_a_page_without_an_id_in_its_name_is_not_checked(self, tmp_path: Path) -> None:
        assert checks_of(tmp_path, {"docs/specs/02-functional/f25/readme.md": "# Plain\n"})["templates"] == []
