"""``finish`` rebuilds the ticket's commit on top of ``origin/develop`` when ``develop`` moved, before its push, as its
usage always said (TKT-5, L-78)."""

from __future__ import annotations

from pathlib import Path

from tests.harness.ticket_tree.helpers import (
    OTHER,
    SHARED_BRANCH,
    TICKET_TITLE,
    add_ticket,
    documents_problems,
    git,
    make_repo,
    run,
    run_json,
    worker_writes,
)
from tests.harness.ticket_tree.refresh.helpers import develop_moves, with_uvx


def a_ticket_ready_to_finish(tmp_path: Path) -> Path:
    main = make_repo(tmp_path)
    git(tmp_path, "init", "-q", "--bare", "-b", "develop", str(tmp_path / "remote.git"))
    git(main, "remote", "add", "origin", str(tmp_path / "remote.git"))
    git(main, "push", "-q", "origin", "develop")
    add_ticket(main, OTHER)
    run_json(main, "prepare")
    assert run(main, "prepare", ticket=OTHER).returncode == 0
    worker_writes(main, "w1", "K01", {"src/new.txt": "the ticket's file\n"})
    run_json(main, "integrate", "--task", "K01")
    assert documents_problems(main, "In [`src/new.txt:1`](../../../src/new.txt#L1).", "") == ""
    (main / "theirs.txt").write_text("another ticket's new file\n", encoding="utf-8")
    return main


class TestTicketTreeFinishRebase:
    def test_finish_rebuilds_the_commit_on_the_develop_that_moved_then_pushes_it(self, tmp_path: Path) -> None:
        main = a_ticket_ready_to_finish(tmp_path)
        target = develop_moves(tmp_path, {"harness.txt": "fixed\n"})
        result = run(main, "finish", "--no-pull-request", env=with_uvx(tmp_path))
        assert result.returncode == 0, result.stderr
        head = git(main, "rev-parse", SHARED_BRANCH)
        assert git(main, "rev-parse", f"{head}^") == target
        assert git(main, "log", "-1", "--format=%s", head) == TICKET_TITLE
        assert git(main, "show", f"{head}:src/new.txt") == "the ticket's file"
        assert git(tmp_path / "remote.git", "rev-parse", SHARED_BRANCH) == head
        assert (main / "harness.txt").read_text(encoding="utf-8") == "fixed\n"
        assert (main / "theirs.txt").read_text(encoding="utf-8") == "another ticket's new file\n"
        assert (main / "docs" / "tickets" / OTHER / "TICKET.md").is_file()

    def test_finish_with_develop_unmoved_keeps_the_commit_on_its_base(self, tmp_path: Path) -> None:
        main = a_ticket_ready_to_finish(tmp_path)
        base = git(main, "rev-parse", "develop")
        result = run(main, "finish", "--no-pull-request", env=with_uvx(tmp_path))
        assert result.returncode == 0, result.stderr
        assert git(main, "rev-parse", f"{SHARED_BRANCH}^") == base
