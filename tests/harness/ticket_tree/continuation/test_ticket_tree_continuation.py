"""A task taken again continues from the work its earlier attempt left (TKT-11, L-62).

On T1.46 (2026-12-04) a fixer that owned the files of ten tasks worked for hours, then ended without its result, out of
context. Its work stayed in its worktree only: the next attempt started again from the ticket's integrated work, redid
the same work and ran out again. ``ticket_tree.py start --task <id>`` now carries the earlier attempt's work into the
new worker, and the new worker's hand-off replaces the pending one, so that ``integrate`` applies it once.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

from pydantic import JsonValue

from tests.harness.ticket_tree.helpers import (
    INTEGRATED_KEY,
    TICKET,
    add_worktree,
    git,
    make_repo,
    run,
    run_json,
    worker_writes,
)

CONTINUED_KEY = "continued"
FIXER = "FIX-K01+K02"
FIXER_SLUG = "FIX-K01_K02"


def state(main: Path) -> Path:
    return main / ".git" / "erp" / TICKET


def write(worker: Path, files: Dict[str, str]) -> None:
    for relative, text in files.items():
        path = worker / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def started(worker: Path, task: str) -> Dict[str, JsonValue]:
    result = run(worker, "start", "--task", task)
    assert result.returncode == 0, result.stderr
    printed: Dict[str, JsonValue] = json.loads(result.stdout)
    return printed


def continued_of(printed: Dict[str, JsonValue]) -> Dict[str, JsonValue]:
    continued = printed.get(CONTINUED_KEY)
    assert isinstance(continued, dict), printed
    return continued


class TestTicketTreeContinuation:
    def test_a_first_attempt_continues_nothing_and_records_its_task(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        worker = add_worktree(main, "w1")
        printed = started(worker, "K01")
        assert CONTINUED_KEY not in printed
        task_marker = Path(git(worker, "rev-parse", "--absolute-git-dir")) / "erp-task"
        assert task_marker.read_text(encoding="utf-8").strip() == "K01"

    def test_a_retry_carries_the_last_hand_off_and_the_work_done_after_it(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        first = add_worktree(main, "w1")
        started(first, FIXER)
        write(first, {"a.txt": "a\nB\nc\n"})
        assert run(first, "handoff", "--task", FIXER).returncode == 0
        write(first, {"src/late.py": "late = 1\n"})
        second = add_worktree(main, "w2")
        continued = continued_of(started(second, FIXER))
        assert continued["applied"] is True
        assert continued["files"] == ["a.txt", "src/late.py"]
        assert continued["previous_worktree"] == str(first.resolve())
        assert (second / "a.txt").read_text(encoding="utf-8") == "a\nB\nc\n"
        assert (second / "src" / "late.py").read_text(encoding="utf-8") == "late = 1\n"
        assert not first.exists()

    def test_a_worker_that_never_handed_off_is_continued_from_its_worktree(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        first = add_worktree(main, "w1")
        started(first, "K01")
        write(first, {"src/only_here.py": "x = 1\n"})
        second = add_worktree(main, "w2")
        continued = continued_of(started(second, "K01"))
        assert continued["applied"] is True
        assert (second / "src" / "only_here.py").read_text(encoding="utf-8") == "x = 1\n"

    def test_the_continued_hand_off_replaces_the_pending_one_and_is_integrated_once(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        first = add_worktree(main, "w1")
        started(first, FIXER)
        write(first, {"a.txt": "a\nb\nc\nd\n", "src/new.py": "x = 1\n"})
        assert run(first, "handoff", "--task", FIXER).returncode == 0
        second = add_worktree(main, "w2")
        continued_of(started(second, FIXER))
        write(second, {"src/new.py": "x = 1\ny = 2\n"})
        assert run(second, "handoff", "--task", FIXER).returncode == 0
        assert sorted(path.name for path in (state(main) / "pending").iterdir()) == [
            f"{FIXER_SLUG}.json",
            f"{FIXER_SLUG}.patch",
        ]
        result = run_json(main, "integrate", "--task", FIXER)
        assert result[INTEGRATED_KEY] == [FIXER]
        assert (main / "a.txt").read_text(encoding="utf-8") == "a\nb\nc\nd\n"
        assert (main / "src" / "new.py").read_text(encoding="utf-8") == "x = 1\ny = 2\n"
        assert not second.exists()

    def test_an_integrated_task_taken_again_starts_from_the_ticket_s_work_only(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        worker_writes(main, "w1", FIXER, {"src/new.py": "x = 1\n"})
        run_json(main, "integrate", "--task", FIXER)
        again = add_worktree(main, "w2")
        printed = started(again, FIXER)
        assert CONTINUED_KEY not in printed
        assert (again / "src" / "new.py").read_text(encoding="utf-8") == "x = 1\n"

    def test_a_hand_off_that_no_longer_applies_is_kept_for_the_worker_to_read(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        first = add_worktree(main, "w1")
        started(first, "K02")
        write(first, {"a.txt": "a\nmine\nc\n"})
        assert run(first, "handoff", "--task", "K02").returncode == 0
        worker_writes(main, "w0", "K01", {"a.txt": "a\ntheirs\nc\n"})
        run_json(main, "integrate", "--task", "K01")
        second = add_worktree(main, "w2")
        continued = continued_of(started(second, "K02"))
        assert continued["applied"] is False
        copy = Path(str(continued["patch"]))
        assert copy.is_file()
        assert "+mine" in copy.read_text(encoding="utf-8")
        assert (second / "a.txt").read_text(encoding="utf-8") == "a\ntheirs\nc\n"
        assert first.exists()

    def test_start_without_a_task_continues_nothing(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        worker_writes(main, "w1", "K01", {"src/new.py": "x = 1\n"})
        second = add_worktree(main, "w2")
        printed = run_json(second, "start")
        assert CONTINUED_KEY not in printed
        assert not (second / "src" / "new.py").exists()
