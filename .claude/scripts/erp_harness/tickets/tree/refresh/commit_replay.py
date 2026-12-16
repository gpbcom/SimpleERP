from __future__ import annotations

# Standard library imports
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_harness.checks.models.exceptions import SECleanTreeError
from erp_harness.checks.trees.clean_trees import CleanTrees
from erp_harness.layout.derived_files import DerivedFiles
from erp_harness.layout.paths.mergeable_files import MergeableFiles
from erp_harness.tickets.tree.finish.lock_rebuilder import LockRebuilder
from erp_harness.tickets.tree.git.git_trees import GitTrees
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.models.exceptions import SETicketTreeError


class CommitReplay:
    """The commits of the shared branch rebuilt one by one on top of another commit, on git trees only (TKT-5).

    Attributes:
        notes (List[str]): The notes for the person, in the order they arise: the command prints them on stderr.
        git (TicketGit): Runs git.
        trees (GitTrees): Reads the trees and stages the files rewritten.
        derived (DerivedFiles): The files written from the code, redrawn in a clean worktree.
        locks (LockRebuilder): Rebuilds a lock file in that worktree.
        clean_trees (CleanTrees): Makes the clean worktree beside the main checkout, and removes it.
        mergeable (MergeableFiles): Merges a list both the commit and the new base only added lines to (TKT-16).
        logger (Logger): Logger instance.

    Notes:
        - Each commit is merged onto the new base with ``git merge-tree --write-tree``, its parent as the merge base:
          the merge happens in git's object store, so no checkout, no index and no uncommitted file changes.
        - **A generated file that both the commit and the new base changed is never merged line by line**: a lock
          file, ``importers.yaml`` or a graph (``DerivedFiles.is_generated``) is taken from the new base, then written
          again from the merged files in a clean worktree beside the main checkout, always removed (TKT-27). Two
          versions of a graph each carry the digest of the sources they were drawn from, so their merge is always
          stale or a conflict (T1.28, PR #1076).
        - Each rebuilt commit keeps the message (title, body, sign-off and co-author lines) and the author of the
          commit it replaces; git's identity becomes its committer.
        - **A conflict on a list both sides only added lines to keeps the lines of both**, those of the new base first
          (``MergeableFiles``): two tickets that share such a file run at once, each in its own worktree (TKT-16).
        - A conflict on any other file stops the replay, naming the files: nothing but unreachable objects is written.
    """

    def __init__(
        self,
        notes: List[str],
        git: Optional[TicketGit] = None,
        trees: Optional[GitTrees] = None,
        derived: Optional[DerivedFiles] = None,
        locks: Optional[LockRebuilder] = None,
        clean_trees: Optional[CleanTrees] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the replay.

        Args:
            notes (List[str]): The notes for the person, shared with the other parts of the command.
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            trees (Optional[GitTrees]): Reads the trees. Defaults to new ones on ``git``.
            derived (Optional[DerivedFiles]): The files written from the code. Defaults to new ones.
            locks (Optional[LockRebuilder]): Rebuilds the lock files. Defaults to a new one.
            clean_trees (Optional[CleanTrees]): Makes the clean worktree. Defaults to new ones.
            logger (Optional[Logger]): Logger instance.
        """
        self.notes = notes
        self.git = git if git else TicketGit()
        self.trees = trees if trees else GitTrees(self.git)
        self.derived = derived if derived else DerivedFiles()
        self.locks = locks if locks else LockRebuilder(notes, git=self.git, trees=self.trees)
        self.clean_trees = clean_trees if clean_trees else CleanTrees()
        self.mergeable = MergeableFiles()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _parent(self, home: Path, commit: str) -> str:
        """Return the one parent of a commit.

        Args:
            home (Path): A checkout of the repository.
            commit (str): The commit.

        Returns:
            str: Its parent.

        Raises:
            SETicketTreeError: When the commit is a merge or has no parent: only a ticket's own commit is replayed.
        """
        parts = self.git.command(home, "rev-list", "--parents", "-n", "1", commit)[1].split()
        if len(parts) != 2:
            self.logger.error("Refused the replay of %s: it has %d parents.", commit[:12], len(parts) - 1)
            raise SETicketTreeError(
                f"The commit {commit[:12]} has {len(parts) - 1} parents. "  # noqa: E501
                f"Only the single-parent commits of the tickets are rebuilt."
            )
        return parts[1]

    def _generated(self, name: str, containers: List[str]) -> bool:
        """Tell whether a file is written from the code: a lock file, the importers map or a graph.

        Args:
            name (str): The file, relative to the repository.
            containers (List[str]): The container folders of the main checkout.

        Returns:
            bool: True when the file is taken from the new base and written again rather than merged.
        """
        return name in self.locks.lock_names() or self.derived.is_generated(name, containers)

    def _merge(self, home: Path, commit: str, parent: str, onto: str) -> Tuple[str, List[str]]:
        """Merge a commit onto the new base in git's object store, its parent as the merge base.

        Args:
            home (Path): A checkout of the repository.
            commit (str): The commit replayed.
            parent (str): Its parent.
            onto (str): The new base.

        Returns:
            Tuple[str, List[str]]: The merged tree, and the files that conflict, sorted.

        Raises:
            SETicketTreeError: When git cannot merge at all.
        """
        code, out = self.git.command(
            home,
            "merge-tree",
            "--write-tree",
            "--name-only",
            "--no-messages",
            f"--merge-base={parent}",
            onto,
            commit,
            check=False,
        )
        lines = [line.strip() for line in out.splitlines() if line.strip()]
        if code not in (0, 1) or not lines:
            self.logger.error("git merge-tree exited with %d for %s.", code, commit[:12])
            raise SETicketTreeError(f"git could not merge {commit[:12]} onto {onto[:12]}: {out}")
        conflicts = sorted(set(lines[1:])) if code == 1 else []
        self.logger.debug("Merged %s onto %s, %d files conflict.", commit[:12], onto[:12], len(conflicts))
        return lines[0], conflicts

    def _merged_lists(self, home: Path, commit: str, parent: str, onto: str, names: List[str]) -> Dict[str, bytes]:
        """Merge the conflicting files both the commit and the new base only added lines to.

        Args:
            home (Path): A checkout of the repository.
            commit (str): The commit replayed.
            parent (str): Its parent.
            onto (str): The new base.
            names (List[str]): The files that conflict.

        Returns:
            Dict[str, bytes]: The content of each file that merged; the others are left to a person.
        """
        found: Dict[str, bytes] = {}
        for name in names:
            base, ours, theirs = (self.trees.blob(home, tree, name) for tree in (parent, commit, onto))
            content = self.mergeable.merge(name, base, ours, theirs)
            if content is not None:
                found[name] = content
        self.logger.debug("%d of %d conflicting files merged by themselves.", len(found), len(names))
        return found

    def _with_contents(self, home: Path, tree: str, contents: Dict[str, Optional[bytes]]) -> str:
        """Return a tree with some files set to the given content, written on a temporary index.

        Args:
            home (Path): A checkout of the repository.
            tree (str): The tree to start from.
            contents (Dict[str, Optional[bytes]]): Each file and its content, ``None`` to remove it.

        Returns:
            str: The new tree.

        Notes:
            The index lives in a temporary folder beside the main checkout, never in ``/tmp`` (TKT-27).
        """
        if not contents:
            return tree
        with tempfile.TemporaryDirectory(dir=self.clean_trees.checks_folder(home)) as folder:
            index = Path(folder) / "index"
            self.git.command(home, "read-tree", tree, index=index)
            self.trees.stage_contents(home, index, contents)
            written = self.git.command(home, "write-tree", index=index)[1]
        self.logger.debug("Set %d files of the tree %s.", len(contents), tree[:12])
        return written

    def _regenerate(self, home: Path, tree: str, onto: str, names: List[str]) -> Dict[str, Optional[bytes]]:
        """Write the generated files of a merged tree again, in a clean worktree beside the main checkout.

        Args:
            home (Path): A checkout of the repository.
            tree (str): The merged tree, holding the new base's version of each generated file.
            onto (str): The new base, which the worktree is detached at.
            names (List[str]): The generated files both sides changed.

        Returns:
            Dict[str, Optional[bytes]]: The content of each file rebuilt, redrawn or formatted there.

        Raises:
            SETicketTreeError: When the clean worktree cannot be made, or a lock cannot be rebuilt.

        Notes:
            - The lock files among ``names`` are rebuilt (``LockRebuilder``). Then ``DerivedFiles.refresh`` runs on the
              files the commit changes against the new base: it formats them, writes ``importers.yaml`` again and
              redraws every stale graph above them.
            - A missing tool leaves the file as the new base has it, with a note: CI's checks still refuse a stale
              graph or lock.
        """
        try:
            worktree = self.clean_trees.tree_worktree(tree, onto, home)
        except SECleanTreeError as error:
            self.logger.error("No clean worktree for the generated files (%s).", type(error).__name__)
            raise SETicketTreeError(str(error)) from error
        rebuilt: Dict[str, Optional[bytes]] = {}
        try:
            for name in names:
                if name in self.locks.lock_names():
                    content, notes = self.locks.rebuild_in(worktree, name)
                    self.notes.extend(f"note: {note}" for note in notes)
                    if content is not None:
                        rebuilt[name] = content
            changed = self.trees.changed_names(home, onto, tree)
            written, notes = self.derived.refresh(worktree, changed)
            self.notes.extend(f"note: {note}" for note in notes)
            rebuilt.update({name: (worktree / name).read_bytes() for name in written})
        finally:
            self.clean_trees.remove_tree(worktree, home)
        self.logger.info("Wrote %d generated files again on %s.", len(rebuilt), onto[:12])
        return rebuilt

    def _commit(self, home: Path, commit: str, tree: str, parent: str) -> str:
        """Commit a tree with the message and the author of the commit it replaces.

        Args:
            home (Path): A checkout of the repository.
            commit (str): The commit replaced.
            tree (str): The tree of the new commit.
            parent (str): Its parent.

        Returns:
            str: The new commit.
        """
        name, email, date = self.git.command(home, "log", "-1", "--format=%an%n%ae%n%aI", commit)[1].splitlines()
        message = self.git.command(home, "log", "-1", "--format=%B", commit)[1]
        author = {"GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email, "GIT_AUTHOR_DATE": date}
        new = self.git.command(home, "commit-tree", tree, "-p", parent, "-m", message, extra_env=author)[1]
        self.logger.debug("Rebuilt %s as %s.", commit[:12], new[:12])
        return new

    ############################
    # Publicly Exposed Methods #
    ############################

    def replay(self, home: Path, commits: List[str], onto: str) -> Tuple[str, Dict[str, str], List[str]]:
        """Rebuild commits, oldest first, on top of a new base.

        Args:
            home (Path): The main checkout.
            commits (List[str]): The commits, oldest first, each the parent of the next.
            onto (str): The new base.

        Returns:
            Tuple[str, Dict[str, str], List[str]]: The last commit rebuilt, each old commit with its new one, and the
            generated files written again, sorted.

        Raises:
            SETicketTreeError: When a commit is a merge, conflicts with the new base on a file that is not generated,
                or its generated files cannot be written again.
        """
        containers = self.derived.container_folders(home)
        rebuilt: Dict[str, str] = {}
        regenerated: List[str] = []
        for commit in commits:
            parent = self._parent(home, commit)
            mine = self.trees.changed_names(home, parent, commit)
            theirs = set(self.trees.changed_names(home, parent, onto))
            both = sorted(name for name in mine if name in theirs and self._generated(name, containers))
            tree, conflicts = self._merge(home, commit, parent, onto)
            lists = self._merged_lists(home, commit, parent, onto, [name for name in conflicts if name not in both])
            real = [name for name in conflicts if name not in both and name not in lists]
            if real:
                self.logger.error("Refused the rebuild of %s: %d files conflict.", commit[:12], len(real))
                raise SETicketTreeError(
                    f"The commit {commit[:12]} does not merge onto {onto[:12]}: {', '.join(real)}. "  # noqa: E501
                    f"Nothing was changed. "
                    f"Resolve these files against develop by hand, then run again."
                )
            tree = self._with_contents(home, tree, {name: content for name, content in lists.items()})
            if both:
                tree = self._with_contents(home, tree, {name: self.trees.blob(home, onto, name) for name in both})
                tree = self._with_contents(home, tree, self._regenerate(home, tree, onto, both))
                regenerated.extend(both)
            onto = self._commit(home, commit, tree, onto)
            rebuilt[commit] = onto
        self.logger.info("Rebuilt %d commits, the last one %s.", len(rebuilt), onto[:12])
        return onto, rebuilt, sorted(set(regenerated))
