from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.tickets.tree.finish.ticket_publisher import TicketPublisher
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.models.exceptions import SETicketTreeError
from erp_harness.tickets.tree.refresh.commit_replay import CommitReplay
from erp_harness.tickets.tree.work.shared_branch import SharedBranch


class TicketRefresh:
    """The ticket's branch rebuilt on top of ``origin/develop`` when ``develop`` moved, then pushed (TKT-5, TKT-23).

    Attributes:
        notes (List[str]): The notes for the person, in the order they arise: the command prints them on stderr.
        git (TicketGit): Runs git.
        shared (SharedBranch): Moves the branch in the main checkout, keeping the running tickets' work.
        replay (CommitReplay): Rebuilds the branch's own commits on ``origin/develop``.
        publisher (TicketPublisher): Pushes the branch and opens its pull request.
        logger (Logger): Logger instance.

    Notes:
        - **``finish`` and ``refresh`` share this one path.** ``finish`` runs it once the ticket's commit is made, and
          ``ticket_tree.py refresh --ticket <ID>`` runs it for a ticket already published, from its commit alone:
          the ticket's state is gone once it is pushed.
        - It fetches ``origin``. When ``origin/develop`` is not an ancestor of the branch, every commit of the branch
          that ``develop`` lacks, the ticket's among them, is rebuilt on top of it (``CommitReplay``), the branch is
          moved there in the main checkout with every uncommitted file kept (``SharedBranch.move``), and it is pushed
          with ``--force-with-lease`` on the remote commit it read, so a push made since is never overwritten. The
          pull request stays: it is the same branch.
        - **Nothing changes on a refusal**: a ticket with no commit of its own on the branch, a remote branch holding
          a commit the checkout does not know, a conflict while rebuilding or while moving the checkout. The
          rebuilt commits are then only unreachable objects.
        - Run again, it finds ``develop`` already below the branch, rebuilds nothing and pushes nothing new (TKT-23).
        - When ``origin`` cannot be fetched, the branch is pushed as it is, with a note: the push fails the same way.
        - T1.28's pull request #1076 conflicted on four graph files that ``develop`` (#1075) redrew after the commit,
          while the usage of ``finish`` already promised this rebase and no code did it.
    """

    def __init__(
        self,
        notes: List[str],
        git: Optional[TicketGit] = None,
        shared: Optional[SharedBranch] = None,
        replay: Optional[CommitReplay] = None,
        publisher: Optional[TicketPublisher] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the refresh.

        Args:
            notes (List[str]): The notes for the person, shared with the other parts of the command.
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            shared (Optional[SharedBranch]): Moves the branch. Defaults to a new one on ``git``.
            replay (Optional[CommitReplay]): Rebuilds the commits. Defaults to a new one on ``git``.
            publisher (Optional[TicketPublisher]): Pushes the branch. Defaults to a new one on ``git``.
            logger (Optional[Logger]): Logger instance.
        """
        self.notes = notes
        self.git = git if git else TicketGit()
        self.shared = shared if shared else SharedBranch(self.git)
        self.replay = replay if replay else CommitReplay(notes, self.git)
        self.publisher = publisher if publisher else TicketPublisher(notes, self.git)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _commits(self, home: Path, *revisions: str) -> List[Tuple[str, str]]:
        """Return the commits of a revision range, oldest first, each with its subject.

        Args:
            home (Path): A checkout of the repository.
            *revisions (str): The range, as ``git log`` takes it.

        Returns:
            List[Tuple[str, str]]: Each commit and its subject.
        """
        listed = self.git.command(home, "log", "--reverse", "--format=%H %s", *revisions)[1]
        found = [(line.partition(" ")[0], line.partition(" ")[2]) for line in listed.splitlines() if line]
        self.logger.debug("Found %d commits in %s.", len(found), " ".join(revisions))
        return found

    def _remote_head(self, home: Path, branch: str) -> str:
        """Return the commit the remote branch is at, as the last fetch read it.

        Args:
            home (Path): A checkout of the repository.
            branch (str): The branch.

        Returns:
            str: The commit, or an empty string when the remote has no such branch.
        """
        code, sha = self.git.command(
            home, "rev-parse", "--verify", "--quiet", f"refs/remotes/{self.git.REMOTE}/{branch}", check=False
        )
        self.logger.debug("The remote %s is at %s.", branch, sha[:12] if code == 0 else "nothing")
        return sha if code == 0 else ""

    def _check_remote(self, home: Path, remote_head: str, develop: str, own: List[Tuple[str, str]]) -> None:
        """Refuse when the remote branch holds a commit that is neither in the checkout nor an older copy of one.

        Args:
            home (Path): A checkout of the repository.
            remote_head (str): The commit the remote branch is at, empty when it has none.
            develop (str): The commit ``origin/develop`` is at.
            own (List[Tuple[str, str]]): The branch's own commits, with their subjects.

        Raises:
            SETicketTreeError: When a commit of the remote branch is unknown here: the push would drop it.

        Notes:
            A commit this refresh rebuilt earlier, whose push failed, is known by its subject.
        """
        if not remote_head:
            return
        subjects = {subject for _, subject in own}
        unknown = [
            subject
            for _, subject in self._commits(home, remote_head, "--not", "HEAD", develop)
            if subject not in subjects
        ]
        if unknown:
            self.logger.error("Refused the refresh: the remote branch holds %d unknown commits.", len(unknown))
            raise SETicketTreeError(
                f"The remote branch holds commits this checkout does not have: {'; '.join(unknown)}. "  # noqa: E501
                f"Nothing was changed."
            )

    def _rebase(self, home: Path, ticket: str, develop: str, remote_head: str) -> JsonTypes.Object:
        """Rebuild the branch on ``origin/develop`` when ``develop`` moved, and move the main checkout there.

        Args:
            home (Path): The main checkout, on the ticket's branch.
            ticket (str): The ticket ID.
            develop (str): The commit ``origin/develop`` is at.
            remote_head (str): The commit the remote branch is at, empty when it has none.

        Returns:
            JsonTypes.Object: Whether it was rebuilt, the head, the base, and once rebuilt, each old commit with its new
            one, the generated files written again and the files of the checkout the move wrote.

        Raises:
            SETicketTreeError: When the ticket has no commit of its own on the branch, the remote holds an unknown
                commit, or a file conflicts while rebuilding or moving: then nothing changes.
        """
        own = self._commits(home, f"{develop}..HEAD")
        if not any(subject.startswith(f"{ticket}:") for _, subject in own):
            self.logger.error("Refused the refresh: %s has no commit of its own on the branch.", ticket)
            raise SETicketTreeError(
                f"{ticket} has no commit on {self.git.current_branch(home)} that origin/develop lacks. "  # noqa: E501
                f"There is nothing to refresh."
            )
        self._check_remote(home, remote_head, develop, own)
        old = self.git.head(home)
        if self.git.command(home, "merge-base", "--is-ancestor", develop, old, check=False)[0] == 0:
            self.logger.info("The branch is already on origin/develop %s.", develop[:12])
            return {"refreshed": False, "head": old, "onto": develop}
        head, rebuilt, regenerated = self.replay.replay(home, [sha for sha, _ in own], develop)
        moved = self.shared.move(home, old, head)
        self.logger.info("Rebuilt %d commits on origin/develop %s.", len(rebuilt), develop[:12])
        return {
            "refreshed": True,
            "head": head,
            "onto": develop,
            "rebuilt": {old_sha: new_sha for old_sha, new_sha in rebuilt.items()},
            "regenerated": list(regenerated),
            "checkout": moved,
        }

    ############################
    # Publicly Exposed Methods #
    ############################

    def refresh(self, home: Path, ticket: str, open_pull_request: bool) -> JsonTypes.Object:
        """Rebuild the ticket's branch on ``origin/develop`` when ``develop`` moved, then push it with a lease.

        Args:
            home (Path): The main checkout, on the branch that holds the ticket's commit.
            ticket (str): The ticket ID.
            open_pull_request (bool): Whether to open or update the pull request after the push.

        Returns:
            JsonTypes.Object: What ``_rebase`` did, then whether it pushed, the branch, and the pull request or the
            error of its step.

        Raises:
            SETicketTreeError: When ``HEAD`` is detached, the rebuild or the move is refused, or the push fails.
        """
        branch = self.git.current_branch(home)
        if not branch:
            self.logger.error("Refused the refresh: HEAD is detached.")
            raise SETicketTreeError("HEAD is detached: check out the branch that holds the ticket's commit.")
        remote = self.git.REMOTE
        fetched = self.git.command(home, "fetch", "--quiet", "--prune", remote, check=False)[0] == 0
        code, develop = self.git.command(
            home, "rev-parse", "--verify", "--quiet", f"refs/remotes/{remote}/{self.git.DEVELOP}", check=False
        )
        if not fetched or code != 0:
            self.logger.warning("%s or its develop could not be read: the branch is pushed as it is.", remote)
            self.notes.append(
                f"note: {remote}/{self.git.DEVELOP} could not be fetched, so the branch is pushed as it is."
            )
            return self.publisher.publish(home, ticket, open_pull_request)
        remote_head = self._remote_head(home, branch)
        result = self._rebase(home, ticket, develop, remote_head)
        result.update(self.publisher.publish(home, ticket, open_pull_request, lease=remote_head))
        return result
