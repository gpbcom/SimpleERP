"""``refresh`` rebuilds a published ticket's commit on top of ``origin/develop`` and pushes it with a lease, keeping
every running ticket's uncommitted work (TKT-5, TKT-23, TKT-25, L-78).

T1.28's commit sat on ``feature/tickets`` while #1075 rewrote the generated graphs on ``develop``: the pull request
conflicted on four graph files, and nothing in the harness could rebuild the branch.
"""

from __future__ import annotations

from pathlib import Path

from tests.harness.ticket_tree.helpers import SHARED_BRANCH, git, run
from tests.harness.ticket_tree.refresh.helpers import (
    AUTHOR,
    BASE_CODE,
    GRAPH,
    MINE,
    NOTES,
    PROJECT_GRAPH,
    REPORT,
    checkout_state,
    develop_moves,
    other_tickets_work,
    published,
    with_uvx,
)
from tests.harness.tidy_staged.helpers import graph_problems

TICKET_GRAPHS = {
    GRAPH: "<svg>the ticket's graph</svg>\n",
    REPORT: "# the ticket's report\n",
    PROJECT_GRAPH: "<svg>the ticket's service graph</svg>\n",
}
DEVELOP_GRAPHS = {
    GRAPH: "<svg>develop's graph</svg>\n",
    REPORT: "# develop's report\n",
    PROJECT_GRAPH: "<svg>develop's service graph</svg>\n",
}


class TestTicketTreeRefresh:
    def test_the_ticket_s_commit_is_rebuilt_on_develop_with_its_graph_redrawn_and_the_other_work_kept(
        self, tmp_path: Path
    ) -> None:
        main, remote = published(tmp_path, {MINE: "MINE = 1\n", **TICKET_GRAPHS})
        message = git(main, "log", "-1", "--format=%B", SHARED_BRANCH)
        target = develop_moves(tmp_path, {BASE_CODE: "BASE = 2\n", "harness.txt": "fixed\n", **DEVELOP_GRAPHS})
        work = other_tickets_work(main)
        (main / GRAPH).write_text("<svg>the shared checkout's graph</svg>\n", encoding="utf-8")
        (main / PROJECT_GRAPH).write_text("<svg>the shared checkout's service graph</svg>\n", encoding="utf-8")
        result = run(main, "refresh", env=with_uvx(tmp_path))
        assert result.returncode == 0, result.stderr
        head = git(main, "rev-parse", SHARED_BRANCH)
        assert git(main, "rev-parse", f"{head}^") == target
        assert git(main, "log", "-1", "--format=%B", head) == message
        assert git(main, "log", "-1", "--format=%an <%ae>", head) == AUTHOR
        assert git(main, "show", f"{head}:{MINE}") == "MINE = 1"
        assert git(main, "show", f"{head}:{BASE_CODE}") == "BASE = 2"
        assert git(remote, "rev-parse", SHARED_BRANCH) == head
        result_tree = tmp_path / "result"
        git(tmp_path, "clone", "-q", "-b", SHARED_BRANCH, str(remote), str(result_tree))
        assert graph_problems(result_tree, "backend") == []
        assert graph_problems(result_tree, "backend/svc") == []
        assert git(main, "branch", "--show-current") == SHARED_BRANCH
        for name, text in work.items():
            assert (main / name).read_text(encoding="utf-8") == text
        assert (main / "harness.txt").read_text(encoding="utf-8") == "fixed\n"
        assert (main / BASE_CODE).read_text(encoding="utf-8") == "BASE = 2\n"
        for graph in (GRAPH, PROJECT_GRAPH):
            assert (main / graph).read_text(encoding="utf-8").strip() == git(main, "show", f"{head}:{graph}")
        status = git(main, "status", "--porcelain").splitlines()
        assert sorted(line.strip() for line in status) == ["?? theirs.txt", "M a.txt"]
        assert len(git(main, "worktree", "list").splitlines()) == 1

    def test_a_real_conflict_names_the_file_and_changes_nothing(self, tmp_path: Path) -> None:
        main, remote = published(tmp_path, {NOTES: "ONE\ntwo\nthree\n"})
        develop_moves(tmp_path, {NOTES: "uno\ntwo\nthree\n"})
        other_tickets_work(main)
        before = checkout_state(main)
        pushed = git(remote, "rev-parse", SHARED_BRANCH)
        result = run(main, "refresh", env=with_uvx(tmp_path))
        assert result.returncode == 1
        assert NOTES in result.stderr
        assert checkout_state(main) == before
        assert git(remote, "rev-parse", SHARED_BRANCH) == pushed

    def test_a_running_ticket_s_change_that_conflicts_with_develop_changes_nothing(self, tmp_path: Path) -> None:
        main, remote = published(tmp_path, {MINE: "MINE = 1\n"})
        develop_moves(tmp_path, {NOTES: "uno\ntwo\nthree\n"})
        (main / NOTES).write_text("one, by another ticket\ntwo\nthree\n", encoding="utf-8")
        before = checkout_state(main)
        pushed = git(remote, "rev-parse", SHARED_BRANCH)
        result = run(main, "refresh", env=with_uvx(tmp_path))
        assert result.returncode == 1
        assert NOTES in result.stderr
        assert checkout_state(main) == before
        assert git(remote, "rev-parse", SHARED_BRANCH) == pushed

    def test_run_again_changes_nothing(self, tmp_path: Path) -> None:
        main, remote = published(tmp_path, {MINE: "MINE = 1\n"})
        develop_moves(tmp_path, {"harness.txt": "fixed\n"})
        other_tickets_work(main)
        assert run(main, "refresh", env=with_uvx(tmp_path)).returncode == 0
        before = checkout_state(main)
        pushed = git(remote, "rev-parse", SHARED_BRANCH)
        again = run(main, "refresh", env=with_uvx(tmp_path))
        assert again.returncode == 0, again.stderr
        assert '"refreshed": false' in again.stdout
        assert checkout_state(main) == before
        assert git(remote, "rev-parse", SHARED_BRANCH) == pushed

    def test_a_ticket_without_a_commit_of_its_own_is_refused(self, tmp_path: Path) -> None:
        main, _ = published(tmp_path, {MINE: "MINE = 1\n"})
        develop_moves(tmp_path, {"harness.txt": "fixed\n"})
        before = checkout_state(main)
        result = run(main, "refresh", ticket="T9.02", env=with_uvx(tmp_path))
        assert result.returncode == 1
        assert "T9.02" in result.stderr
        assert checkout_state(main) == before
