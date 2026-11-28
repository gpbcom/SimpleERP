from __future__ import annotations

from pathlib import Path
from typing import Dict

import pytest
from pydantic import JsonValue

from tests.ci.approval_guard.helpers import (
    AGENTS,
    BACKLOG,
    CARD,
    INTAKE,
    PROJECT_TOKEN,
    READY,
    add_issue,
    run_guard,
    status_event,
    world,
)


class TestStatusEvent:
    @pytest.mark.parametrize("login", [AGENTS, INTAKE, "writer", "outsider"])
    def test_a_labelled_card_moved_to_ready_goes_back_to_backlog(self, tmp_path: Path, login: str) -> None:
        after = run_guard(tmp_path, world(), "repository_dispatch", status_event(login))
        assert after.result.returncode == 0, after.output()
        assert after.status(CARD) == BACKLOG
        moves = after.moves()
        assert len(moves) == 1
        assert after.token(moves[0]) == PROJECT_TOKEN
        assert len(after.comments()) == 1
        assert login in after.comments()[0]

    def test_a_maintainer_move_is_reverted_too_because_backlog_is_the_only_status(self, tmp_path: Path) -> None:
        after = run_guard(tmp_path, world(), "repository_dispatch", status_event("maintainer-user"))
        assert after.result.returncode == 0, after.output()
        assert after.status(CARD) == BACKLOG
        assert len(after.moves()) == 1

    def test_once_the_label_is_removed_a_move_to_ready_is_left_alone(self, tmp_path: Path) -> None:
        after = run_guard(tmp_path, world(labelled=False), "repository_dispatch", status_event("maintainer-user"))
        assert after.result.returncode == 0, after.output()
        assert after.status(CARD) == READY
        assert after.writes() == []

    @pytest.mark.parametrize(
        ("board", "node_id", "content_type"),
        [
            (world(status=BACKLOG), CARD, "Issue"),
            (world(project="PVT_2"), CARD, "Issue"),
            (world(repo="gpbcom/Another"), CARD, "Issue"),
            (world(number=None), CARD, "DraftIssue"),
            (world(), "PVTI_GONE", "Issue"),
        ],
        ids=["already in backlog", "another project", "another repository", "a draft issue", "a deleted card"],
    )
    def test_cards_outside_the_guard_are_left_alone(
        self, tmp_path: Path, board: Dict[str, JsonValue], node_id: str, content_type: str
    ) -> None:
        event = status_event(AGENTS, node_id=node_id, content_type=content_type)
        after = run_guard(tmp_path, board, "repository_dispatch", event)
        assert after.result.returncode == 0, after.output()
        assert after.writes() == []

    @pytest.mark.parametrize("event_name", ["schedule", "workflow_dispatch"])
    def test_the_sweep_moves_back_only_labelled_cards_outside_backlog(self, tmp_path: Path, event_name: str) -> None:
        board = world(status=READY)
        resting = add_issue(board, 13, BACKLOG)
        free = add_issue(board, 14, READY, labelled=False)
        after = run_guard(tmp_path, board, event_name, {})
        assert after.result.returncode == 0, after.output()
        assert after.status(CARD) == BACKLOG
        assert after.status(resting) == BACKLOG
        assert after.status(free) == READY
        assert len(after.moves()) == 1

    def test_running_the_sweep_again_writes_nothing(self, tmp_path: Path) -> None:
        first = run_guard(tmp_path, world(), "schedule", {})
        assert len(first.moves()) == 1
        second = run_guard(tmp_path, first.world, "schedule", {})
        assert second.result.returncode == 0, second.output()
        assert second.writes() == []

    @pytest.mark.parametrize("event_name", ["repository_dispatch", "schedule"])
    def test_an_empty_project_token_fails_and_moves_nothing(self, tmp_path: Path, event_name: str) -> None:
        event = status_event(AGENTS) if event_name == "repository_dispatch" else {}
        after = run_guard(tmp_path, world(), event_name, event, env={"PROJECT_TOKEN": ""})
        assert after.result.returncode == 1
        assert after.status(CARD) == READY
        assert after.moves() == []
        assert "PROJECT_TOKEN" in after.output()
