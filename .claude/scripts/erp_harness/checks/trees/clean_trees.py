from __future__ import annotations

# Standard library imports
import os
import re
import shutil
import tempfile
import time
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional, Tuple

# First-party imports
from erp_harness.checks.check_commands import CheckCommands
from erp_harness.checks.check_repository import CheckRepository
from erp_harness.checks.models.exceptions import SECleanTreeError


class CleanTrees:
    """The clean worktrees the checks run in, each holding ``HEAD`` with one ticket's own changes only (TKT-6, TKT-27).

    Attributes:
        TREE_PREFIX (str): The start of the name of every clean tree, followed by the id of the process that made it.
        CHECKS_FOLDER_SUFFIX (str): The end of the name of the folder, beside the main checkout, that holds the trees.
        UNNAMED_TREE_STALE_S (int): How long a tree whose name carries no process id may stay untouched.
        PYTEST_SUFFIX (str): The end of the name of the folder, beside a tree, where pytest keeps its files.
        GIT_WITHOUT_LFS (Tuple[str, ...]): git with its LFS filter turned off.
        runner (CheckCommands): Runs git.
        repository (CheckRepository): Finds the main checkout.
        logger (Logger): Logger instance.

    Notes:
        - The trees are made on disk, in one folder beside the main checkout (``.<repository>-erp-checks``), never in
          ``/tmp``: ``/tmp`` is a tmpfs with a quota per user, which a few trees and their pytest files filled
          (2026-11-28).
        - A tree is named after the process that made it, so that a later run can tell a tree still in use from one a
          killed run left behind, and remove the latter (TKT-27).
        - Files stored in Git LFS are checked out as their pointers: no check reads an image.
    """

    TREE_PREFIX: ClassVar[str] = "erp-checks-"
    CHECKS_FOLDER_SUFFIX: ClassVar[str] = "-erp-checks"
    UNNAMED_TREE_STALE_S: ClassVar[int] = 3600
    PYTEST_SUFFIX: ClassVar[str] = "-pytest"
    GIT_WITHOUT_LFS: ClassVar[Tuple[str, ...]] = (
        "git",
        "-c",
        "filter.lfs.smudge=",
        "-c",
        "filter.lfs.process=",
        "-c",
        "filter.lfs.required=false",
    )

    def __init__(
        self,
        runner: Optional[CheckCommands] = None,
        repository: Optional[CheckRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the clean trees.

        Args:
            runner (Optional[CheckCommands]): Runs git. Defaults to a new one.
            repository (Optional[CheckRepository]): Finds the main checkout. Defaults to one on ``runner``.
            logger (Optional[Logger]): Logger instance.
        """
        self.runner = runner if runner else CheckCommands()
        self.repository = repository if repository else CheckRepository(self.runner)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _root(self, root: Optional[Path]) -> Path:
        """Return the checkout given, or the repository of this package.

        Args:
            root (Optional[Path]): The checkout, if one is given.

        Returns:
            Path: The checkout.
        """
        return root if root is not None else self.repository.ROOT

    ############################
    # Publicly Exposed Methods #
    ############################

    def checks_folder(self, root: Optional[Path] = None) -> Path:
        """Return the folder on disk where the checks make their clean trees, beside the main checkout, made if needed.

        Args:
            root (Optional[Path]): A checkout of the repository, ``ROOT`` by default.

        Returns:
            Path: ``<parent>/.<repository>-erp-checks/``.

        Notes:
            - One folder per repository, shared by its linked worktrees, and never in ``/tmp``, a tmpfs whose quota per
              user the trees and their pytest files filled (TKT-27).
            - A folder inside git's common directory (``.git/erp/checks/``) takes a worktree, but every folder under
              ``.git`` is inside a git directory for git: pytest's temporary folders, which sit beside the tree, would
              resolve every git command a test runs outside a repository of its own to the main repository's
              ``.git``.
        """
        main = self.repository.main_checkout(self._root(root))
        folder = main.parent / f".{main.name}{self.CHECKS_FOLDER_SUFFIX}"
        folder.mkdir(parents=True, exist_ok=True)
        return folder

    def isolated_tree(self, changed: List[str], root: Optional[Path] = None, temp: Optional[Path] = None) -> Path:
        """Make a clean worktree of ``HEAD`` holding only the given changes of ``root``, and return its folder.

        Args:
            changed (List[str]): The changed files to copy into the tree.
            root (Optional[Path]): The checkout the changes are in, ``ROOT`` by default.
            temp (Optional[Path]): The folder to make the tree in, ``checks_folder`` by default.

        Returns:
            Path: The clean tree, which the caller removes with ``remove_tree``.

        Raises:
            SECleanTreeError: When git cannot make the worktree.

        Notes:
            - Every other ticket's uncommitted work stays out (L-22): each changed file is copied from ``root``, and a
              changed file that no longer exists there is deleted.
            - The Git LFS filter is turned off for the checkout, so the tree holds the LFS pointers, not the images:
              downloading the tens of thousands of mock-up images of ``docs/specs/`` took minutes for every check
              round (TKT-6).
            - **A tree that cannot be made or filled leaves nothing** (TKT-27).
            - Each copy gets a fresh modification time, never the source's (``copy2``): a tool that judges freshness by
              time (the mypy cache) must see the copy as new, never reuse what it built from an older version.
            - A failure is logged at ``INFO``: the caller reports it, and the stderr of the hooks stays their own.
        """
        where = self._root(root)
        folder = temp if temp is not None else self.checks_folder(where)
        tree = Path(tempfile.mkdtemp(prefix=f"{self.TREE_PREFIX}{os.getpid()}-", dir=folder))
        code, out = self.runner.run(
            [*self.GIT_WITHOUT_LFS, "worktree", "add", "--detach", "--force", str(tree), "HEAD"], cwd=where
        )
        if code != 0:
            self.remove_tree(tree, where)
            self.logger.info("git could not make the clean worktree %s.", tree.name)
            raise SECleanTreeError(f"Could not make the clean worktree for the checks: {out}")
        try:
            for name in changed:
                source, target = where / name, tree / name
                if source.is_file():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(source, target)
                elif target.is_file() or target.is_symlink():
                    target.unlink()
        except BaseException:
            self.logger.info("The clean worktree %s could not be filled.", tree.name)
            self.remove_tree(tree, where)
            raise
        self.logger.debug("Made the clean worktree %s with %d changed files.", tree.name, len(changed))
        return tree

    def pytest_temp(self, tree: Path) -> Path:
        """Return the folder beside a clean tree where pytest keeps its temporary files, removed with the tree.

        Args:
            tree (Path): The clean tree.

        Returns:
            Path: The folder, ``<tree>-pytest``.
        """
        return tree.with_name(tree.name + self.PYTEST_SUFFIX)

    def remove_tree(self, tree: Path, root: Optional[Path] = None) -> None:
        """Remove a worktree made by ``isolated_tree``, whatever its state, with pytest's temporary files beside it.

        Args:
            tree (Path): The clean tree.
            root (Optional[Path]): The checkout it was made from, ``ROOT`` by default.
        """
        where = self._root(root)
        self.runner.run(["git", "worktree", "remove", "--force", str(tree)], cwd=where)
        shutil.rmtree(tree, ignore_errors=True)
        shutil.rmtree(self.pytest_temp(tree), ignore_errors=True)
        self.runner.run(["git", "worktree", "prune"], cwd=where)
        self.logger.debug("Removed the clean worktree %s.", tree.name)

    def process_alive(self, pid: int) -> bool:
        """Tell whether a process with this id is running.

        Args:
            pid (int): The process id.

        Returns:
            bool: True when it runs, or when it exists and belongs to another user.
        """
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        return True

    def stale_tree(self, tree: Path) -> bool:
        """Tell whether a clean tree was left by a run that is gone.

        Args:
            tree (Path): The clean tree.

        Returns:
            bool: True when its process ended, or, for a tree whose name carries no process id, when it is old.
        """
        match = re.match(rf"{re.escape(self.TREE_PREFIX)}(\d+)-", tree.name)
        if match:
            return not self.process_alive(int(match.group(1)))
        return time.time() - tree.stat().st_mtime > self.UNNAMED_TREE_STALE_S

    def sweep_stale_trees(self, root: Optional[Path] = None, temp: Optional[Path] = None) -> List[Path]:
        """Remove the clean trees that killed runs of the checks left behind, and return them (TKT-27).

        Args:
            root (Optional[Path]): A checkout of the repository, ``ROOT`` by default.
            temp (Optional[Path]): The folder to look in, ``checks_folder`` by default.

        Returns:
            List[Path]: The trees removed.

        Notes:
            A run removes its own tree when it ends, but a run killed before that (a command timeout) cannot; the next
            run removes it, and prunes git's list of worktrees, before it makes its own. A tree still in use by a
            running process is kept.
        """
        where = self._root(root)
        folder = temp if temp is not None else self.checks_folder(where)
        trees = [
            tree
            for tree in sorted(folder.glob(f"{self.TREE_PREFIX}*"))
            if tree.is_dir() and not tree.name.endswith(self.PYTEST_SUFFIX)
        ]
        removed = [tree for tree in trees if self.stale_tree(tree)]
        orphans = [
            temp_folder
            for temp_folder in sorted(folder.glob(f"{self.TREE_PREFIX}*{self.PYTEST_SUFFIX}"))
            if not temp_folder.with_name(temp_folder.name.removesuffix(self.PYTEST_SUFFIX)).exists()
            and self.stale_tree(temp_folder)
        ]
        for orphan in orphans:
            shutil.rmtree(orphan, ignore_errors=True)
        for tree in removed:
            self.remove_tree(tree, where)
        self.runner.run(["git", "worktree", "prune"], cwd=where)
        if removed or orphans:
            self.logger.info("Removed %d stale clean trees and %d orphan pytest folders.", len(removed), len(orphans))
        return removed
