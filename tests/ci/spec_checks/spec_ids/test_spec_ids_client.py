from __future__ import annotations

# Standard library imports
import logging
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_ci.spec_checks.spec_ids.models.exceptions import SESpecIdsFailed
from erp_ci.spec_checks.spec_ids.models.spec_id_citation import SpecIdCitation
from erp_ci.spec_checks.spec_ids.models.spec_id_file import SpecIdFile
from erp_ci.spec_checks.spec_ids.spec_ids_client import SpecIdsClient
from tests.harness.check_ticket.helpers import DECISION, USE_CASE, build_root, repo_root


class TestSpecIdsClient:
    NOTE = "docs/notes.md"

    def test_the_script_is_the_real_resolver_of_the_harness_and_the_root_is_resolved(self, tmp_path: Path) -> None:
        root = build_root(tmp_path)
        client = SpecIdsClient(root)
        assert client.script == repo_root() / ".claude" / "skills" / "ticket" / "scripts" / "spec_ids.py"
        assert client.script.is_file()
        assert client.root == root.resolve()

    def test_resolve_ids_returns_the_page_or_none_of_each_id(self, tmp_path: Path) -> None:
        client = SpecIdsClient(build_root(tmp_path))
        assert client.resolve_ids(["UC-F6-01", "UC-F9-99", "D438"]) == {
            "UC-F6-01": USE_CASE,
            "UC-F9-99": None,
            "D438": DECISION,
        }

    def test_resolve_ids_reads_the_fixture_not_the_repository(self, tmp_path: Path) -> None:
        root = tmp_path / "empty"
        (root / "docs" / "specs").mkdir(parents=True)
        assert SpecIdsClient(root).resolve_ids(["D438"]) == {"D438": None}

    def test_resolve_ids_of_no_id_is_empty(self, tmp_path: Path) -> None:
        assert SpecIdsClient(build_root(tmp_path)).resolve_ids([]) == {}

    def test_citations_returns_each_file_by_its_path(self, tmp_path: Path) -> None:
        root = build_root(tmp_path)
        (root / self.NOTE).write_text("See UC-F06-01 and D438.\n", encoding="utf-8")
        result = SpecIdsClient(root).citations([self.NOTE, USE_CASE])
        assert list(result) == [self.NOTE, USE_CASE]
        assert result[self.NOTE] == SpecIdFile(
            self.NOTE,
            None,
            [
                SpecIdCitation(1, 4, "UC-F06-01", "UC-F6-01", USE_CASE),
                SpecIdCitation(1, 18, "D438", "D438", DECISION),
            ],
        )
        assert result[USE_CASE].spec_id == "UC-F6-01"

    def test_citations_of_no_path_is_empty(self, tmp_path: Path) -> None:
        assert SpecIdsClient(build_root(tmp_path)).citations([]) == {}

    def test_a_harness_without_the_script_raises_after_an_error_log(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        client = SpecIdsClient(build_root(tmp_path), harness=tmp_path / "no-harness")
        with caplog.at_level(logging.ERROR), pytest.raises(SESpecIdsFailed):
            client.resolve_ids(["D438"])
        assert any(record.levelno == logging.ERROR for record in caplog.records)

    def test_a_failed_scan_raises_too(self, tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
        client = SpecIdsClient(build_root(tmp_path), harness=tmp_path / "no-harness")
        with caplog.at_level(logging.ERROR), pytest.raises(SESpecIdsFailed):
            client.citations([self.NOTE])
        assert any(record.levelno == logging.ERROR for record in caplog.records)

    def test_a_scan_of_a_missing_file_raises(self, tmp_path: Path) -> None:
        client = SpecIdsClient(build_root(tmp_path), harness=repo_root())
        with pytest.raises(SESpecIdsFailed):
            client.citations(["docs/missing.md"])
