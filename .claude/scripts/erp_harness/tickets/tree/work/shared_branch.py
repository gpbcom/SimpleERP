from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional

# First-party imports
from erp_harness.tickets.tree.git.git_trees import GitTrees
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.models.exceptions import SETicketTreeError
from erp_harness.tickets.tree.state.ticket_homes import TicketHomes
from erp_harness.tickets.tree.state.ticket_states import TicketStates


class SharedBranch:
    """The branch ``feature/tickets`` that every running ticket shares in the main checkout (TKT-5, TKT-16).

    Attributes:
        git (TicketGit): Runs git.
        trees (GitTrees): Writes the trees and patches.
        states (TicketStates): Reads and writes the tickets' states.
        homes (TicketHomes): Finds the tickets' homes.
        logger (Logger): Logger instance.

    Notes:
        - ``prepare`` puts the main checkout on the shared branch, from ``origin/develop`` when no other ticket runs,
          and records where the ticket starts. Run again, it keeps the ticket's state.
        - ``follow_develop`` moves the branch to ``origin/develop`` once ``develop`` holds every commit of it, so that
          a harness fix merged on ``develop`` reaches the running tickets. Their uncommitted work stays: a file only
          ``develop`` changed is updated, a file both changed gets a three-way merge, and nothing changes at all when
          one of them conflicts.
    """

    def __init__(
        self,
        git: Optional[TicketGit] = None,
        trees: Optional[GitTrees] = None,
        states: Optional[TicketStates] = None,
        homes: Optional[TicketHomes] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the access to the shared branch.

        Args:
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            trees (Optional[GitTrees]): Writes the trees and patches. Defaults to new ones on ``git``.
            states (Optional[TicketStates]): Reads and writes the states. Defaults to new ones on ``git``.
            homes (Optional[TicketHomes]): Finds the homes. Defaults to new ones on ``git``.
            logger (Optional[Logger]): Logger instance.
        """
        self.git = git if git else TicketGit()
        self.trees = trees if trees else GitTrees(self.git)
        self.states = states if states else TicketStates(self.git)
        self.homes = homes if homes else TicketHomes(self.git)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def shared_start(self, main: Path) -> str:
        """Return where the shared branch starts.

        Args:
            main (Path): The main checkout.

        Returns:
            str: ``origin/develop``, fetched, when there is a remote, else ``develop``.
        """
        if self.git.has_remote(main):
            self.git.command(main, "fetch", "--quiet", self.git.REMOTE, self.git.DEVELOP, check=False)
            remote_develop = f"{self.git.REMOTE}/{self.git.DEVELOP}"
            if self.git.command(main, "rev-parse", "--verify", "--quiet", remote_develop, check=False)[0] == 0:
                return remote_develop
        return self.git.DEVELOP

    def prepare(self, top: Path, ticket: str) -> Dict[str, object]:
        """Put the main checkout on the shared branch and record where the ticket starts (TKT-16).

        Args:
            top (Path): The checkout the command runs in.
            ticket (str): The ticket ID.

        Returns:
            Dict[str, object]: The branch, the home, the base commit, the tree, the integrated tasks and the ticket's
            own files.

        Raises:
            SETicketTreeError: When it runs in a worker worktree, when ``develop`` has changes, or when the main
                checkout is on another branch.
        """
        if self.homes.is_worker(top):
            self.logger.info("Refused prepare in a worker worktree.")
            raise SETicketTreeError("Run prepare in the main checkout, not in a worker worktree.")
        shared = self.homes.SHARED_BRANCH
        develop = self.git.DEVELOP
        home = self.homes.find_home(top, ticket)
        if home is None:
            home = self.git.main_checkout(top)
            branch = self.git.current_branch(home)
            others = [other for other in self.states.open_states(home) if other != ticket]
            if branch == develop:
                if not self.git.is_clean(home):
                    self.logger.info("Refused prepare: %s has changes.", develop)
                    raise SETicketTreeError(
                        f"{develop} has changes to tracked files in {home}: commit them on a feature branch or put "
                        f"them aside, then run again. The tickets work on {shared}."
                    )
                self.git.command(home, "checkout", "--quiet", "-B", shared, self.shared_start(home))
            elif branch == shared:
                start_point = self.shared_start(home)
                caught_up = self.git.command(home, "merge-base", "--is-ancestor", "HEAD", start_point, check=False)[0]
                if not others and caught_up == 0:
                    self.git.command(home, "merge", "--quiet", "--ff-only", start_point, check=False)
            else:
                self.logger.info("Refused prepare: the main checkout is on %s.", branch or "a detached HEAD")
                raise SETicketTreeError(
                    f"The main checkout is on {branch or 'a detached HEAD'}: the tickets work on {shared}, "
                    f"started from {develop}. Switch it to {develop} or {shared}, then run again."
                )
        state = self.states.load_state(home, ticket)
        if not state.get("base"):
            state["base"] = self.git.head(home)
        if self.homes.find_home(top, ticket) is None and self.states.PATHS_KEY not in state:
            state[self.states.PATHS_KEY] = [self.states.ticket_folder(ticket)]
        state["tree"] = self.trees.snapshot(home)
        state["home"] = str(home)
        self.states.save_state(home, ticket, state)
        patch = self.states.state_dir(home, ticket) / self.states.INTEGRATED_PATCH
        self.trees.write_patch(home, str(state["base"]), str(state["tree"]), patch)
        self.logger.info("Prepared %s in %s.", ticket, home)
        return {
            "branch": self.git.current_branch(home),
            "home": str(home),
            "base": state["base"],
            "tree": state["tree"],
            "integrated": self.states.integrated_ids(state),
            "paths": self.states.ticket_paths(state, ticket),
        }

    def follow_develop(self, top: Path) -> Dict[str, object]:
        """Move the shared branch to ``origin/develop``, keeping every running ticket's uncommitted work (TKT-16).

        Args:
            top (Path): A checkout of the repository.

        Returns:
            Dict[str, object]: Whether the branch moved, its head, and, once moved, the files updated and the open
            tickets.

        Raises:
            SETicketTreeError: When the main checkout is not on the shared branch, when the branch holds commits
                ``develop`` lacks, or when ``develop`` and the running tickets changed a file in ways that conflict.
        """
        home = self.git.main_checkout(top)
        shared = self.homes.SHARED_BRANCH
        develop = self.git.DEVELOP
        if self.git.current_branch(home) != shared:
            self.logger.info("Refused follow-develop: the main checkout is not on %s.", shared)
            raise SETicketTreeError(f"The main checkout is not on {shared}: there is no shared branch to move.")
        target = self.git.command(home, "rev-parse", self.shared_start(home))[1]
        current = self.git.head(home)
        if current == target:
            self.logger.debug("%s is already at %s.", shared, target)
            return {"moved": False, "head": current}
        if self.git.command(home, "merge-base", "--is-ancestor", current, target, check=False)[0] != 0:
            self.logger.info("Refused follow-develop: %s holds commits of its own.", shared)
            raise SETicketTreeError(
                f"{shared} holds commits {develop} does not have yet: let their pull request merge, then run again."
            )
        upstream = self.trees.changed_names(home, current, target)
        local = set(self.trees.changed_names(home, current, self.trees.snapshot(home)))
        merged: Dict[str, Optional[bytes]] = {}
        conflicts: List[str] = []
        for name in upstream:
            theirs = self.trees.blob(home, target, name)
            if name not in local:
                merged[name] = theirs
                continue
            base = self.trees.blob(home, current, name)
            ours = (home / name).read_bytes() if (home / name).is_file() else None
            if theirs == ours:
                continue
            if base is None or ours is None or theirs is None:
                conflicts.append(name)
                continue
            result = self.trees.three_way(base, ours, theirs)
            if result is None:
                conflicts.append(name)
            else:
                merged[name] = result
        if conflicts:
            self.logger.info("Refused follow-develop: %d files conflict.", len(conflicts))
            raise SETicketTreeError(
                f"{develop} and the running tickets both changed these files and they do not merge: "
                f"{', '.join(conflicts)}. Nothing was changed."
            )
        self.git.command(home, "reset", "--quiet", "--mixed", target)
        for name, content in merged.items():
            path = home / name
            if content is None:
                path.unlink(missing_ok=True)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
        for ticket in self.states.open_states(home):
            state = self.states.load_state(home, ticket)
            state["base"] = target
            state["tree"] = self.trees.snapshot(home)
            self.states.save_state(home, ticket, state)
            patch = self.states.state_dir(home, ticket) / self.states.INTEGRATED_PATCH
            self.trees.write_patch(home, target, str(state["tree"]), patch)
        self.logger.info("Moved %s to %s, %d files updated.", shared, target, len(merged))
        return {"moved": True, "head": target, "updated": sorted(merged), "tickets": self.states.open_states(home)}
