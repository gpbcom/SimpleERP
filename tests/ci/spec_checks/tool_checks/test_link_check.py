from __future__ import annotations

# Standard library imports
from pathlib import Path

# First-party imports
from tests.ci.spec_checks.tool_checks.helpers import FEATURE, checks_of

PAGE = FEATURE + "notes.md"


class TestLinkCheck:
    def test_a_missing_file_is_listed_with_its_target(self, tmp_path: Path) -> None:
        found = checks_of(tmp_path, {PAGE: "# Notes\n\nSee [it](gone/missing.md).\n"})
        assert [(f["page"], f["line"]) for f in found["links"]] == [(PAGE, 3)]
        assert "gone/missing.md" in str(found["links"][0]["message"])

    def test_a_missing_anchor_is_listed_with_its_target(self, tmp_path: Path) -> None:
        found = checks_of(tmp_path, {PAGE: "# Notes\n\nSee [it](br-f25-01-sample-rule.md#nowhere).\n"})
        assert len(found["links"]) == 1
        assert "br-f25-01-sample-rule.md#nowhere" in str(found["links"][0]["message"])

    def test_a_heading_anchor_and_an_html_anchor_resolve(self, tmp_path: Path) -> None:
        target = FEATURE + "target.md"
        text = '# Target\n\n## The Why, and more\n\n<a id="custom"></a>\n'
        body = "# Notes\n\n[a](target.md#the-why-and-more) [b](target.md#custom) [c](#notes) [d](target.md)\n"
        found = checks_of(tmp_path, {PAGE: body, target: text})
        assert found["links"] == []

    def test_an_external_link_is_ignored(self, tmp_path: Path) -> None:
        body = "# Notes\n\n[a](https://example.invalid/x) [b](http://example.invalid) [c](mailto:a@b.invalid)\n"
        assert checks_of(tmp_path, {PAGE: body})["links"] == []

    def test_a_link_to_an_existing_page_passes(self, tmp_path: Path) -> None:
        assert checks_of(tmp_path, {PAGE: "# Notes\n\n[rule](br-f25-01-sample-rule.md)\n"})["links"] == []
