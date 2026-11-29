"""A file deleted or moved out of a folder leaves no empty folder in the clean tree (TKT-6)."""

from __future__ import annotations

# Standard library imports
import shutil
from pathlib import Path

# First-party imports
from erp_harness.checks.trees.clean_trees import CleanTrees
from tests.harness.checks.test_checks import TICKET, changed, git, two_tickets_at_work

OLD = ["backend/services/mine/pyproject.toml", "backend/services/mine/src/erp_mine/nested.py"]


def repository_with_a_moved_service(tmp_path: Path) -> Path:
    """Return a repository whose committed ``backend/services/mine`` is moved, uncommitted, to ``backend/mine``."""
    repo = two_tickets_at_work(tmp_path, ["backend/", f"docs/tickets/{TICKET}/"])
    for name in OLD:
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(f"content of {name}\n", encoding="utf-8")
        git(repo, "add", "-f", name)
    git(repo, "commit", "-m", "a service to move")
    (repo.parent / "trees").mkdir(exist_ok=True)
    shutil.move(str(repo / "backend/services/mine"), str(repo / "backend/mine"))
    return repo


class TestChecksEmptyFolders:
    def test_a_moved_folder_leaves_no_empty_folder_in_the_clean_tree(self, tmp_path: Path) -> None:
        repo = repository_with_a_moved_service(tmp_path)
        trees = CleanTrees()
        tree = trees.isolated_tree(changed(repo), repo, repo.parent / "trees")
        try:
            assert (tree / "backend/mine/pyproject.toml").is_file()
            assert not (tree / "backend/services/mine").exists()
            assert (tree / "backend").is_dir()
        finally:
            trees.remove_tree(tree, repo)

    def test_the_root_of_the_tree_stays_when_everything_is_deleted(self, tmp_path: Path) -> None:
        repo = repository_with_a_moved_service(tmp_path)
        trees = CleanTrees()
        tree = trees.isolated_tree(OLD, repo, repo.parent / "trees")
        try:
            assert tree.is_dir()
            assert not (tree / "backend/services").exists()
        finally:
            trees.remove_tree(tree, repo)
