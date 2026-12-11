from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.tickets.tree.git.git_trees import GitTrees
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.scope.task_prints import TaskPrints
from erp_harness.tickets.tree.state.ticket_homes import TicketHomes
from erp_harness.tickets.tree.state.ticket_states import TicketStates


class TicketReads:
    """What the ticket tree tells about a ticket without changing it: its status and the diff of its work (TKT-11).

    Attributes:
        git (TicketGit): Runs git.
        trees (GitTrees): Writes the trees.
        states (TicketStates): Reads the tickets' states.
        homes (TicketHomes): Finds the tickets' homes.
        prints (TaskPrints): Leaves out the integrated tasks whose brief changed since.
        logger (Logger): Logger instance.

    Notes:
        A ticket started before TKT-5 dropped intermediate commits has one commit per task (``<ID> K01: ...``) on its
        branch ``ticket/<ID>``: those tasks count as integrated too, so that its re-run still continues where it
        stopped (TKT-11).
        - **An integrated task whose brief changed in ``PLAN.md`` since its own work was integrated is not listed**
          (L-94), so that the next run does its work again; its ID is listed under ``changed_briefs``.
    """

    def __init__(
        self,
        git: Optional[TicketGit] = None,
        trees: Optional[GitTrees] = None,
        states: Optional[TicketStates] = None,
        homes: Optional[TicketHomes] = None,
        prints: Optional[TaskPrints] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the reads.

        Args:
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            trees (Optional[GitTrees]): Writes the trees. Defaults to new ones on ``git``.
            states (Optional[TicketStates]): Reads the states. Defaults to new ones on ``git``.
            homes (Optional[TicketHomes]): Finds the homes. Defaults to new ones on ``git``.
            prints (Optional[TaskPrints]): The prints of the briefs. Defaults to new ones on ``states``.
            logger (Optional[Logger]): Logger instance.
        """
        self.git = git if git else TicketGit()
        self.trees = trees if trees else GitTrees(self.git)
        self.states = states if states else TicketStates(self.git)
        self.homes = homes if homes else TicketHomes(self.git)
        self.prints = prints if prints else TaskPrints(self.states)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def status(self, top: Path, ticket: str) -> JsonTypes.Object:
        """Return the integrated task IDs and the last integrated tree.

        Args:
            top (Path): A checkout of the repository.
            ticket (str): The ticket ID.

        Returns:
            JsonTypes.Object: The ticket, its integrated tasks, those whose brief changed since, its last tree and its
            own files.
        """
        state = self.states.load_state(top, ticket)
        tasks = self.prints.scope.plan_tasks(self.homes.home_of(top, ticket), ticket)
        integrated = self.prints.current(state, tasks)
        changed = self.prints.changed(state, tasks)
        branch = f"{self.homes.LEGACY_PREFIX}{ticket}"
        develop = self.git.DEVELOP
        if self.git.branch_exists(top, branch) and self.git.branch_exists(top, develop):
            subjects = self.git.command(top, "log", f"{develop}..{branch}", "--format=%s")[1].splitlines()
            pattern = re.compile(rf"^{re.escape(ticket)} (K\d{{2}}):")
            committed = [found.group(1) for found in map(pattern.match, reversed(subjects)) if found]
            integrated = [*[task for task in dict.fromkeys(committed) if task not in integrated], *integrated]
            self.logger.debug("%d tasks of %s are committed on %s.", len(committed), ticket, branch)
        return {
            "ticket": ticket,
            "integrated": list(integrated),
            "changed_briefs": list(changed),
            "tree": state.get("tree") or "",
            "paths": list(self.states.ticket_paths(state, ticket)),
        }

    def diff(self, top: Path, ticket: str, from_tree: Optional[str], name_only: bool) -> str:
        """Return the diff of the ticket's uncommitted work, from ``HEAD`` or from an earlier integrated tree.

        Args:
            top (Path): The checkout the command runs in.
            ticket (str): The ticket ID.
            from_tree (Optional[str]): The tree to start from, ``HEAD`` when ``None``.
            name_only (bool): Whether to list the files and their status only.

        Returns:
            str: The diff, of the ticket's own files only.
        """
        self.logger.debug("Diff: top %s, ticket %s.", top, ticket)
        top = self.homes.require_home(top, ticket)
        base = from_tree or self.git.head(top)
        options = ["--name-status"] if name_only else ["--no-color"]
        paths = self.states.ticket_paths(self.states.load_state(top, ticket), ticket)
        return self.git.command(top, "diff", *options, base, self.trees.snapshot(top), "--", *paths)[1]
