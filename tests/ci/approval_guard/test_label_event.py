from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.approval_guard.helpers import (
    AGENTS,
    BACKLOG,
    CARD,
    GITHUB_TOKEN,
    INTAKE,
    LABEL,
    READY,
    label_event,
    run_guard,
    world,
)


class TestLabelEvent:
    @pytest.mark.parametrize("login", [AGENTS, INTAKE])
    def test_an_app_that_removes_the_label_has_it_put_back_and_reported(self, tmp_path: Path, login: str) -> None:
        after = run_guard(tmp_path, world(labelled=False), "issues", label_event("unlabeled", login))
        assert after.result.returncode == 0, after.output()
        assert after.labels(12) == [LABEL]
        puts = after.label_puts()
        assert len(puts) == 1
        assert after.token(puts[0]) == GITHUB_TOKEN
        assert len(after.comments()) == 1
        assert login in after.comments()[0]
        assert LABEL in after.comments()[0]

    @pytest.mark.parametrize("login", ["writer", "outsider"])
    def test_a_write_collaborator_or_a_stranger_is_reverted(self, tmp_path: Path, login: str) -> None:
        after = run_guard(tmp_path, world(labelled=False), "issues", label_event("unlabeled", login))
        assert after.result.returncode == 0, after.output()
        assert after.labels(12) == [LABEL]
        assert login in after.comments()[0]

    @pytest.mark.parametrize("login", ["maintainer-user", "admin-user"])
    def test_a_maintainer_may_remove_the_label(self, tmp_path: Path, login: str) -> None:
        after = run_guard(tmp_path, world(labelled=False), "issues", label_event("unlabeled", login))
        assert after.result.returncode == 0, after.output()
        assert len(after.permission_calls()) == 1
        assert after.writes() == []
        assert after.labels(12) == []

    def test_removing_another_label_makes_no_gh_call(self, tmp_path: Path) -> None:
        event = label_event("unlabeled", AGENTS, label="bug")
        after = run_guard(tmp_path, world(labelled=False), "issues", event)
        assert after.result.returncode == 0, after.output()
        assert after.calls == []

    def test_a_removal_whose_card_was_moved_meanwhile_moves_it_back(self, tmp_path: Path) -> None:
        after = run_guard(tmp_path, world(status=READY, labelled=False), "issues", label_event("unlabeled", AGENTS))
        assert after.result.returncode == 0, after.output()
        assert after.labels(12) == [LABEL]
        assert after.status(CARD) == BACKLOG
        assert len(after.moves()) == 1

    def test_adding_the_label_to_a_card_in_ready_moves_it_to_backlog_and_reports_it(self, tmp_path: Path) -> None:
        after = run_guard(tmp_path, world(status=READY), "issues", label_event("labeled", AGENTS))
        assert after.result.returncode == 0, after.output()
        assert after.status(CARD) == BACKLOG
        assert len(after.comments()) == 1
        assert AGENTS in after.comments()[0]

    @pytest.mark.parametrize("login", [AGENTS, INTAKE])
    def test_a_bot_gets_no_permission_call(self, tmp_path: Path, login: str) -> None:
        after = run_guard(tmp_path, world(labelled=False), "issues", label_event("unlabeled", login))
        assert after.permission_calls() == []

    def test_an_empty_project_token_still_puts_the_label_back_and_fails_naming_it(self, tmp_path: Path) -> None:
        after = run_guard(
            tmp_path,
            world(status=READY, labelled=False),
            "issues",
            label_event("unlabeled", AGENTS),
            env={"PROJECT_TOKEN": ""},
        )
        assert after.result.returncode == 1
        assert after.labels(12) == [LABEL]
        assert after.moves() == []
        assert "PROJECT_TOKEN" in after.output()

    def test_the_report_is_appended_to_the_step_summary(self, tmp_path: Path) -> None:
        summary = tmp_path / "summary.md"
        summary.write_text("Earlier step.\n", encoding="utf-8")
        event = label_event("unlabeled", AGENTS)
        after = run_guard(tmp_path, world(labelled=False), "issues", event, env={"GITHUB_STEP_SUMMARY": str(summary)})
        assert after.result.returncode == 0, after.output()
        text = summary.read_text(encoding="utf-8")
        assert text.startswith("Earlier step.\n")
        assert AGENTS in text
        assert LABEL in text
