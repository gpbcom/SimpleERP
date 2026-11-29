from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.draft_pull_request.helpers import (
    PLACEHOLDERS,
    REPO,
    SCREENSHOT,
    a_summary,
    a_verification,
    a_world,
    pull_request,
    run_draft,
)


class TestDraftPullRequestBody:
    def test_the_body_carries_the_issue_the_changes_and_the_acceptance_results(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world())
        assert after.result.returncode == 0, after.result.stderr
        body = after.body()
        assert "#314" in body
        assert "Accountants cannot get invoices out of the system." in body
        assert "Added the invoice export." in body
        assert "Wired the export to the queue." in body
        assert "An export lists every invoice." in body
        assert "An empty month exports nothing." in body
        assert "passed" in body

    def test_the_body_carries_the_full_verified_commit_the_known_limits_and_the_review(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world())
        body = after.body()
        assert len(after.sha) == 40
        assert after.sha in body
        assert "Exports over 10000 rows are cut." in body
        assert "Read the export service first, then its API route." in body

    def test_the_body_copies_each_check_verbatim(self, tmp_path: Path) -> None:
        body = run_draft(tmp_path, a_world()).body()
        for command, evidence in [
            ("uv run pytest tests -n 2", "reports/pytest.xml"),
            ("uv run ruff check backend", "reports/ruff.txt"),
        ]:
            line = next(line for line in body.splitlines() if command in line)
            assert evidence in line
            assert "0" in line

    def test_the_body_keeps_the_github_ci_apart_from_the_local_checks(self, tmp_path: Path) -> None:
        body = run_draft(tmp_path, a_world()).body()
        assert "GitHub CI" in body
        assert body.index("uv run pytest tests -n 2") != body.index("GitHub CI")

    def test_an_update_sends_the_same_body(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world((12, pull_request())))
        assert after.sha in after.body()
        assert "#314" in after.body()

    @pytest.mark.parametrize("field", ["title", "issue", "problem", "changes", "acceptance", "known_limits", "review"])
    def test_a_summary_missing_a_field_is_refused_and_the_field_named(self, tmp_path: Path, field: str) -> None:
        summary = {key: value for key, value in a_summary().items() if key != field}
        after = run_draft(tmp_path, a_world(), summary=summary)
        assert after.result.returncode == 1
        assert field in after.result.stderr
        assert not after.writes()

    @pytest.mark.parametrize(("field", "empty"), [("problem", ""), ("problem", "   "), ("changes", []), ("review", "")])
    def test_a_summary_field_left_empty_is_refused(self, tmp_path: Path, field: str, empty: JsonValue) -> None:
        after = run_draft(tmp_path, a_world(), summary=a_summary(**{field: empty}))
        assert after.result.returncode == 1
        assert field in after.result.stderr
        assert not after.writes()

    @pytest.mark.parametrize("exit_code", ["0", None, 1.5, True])
    def test_a_check_without_an_integer_exit_code_is_refused(self, tmp_path: Path, exit_code: JsonValue) -> None:
        checks: List[JsonValue] = [
            {"name": "tests", "command": "uv run pytest", "exit_code": exit_code, "evidence": "e"}
        ]
        after = run_draft(tmp_path, a_world(), verification=a_verification(checks=checks))
        assert after.result.returncode == 1
        assert "exit_code" in after.result.stderr
        assert not after.writes()

    def test_a_frontend_ticket_without_a_screenshot_is_refused(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world(), "--frontend")
        assert after.result.returncode == 1
        assert "screenshot" in after.result.stderr.lower()
        assert not after.writes()

    def test_a_frontend_ticket_links_its_screenshot_at_the_verified_commit(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world(), "--frontend", "--screenshot", SCREENSHOT)
        assert after.result.returncode == 0, after.result.stderr
        assert f"https://github.com/{REPO}/blob/{after.sha}/{SCREENSHOT}?raw=true" in after.body()

    @pytest.mark.parametrize(
        "path", ["docs/specs/02-functional/f99-x/images/missing.png", "README.md", "../outside.png"]
    )
    def test_a_screenshot_missing_or_outside_the_specifications_is_refused(self, tmp_path: Path, path: str) -> None:
        after = run_draft(tmp_path, a_world(), "--frontend", "--screenshot", path)
        assert after.result.returncode == 1
        assert path in after.result.stderr
        assert not after.writes()

    @pytest.mark.parametrize("missing", PLACEHOLDERS)
    def test_a_template_lacking_a_placeholder_is_refused_naming_it(self, tmp_path: Path, missing: str) -> None:
        template = "\n".join("{{" + name + "}}" for name in PLACEHOLDERS if name != missing)
        after = run_draft(tmp_path, a_world(), template=template)
        assert after.result.returncode == 1
        assert missing in after.result.stderr
        assert not after.writes()

    def test_a_template_with_every_placeholder_fills_each_one(self, tmp_path: Path) -> None:
        template = "\n".join("{{" + name + "}}" for name in PLACEHOLDERS)
        after = run_draft(tmp_path, a_world(), template=template)
        assert after.result.returncode == 0, after.result.stderr
        assert "{{" not in after.body()
        assert after.sha in after.body()

    def test_a_body_file_inside_the_checkout_is_refused_and_nothing_is_written(self, tmp_path: Path) -> None:
        inside = tmp_path / "checkout" / "body.md"
        after = run_draft(tmp_path, a_world(), body_file=inside)
        assert after.result.returncode == 1
        assert not inside.exists()
        assert not after.writes()

    def test_a_success_leaves_the_checkout_clean_and_its_head_unchanged(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world())
        assert after.result.returncode == 0, after.result.stderr
        assert after.status == ""
        assert after.head_after == after.sha
