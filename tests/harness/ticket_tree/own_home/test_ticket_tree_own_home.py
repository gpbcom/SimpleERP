from __future__ import annotations

# Standard library imports
import json
from pathlib import Path

# First-party imports
from tests.harness.ticket_tree.helpers import (
    OTHER,
    TICKET,
    add_ticket,
    documents_problems,
    git,
    make_repo,
    run,
    state_path,
    worker_writes,
)

MANIFEST = "pyproject.toml"
BASE = '[project]\nname = "x"\n\n[project.entry-points."tools"]\nnone = "a:None"\n\n[tool.x]\ny = 1\n'
SHARED_BRANCH = "feature/tickets"


def with_entry(name: str, text: str = BASE) -> str:
    """Return the manifest with one more entry.

    Args:
        name (str): The entry.
        text (str): The manifest.

    Returns:
        str: The manifest with the entry.
    """
    return text.replace('none = "a:None"\n', f'none = "a:None"\n{name} = "a:{name}"\n')


def plan(main: Path, ticket: str, name: str) -> None:
    """Write a plan whose one task changes the manifest and a file of its own.

    Args:
        main (Path): The main checkout.
        ticket (str): The ticket.
        name (str): The name of its own file.
    """
    task = {
        "id": "K01",
        "title": "Add",
        "agent": "implementer",
        "depends_on": [],
        "files": [MANIFEST, f"src/{name}.py"],
    }
    (main / "docs" / "tickets" / ticket / "PLAN.md").write_text(
        f"# {ticket}: Plan\n\n```json\n{json.dumps([task])}\n```\n", encoding="utf-8"
    )


def a_repository(base: Path) -> Path:
    """Return a checkout with a remote, a manifest on ``develop`` and two planned tickets that both change it.

    Args:
        base (Path): The folder it is made in.

    Returns:
        Path: The main checkout.
    """
    main = make_repo(base)
    (main / MANIFEST).write_text(BASE, encoding="utf-8")
    git(main, "add", MANIFEST)
    git(main, "commit", "-q", "-m", "manifest")
    remote = base / "remote.git"
    git(base, "init", "-q", "--bare", "-b", "develop", str(remote))
    git(main, "remote", "add", "origin", str(remote))
    git(main, "push", "-q", "origin", "develop")
    add_ticket(main, OTHER)
    plan(main, TICKET, "jira")
    plan(main, OTHER, "linear")
    return main


def own_home(main: Path) -> Path:
    """Return the second ticket's own worktree.

    Args:
        main (Path): The main checkout.

    Returns:
        Path: The worktree, beside the main checkout.
    """
    return main.parent / f"{main.name}-tickets" / OTHER


def both_integrated(base: Path) -> Path:
    """Prepare both tickets and integrate a task of each that adds its entry at the same place.

    Args:
        base (Path): The folder the repository is made in.

    Returns:
        Path: The main checkout.
    """
    main = a_repository(base)
    for ticket, name in ((TICKET, "jira"), (OTHER, "linear")):
        prepared = run(main, "prepare", ticket=ticket)
        assert prepared.returncode == 0, prepared.stderr
        worker_writes(main, f"w-{name}", "K01", {MANIFEST: with_entry(name), f"src/{name}.py": "x = 1\n"}, ticket)
        integrated = run(main, "integrate", "--task", "K01", ticket=ticket)
        assert integrated.returncode == 0, integrated.stdout + integrated.stderr
    return main


class TestTicketTreeOwnHome:
    """Tests of the worktree of a ticket that shares a mergeable file with another one (TKT-16)."""

    def test_the_second_ticket_gets_its_own_worktree_and_the_first_keeps_the_main_checkout(
        self, tmp_path: Path
    ) -> None:
        """Check that the first ticket lives in the main checkout and the second in its own worktree.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = a_repository(tmp_path)
        first = json.loads(run(main, "prepare").stdout)
        second = json.loads(run(main, "prepare", ticket=OTHER).stdout)
        assert (first["home"], first["branch"]) == (str(main), SHARED_BRANCH)
        assert (second["home"], second["branch"]) == (str(own_home(main)), f"feature/{OTHER}")

    def test_its_folder_moves_there_and_a_link_stays_in_the_main_checkout(self, tmp_path: Path) -> None:
        """Check that the ticket's folder moves to its worktree and stays readable from the main checkout.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = a_repository(tmp_path)
        assert run(main, "prepare").returncode == 0
        assert run(main, "prepare", ticket=OTHER).returncode == 0
        link = main / "docs" / "tickets" / OTHER
        assert link.is_symlink()
        assert (link / "PLAN.md").is_file()
        assert not (own_home(main) / "docs" / "tickets" / OTHER).is_symlink()

    def test_a_ticket_that_shares_no_file_stays_in_the_main_checkout(self, tmp_path: Path) -> None:
        """Check that a ticket sharing no file lives in the main checkout.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = a_repository(tmp_path)
        (main / "docs" / "tickets" / OTHER / "PLAN.md").unlink()
        assert run(main, "prepare").returncode == 0
        assert json.loads(run(main, "prepare", ticket=OTHER).stdout)["home"] == str(main)

    def test_preparing_it_again_keeps_its_worktree_and_its_work(self, tmp_path: Path) -> None:
        """Check that a second ``prepare`` keeps the worktree and its work.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = both_integrated(tmp_path)
        assert json.loads(run(main, "prepare", ticket=OTHER).stdout)["home"] == str(own_home(main))
        assert (own_home(main) / MANIFEST).read_text(encoding="utf-8") == with_entry("linear")

    def test_neither_ticket_sees_the_line_of_the_other(self, tmp_path: Path) -> None:
        """Check that each home holds its own ticket's line only.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = both_integrated(tmp_path)
        assert (main / MANIFEST).read_text(encoding="utf-8") == with_entry("jira")
        assert (own_home(main) / MANIFEST).read_text(encoding="utf-8") == with_entry("linear")

    def test_the_second_ticket_s_commit_holds_both_lines_once_the_first_is_merged(self, tmp_path: Path) -> None:
        """Check that the second commit keeps the lines of both tickets, and that the link and the state are gone.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = both_integrated(tmp_path)
        assert documents_problems(main, "", "") == ""
        first = run(main, "finish", "--no-pull-request")
        assert first.returncode == 0, first.stderr
        git(main, "push", "-q", "origin", f"{SHARED_BRANCH}:develop")
        assert run(main, "changes", "--write", ticket=OTHER).returncode == 0
        second = run(main, "finish", "--no-pull-request", ticket=OTHER)
        assert second.returncode == 0, second.stderr
        manifest = git(main, "show", f"feature/{OTHER}:{MANIFEST}")
        assert 'jira = "a:jira"\nlinear = "a:linear"\n' in manifest
        assert git(main, "rev-list", "--count", f"origin/develop..feature/{OTHER}") == "1"
        assert not (main / "docs" / "tickets" / OTHER).exists()
        assert not state_path(main, OTHER).exists()

    def test_a_pull_request_left_behind_is_rebuilt_by_refresh(self, tmp_path: Path) -> None:
        """Check that a branch another merge left behind is rebuilt on ``develop`` with the lines of both.

        Args:
            tmp_path (Path): Pytest's temporary folder.
        """
        main = both_integrated(tmp_path)
        assert run(main, "changes", "--write", ticket=OTHER).returncode == 0
        second = run(main, "finish", "--no-pull-request", ticket=OTHER)
        assert second.returncode == 0, second.stderr
        assert documents_problems(main, "", "") == ""
        assert run(main, "finish", "--no-pull-request").returncode == 0
        git(main, "push", "-q", "origin", f"{SHARED_BRANCH}:develop")
        again = run(main, "refresh", ticket=OTHER)
        assert again.returncode == 0, again.stderr
        manifest = git(main, "show", f"origin/feature/{OTHER}:{MANIFEST}")
        assert 'jira = "a:jira"\nlinear = "a:linear"\n' in manifest
