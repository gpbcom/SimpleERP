from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.spec_pull_request.helpers import BRANCH, ISSUE, SPEC, TITLE, creations, push_branch, run_step


class TestSpecPullRequest:
    def test_a_branch_of_spec_files_opens_one_pull_request_to_develop(self, tmp_path: Path, clone: Path) -> None:
        push_branch(clone, BRANCH, SPEC)
        result, calls, _, _ = run_step(tmp_path, clone)
        assert result.returncode == 0, result.stderr
        (create,) = creations(calls)
        assert create[create.index("--base") + 1] == "develop"
        assert create[create.index("--head") + 1] == BRANCH
        assert create[create.index("--title") + 1] == f"Specs: {TITLE} (#{ISSUE})"

    def test_the_body_refers_to_the_feature_without_closing_it(self, tmp_path: Path, clone: Path) -> None:
        push_branch(clone, BRANCH, SPEC)
        _, _, body, _ = run_step(tmp_path, clone)
        assert f"Refs #{ISSUE}" in body
        assert f"<!-- erp:user-feature={ISSUE} -->" in body
        assert "only a maintainer merges" in body
        for keyword in ("closes", "fixes", "resolves"):
            assert keyword not in body.lower()

    def test_no_call_adds_a_label_or_merges(self, tmp_path: Path, clone: Path) -> None:
        push_branch(clone, BRANCH, SPEC)
        _, calls, _, _ = run_step(tmp_path, clone)
        assert calls
        for call in calls:
            assert "--label" not in call
            assert "automerge" not in " ".join(call)
            assert call[:2] not in (["pr", "merge"], ["pr", "review"])
            assert "merge" not in call

    def test_a_file_outside_the_specs_is_refused_and_listed(self, tmp_path: Path, clone: Path) -> None:
        push_branch(clone, BRANCH, {**SPEC, "backend/app.py": "x = 2\n"})
        result, calls, _, _ = run_step(tmp_path, clone)
        assert result.returncode == 1
        assert "backend/app.py" in result.stderr
        assert not creations(calls)

    def test_an_empty_branch_is_refused(self, tmp_path: Path, clone: Path) -> None:
        push_branch(clone, BRANCH, {})
        result, calls, _, _ = run_step(tmp_path, clone)
        assert result.returncode == 1
        assert result.stderr.strip()
        assert not creations(calls)

    @pytest.mark.parametrize("branch", ["feature/specs-43", "feature/other", "specs-42", "feature/specs-42-more"])
    def test_a_wrongly_named_branch_is_refused(self, tmp_path: Path, clone: Path, branch: str) -> None:
        push_branch(clone, branch, SPEC)
        result, calls, _, _ = run_step(tmp_path, clone, branch=branch)
        assert result.returncode == 1
        assert result.stderr.strip()
        assert not creations(calls)

    def test_an_open_pull_request_is_reused_on_a_rerun(self, tmp_path: Path, clone: Path) -> None:
        push_branch(clone, BRANCH, SPEC)
        existing = [{"number": 55, "url": "https://github.com/gpbcom/SimpleERP/pull/55"}]
        result, calls, _, output = run_step(tmp_path, clone, open_prs=existing)
        assert result.returncode == 0, result.stderr
        assert not creations(calls)
        assert "pull_request=55" in result.stdout
        assert "pull_request=55" in output

    def test_the_pull_request_number_is_printed_and_written_to_the_github_output(
        self, tmp_path: Path, clone: Path
    ) -> None:
        push_branch(clone, BRANCH, SPEC)
        result, _, _, output = run_step(tmp_path, clone)
        assert "pull_request=77" in result.stdout.splitlines()
        assert "pull_request=77" in output.splitlines()
