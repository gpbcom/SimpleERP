from __future__ import annotations

# Standard library imports
import json
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.tickets.tree.git.git_trees import GitTrees
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.git.worker_continuation import WorkerContinuation
from erp_harness.tickets.tree.git.worker_lfs import WorkerLfs
from erp_harness.tickets.tree.models.exceptions import SETicketTreeError
from erp_harness.tickets.tree.state.ticket_homes import TicketHomes
from erp_harness.tickets.tree.state.ticket_states import TicketStates
from erp_harness.tickets.tree.work.ticket_integrator import TicketIntegrator


class WorkerTree:
    """The two steps of a worker worktree: it starts from the ticket's work and hands its own changes off (TKT-5).

    Attributes:
        BASE_TREE_FILE (str): The marker, in the worktree's git directory, of the tree the worker started from.
        TICKET_FILE (str): The marker of the ticket the worker started for.
        TASK_FILE (str): The marker of the task the worker started for, when ``start`` was given one.
        git (TicketGit): Runs git.
        trees (GitTrees): Writes the trees and patches.
        states (TicketStates): Reads the tickets' states.
        homes (TicketHomes): Finds the tickets' homes.
        lfs (WorkerLfs): Turns the worker's Git LFS filter off.
        continuation (WorkerContinuation): Finds and carries the work an earlier attempt of the task left.
        integrator (TicketIntegrator): Removes the worktree of an earlier attempt once its work is carried.
        logger (Logger): Logger instance.

    Notes:
        - ``start`` copies the home's uncommitted work into a fresh worker worktree, and records the tree it starts
          from (``erp-base-tree``, also read by ``.claude/hooks/check_touched.py``). A worker created from another
          commit (``develop`` moved since the ticket started) is first moved to the home's commit.
        - **``start --task <id>`` continues the task** (TKT-11, L-62): the worktree an earlier attempt of the task
          left is handed off again, its pending hand-off is applied on top of the recorded tree, under
          ``continued``, and that worktree is removed once its work is carried (TKT-27). The tree recorded stays
          the ticket's work, so that the worker's next hand-off holds the earlier work with its own and replaces the
          pending one: ``integrate`` applies it once.
        - ``handoff`` saves the worker's own changes, from that tree to its current files, as a patch in
          ``<git common dir>/erp/<ID>/pending/``. Run again after any later change, it replaces the patch: a worker
          runs it after each coherent batch of changes, so that an attempt that ends without its result leaves its
          work there.
    """

    BASE_TREE_FILE: ClassVar[str] = WorkerContinuation.BASE_TREE_FILE
    TICKET_FILE: ClassVar[str] = WorkerContinuation.TICKET_FILE
    TASK_FILE: ClassVar[str] = WorkerContinuation.TASK_FILE

    def __init__(
        self,
        git: Optional[TicketGit] = None,
        trees: Optional[GitTrees] = None,
        states: Optional[TicketStates] = None,
        homes: Optional[TicketHomes] = None,
        lfs: Optional[WorkerLfs] = None,
        continuation: Optional[WorkerContinuation] = None,
        integrator: Optional[TicketIntegrator] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the steps of a worker.

        Args:
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            trees (Optional[GitTrees]): Writes the trees and patches. Defaults to new ones on ``git``.
            states (Optional[TicketStates]): Reads the states. Defaults to new ones on ``git``.
            homes (Optional[TicketHomes]): Finds the homes. Defaults to new ones on ``git``.
            lfs (Optional[WorkerLfs]): Turns the Git LFS filter off. Defaults to a new one on ``git``.
            continuation (Optional[WorkerContinuation]): Carries an earlier attempt's work. Defaults to a new one.
            integrator (Optional[TicketIntegrator]): Removes an earlier attempt's worktree. Defaults to a new one,
                whose notes are dropped.
            logger (Optional[Logger]): Logger instance.
        """
        self.git = git if git else TicketGit()
        self.trees = trees if trees else GitTrees(self.git)
        self.states = states if states else TicketStates(self.git)
        self.homes = homes if homes else TicketHomes(self.git)
        self.lfs = lfs if lfs else WorkerLfs(self.git)
        self.continuation = continuation if continuation else WorkerContinuation(self.git, self.trees, self.states)
        self.integrator = (
            integrator if integrator else TicketIntegrator([], self.git, self.trees, self.states, self.homes)
        )
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _continue_task(
        self, top: Path, ticket: str, task: str, copy_name: Optional[str] = None
    ) -> Optional[JsonTypes.Object]:
        """Carry into this worker the work an earlier attempt of the task left, if any.

        Args:
            top (Path): The worker worktree, which recorded the tree it starts from.
            ticket (str): The ticket ID.
            task (str): The task ID.
            copy_name (Optional[str]): The name of the copy of a hand-off that no longer applies, in the worker's git
                directory. Defaults to ``WorkerContinuation.PREVIOUS_PATCH_FILE``.

        Returns:
            Optional[JsonTypes.Object]: ``None`` when no earlier attempt left work, else the continuation: whether it
            was applied, the patch, its files or the reason it was not, and the earlier worktree.

        Notes:
            - The earlier worktree is handed off again first, when it changed anything, so that the work done after
              its last hand-off is carried too.
            - It is removed once its work is carried, or when it holds none (TKT-27), and kept when its hand-off no
              longer applies, so that nothing of it is lost.
        """
        previous = self.continuation.previous_worker(top, ticket, task)
        if previous is not None and self.continuation.has_changes(previous):
            self.hand_off(previous, ticket, task)
            self.logger.debug("Handed off the earlier worker %s of %s again.", previous, task)
        continued = self.continuation.apply_pending(top, ticket, task, copy_name)
        if previous is None:
            return continued
        if continued is not None and not continued.get(self.continuation.APPLIED):
            self.logger.warning("Kept the earlier worker %s of %s: its work did not apply.", previous, task)
            return {**continued, "previous_worktree": str(previous)}
        self.integrator.remove_worktree(top, {"worktree": str(previous), "branch": self.git.current_branch(previous)})
        self.logger.info("Removed the earlier worker %s of %s.", previous, task)
        return {**continued, "previous_worktree": str(previous)} if continued is not None else None

    def _continue(self, top: Path, ticket: str, task: str) -> Optional[JsonTypes.Object]:
        """Carry into this worker the work an earlier attempt of the task left, or that of each task it is made of.

        Args:
            top (Path): The worker worktree, which recorded the tree it starts from.
            ticket (str): The ticket ID.
            task (str): The task ID, such as ``K01`` or ``FIX-K01+K02``.

        Returns:
            Optional[JsonTypes.Object]: ``None`` when no earlier attempt left work, else the continuation of the task,
            or, for a fix task with no earlier attempt of its own, that of each of its members under ``members``.

        Notes:
            - **A fix task made of several tasks continues each of them** (L-88): on T1.53 (2026-12-10) K42 and the
              fixers of K12 and K13 blocked each other, and the workflow merged them into one fixer. Its worktree
              carries the pending hand-off of each member, in the order of its ID, so that it finishes their work
              instead of starting again from the ticket's. A member's hand-off that no longer applies is copied
              under its own name, ``erp-previous-<member>.patch``.
        """
        continued = self._continue_task(top, ticket, task)
        if continued is not None:
            return continued
        carried: JsonTypes.Object = {}
        for member in self.continuation.members(task):
            copy_name = self.continuation.MEMBER_PATCH_FILE.format(member=self.states.slug(member))
            one = self._continue_task(top, ticket, member, copy_name)
            if one is not None:
                carried[member] = one
        if not carried:
            return None
        self.logger.info("Continued %s from the work of %d of its tasks.", task, len(carried))
        return {"members": carried}

    ############################
    # Publicly Exposed Methods #
    ############################

    def start_worker(self, top: Path, ticket: str, task: Optional[str] = None) -> JsonTypes.Object:
        """Copy the home's uncommitted work into this worker worktree and record the tree it starts from.

        Args:
            top (Path): The worker worktree.
            ticket (str): The ticket ID.
            task (Optional[str]): The task the worker starts for, whose earlier attempt it continues.

        Returns:
            JsonTypes.Object: Whether it started, the tree it starts from, the home, the state of the LFS filter, the
            number of files copied, the commit it moved from, if it moved, and the work of an earlier attempt of the
            task it continues, under ``continued``, if it continues one.

        Raises:
            SETicketTreeError: When it runs outside a worker worktree, when the worktree already has changes, or when
                the copy differs from the ticket's work.
        """
        if not self.git.is_linked_worktree(top) or self.homes.find_home(top, ticket) == top:
            self.logger.error("Refused start outside a worker worktree.")
            raise SETicketTreeError(
                "Run start in a worker worktree, not in the main checkout or the ticket's worktree."
            )
        lfs = self.lfs.skip_lfs(top)
        folder = self.git.git_dir(top)
        marker = folder / self.BASE_TREE_FILE
        if marker.is_file() and (folder / self.TICKET_FILE).read_text(encoding="utf-8").strip() == ticket:
            self.logger.debug("The worker %s already started for %s.", top, ticket)
            return {
                "started": False,
                "base_tree": marker.read_text(encoding="utf-8").strip(),
                "note": "already started",
                "lfs": lfs,
            }
        home = self.homes.home_of(top, ticket)
        if self.trees.snapshot(top) != self.git.command(top, "rev-parse", "HEAD^{tree}")[1]:
            self.logger.error("Refused start: the worktree %s already has changes.", top)
            raise SETicketTreeError("This worktree already has changes: run start before changing anything.")
        moved_from = ""
        if self.git.head(top) != self.git.head(home):
            moved_from = self.git.head(top)
            self.git.command(top, "reset", "--hard", "--quiet", self.git.head(home))
        home_tree = self.trees.snapshot(home)
        with tempfile.TemporaryDirectory() as temporary:
            patch = Path(temporary) / "start.patch"
            self.trees.write_patch(home, self.git.head(home), home_tree, patch)
            if patch.stat().st_size:
                self.git.command(top, "apply", "--binary", "--whitespace=nowarn", str(patch))
        base_tree = self.trees.snapshot(top)
        if base_tree != home_tree:
            self.logger.error("Refused start: the copy of the work of %s differs from it.", ticket)
            raise SETicketTreeError("The copy of the ticket's work differs from it: check .gitignore and file modes.")
        marker.write_text(base_tree + "\n", encoding="utf-8")
        (folder / self.TICKET_FILE).write_text(ticket + "\n", encoding="utf-8")
        result: JsonTypes.Object = {"started": True, "base_tree": base_tree, "home": str(home), "lfs": lfs}
        result["files"] = len(self.trees.changed_names(top, "HEAD", base_tree))
        if moved_from:
            result["moved_from"] = moved_from
        if task:
            (folder / self.TASK_FILE).write_text(task + "\n", encoding="utf-8")
            continued = self._continue(top, ticket, task)
            if continued is not None:
                result["continued"] = continued
        self.logger.info("Started the worker %s for %s.", top, ticket)
        return result

    def hand_off(self, top: Path, ticket: str, task: str) -> JsonTypes.Object:
        """Save this worker's own changes as a patch for the integrator.

        Args:
            top (Path): The worker worktree.
            ticket (str): The ticket ID.
            task (str): The task ID.

        Returns:
            JsonTypes.Object: The record of the hand-off: the task, the worktree, its branch, the trees and the files.

        Raises:
            SETicketTreeError: When it runs outside a worker worktree that started.
        """
        marker = self.git.git_dir(top) / self.BASE_TREE_FILE
        if not self.git.is_linked_worktree(top) or not marker.is_file():
            self.logger.error("Refused handoff outside a started worker worktree.")
            raise SETicketTreeError("Run handoff in a worker worktree after start.")
        base_tree = marker.read_text(encoding="utf-8").strip()
        tree = self.trees.snapshot(top)
        pending = self.states.state_dir(top, ticket) / self.states.PENDING
        self.trees.write_patch(top, base_tree, tree, pending / f"{self.states.slug(task)}.patch")
        files = self.git.command(top, "diff", "--name-status", base_tree, tree)[1].splitlines()
        meta: JsonTypes.Object = {
            "task": task,
            "worktree": str(top),
            "branch": self.git.current_branch(top),
            "base_tree": base_tree,
            "tree": tree,
            "files": [line for line in files if line],
        }
        (pending / f"{self.states.slug(task)}.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        self.logger.info("Handed off %s of %s.", task, ticket)
        return meta
