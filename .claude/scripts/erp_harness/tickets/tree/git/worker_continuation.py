from __future__ import annotations

# Standard library imports
import json
import re
import shutil
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Set, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.tickets.tree.git.git_trees import GitTrees
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.scope.task_scope import TaskScope
from erp_harness.tickets.tree.state.ticket_states import TicketStates


class WorkerContinuation:
    """The work an earlier attempt of a task left, carried into the worker that takes the task again (TKT-11, L-62).

    Attributes:
        BASE_TREE_FILE (str): The marker, in a worker's git directory, of the tree the worker started from.
        TICKET_FILE (str): The marker of the ticket the worker started for.
        TASK_FILE (str): The marker of the task the worker started for.
        PREVIOUS_PATCH_FILE (str): The copy, in the new worker's git directory, of a hand-off that did not apply.
        MEMBER_PATCH_FILE (str): The copy of the hand-off of one member of a fix task, by member, that did not apply.
        FIX_PREFIX (str): What starts the ID of a fix task the workflow made of several tasks (``FIX-K01+K02``).
        FIX_JOIN (str): What joins their IDs.
        PLAN_TASK (re.Pattern[str]): The ID of a task of the plan.
        APPLIED (str): The key of the continuation that tells whether the earlier work was applied.
        git (TicketGit): Runs git.
        trees (GitTrees): Writes the trees and patches.
        states (TicketStates): Reads the tickets' states.
        logger (Logger): Logger instance.

    Notes:
        - On T1.46 (2026-12-04) a fixer that owned the files of ten tasks worked for hours, then ended without its
          result, out of context. Its work was left in its worktree only, and the next attempt started again from the
          ticket's integrated work, redid the same work and ran out again.
        - **The earlier attempt is the worker worktree that started for the same ticket and task**, the one its
          pending hand-off names first, and a hand-off already integrated or refused never counts: its worktree is
          skipped. Its files are handed off again before they are carried, so that work done after its last
          hand-off is kept too.
        - **The pending hand-off of the task is applied on top of the ticket's work**, after the new worker records
          the tree it starts from: its own next hand-off holds the earlier work with its own, and replaces the
          pending one, so that ``integrate`` applies it once.
        - A hand-off that no longer applies (the ticket's work moved under it) is not applied: it is copied into the
          new worker's git directory for the worker to read, and the earlier worktree is kept.
    """

    BASE_TREE_FILE: ClassVar[str] = "erp-base-tree"
    TICKET_FILE: ClassVar[str] = "erp-ticket"
    TASK_FILE: ClassVar[str] = "erp-task"
    PREVIOUS_PATCH_FILE: ClassVar[str] = "erp-previous.patch"
    MEMBER_PATCH_FILE: ClassVar[str] = "erp-previous-{member}.patch"
    FIX_PREFIX: ClassVar[str] = TaskScope.FIX_PREFIX
    FIX_JOIN: ClassVar[str] = TaskScope.FIX_JOIN
    PLAN_TASK: ClassVar[re.Pattern[str]] = re.compile(r"K\d+")
    APPLIED: ClassVar[str] = "applied"

    def __init__(
        self,
        git: Optional[TicketGit] = None,
        trees: Optional[GitTrees] = None,
        states: Optional[TicketStates] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the continuation of a task.

        Args:
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            trees (Optional[GitTrees]): Writes the trees and patches. Defaults to new ones on ``git``.
            states (Optional[TicketStates]): Reads the states. Defaults to new ones on ``git``.
            logger (Optional[Logger]): Logger instance.
        """
        self.git = git if git else TicketGit()
        self.trees = trees if trees else GitTrees(self.git)
        self.states = states if states else TicketStates(self.git)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _marker(self, folder: Path, name: str) -> str:
        """Return the text of a marker of a worker's git directory.

        Args:
            folder (Path): The worker's git directory.
            name (str): The marker's file name.

        Returns:
            str: Its text, stripped, or an empty string when it is missing.
        """
        return (folder / name).read_text(encoding="utf-8").strip() if (folder / name).is_file() else ""

    def _recorded_worktree(self, record: Path) -> Optional[Path]:
        """Return the worktree a hand-off record names.

        Args:
            record (Path): The record, a ``.json`` file beside its patch.

        Returns:
            Optional[Path]: The worktree, resolved, or ``None`` when the record names none.
        """
        loaded: JsonTypes.Value = json.loads(record.read_text(encoding="utf-8"))
        named = str(loaded.get("worktree") or "") if isinstance(loaded, dict) else ""
        self.logger.debug("The hand-off record %s names the worktree %r.", record.name, named)
        return Path(named).resolve() if named else None

    def _closed_worktrees(self, top: Path, ticket: str) -> Set[Path]:
        """Return the worktrees whose hand-off was integrated or refused, which no new attempt continues.

        Args:
            top (Path): A checkout of the repository.
            ticket (str): The ticket ID.

        Returns:
            Set[Path]: The worktrees, resolved.
        """
        folder = self.states.state_dir(top, ticket)
        closed: Set[Path] = set()
        for kept in (self.states.APPLIED, self.states.REFUSED):
            for record in sorted((folder / kept).glob("*.json")) if (folder / kept).is_dir() else []:
                named = self._recorded_worktree(record)
                if named is not None:
                    closed.add(named)
        self.logger.debug("%d worktrees of %s are closed.", len(closed), ticket)
        return closed

    def _pending(self, top: Path, ticket: str, task: str) -> Path:
        """Return the patch of the task's pending hand-off, which may not exist.

        Args:
            top (Path): A checkout of the repository.
            ticket (str): The ticket ID.
            task (str): The task ID.

        Returns:
            Path: The patch.
        """
        return self.states.state_dir(top, ticket) / self.states.PENDING / f"{self.states.slug(task)}.patch"

    ############################
    # Publicly Exposed Methods #
    ############################

    def previous_worker(self, top: Path, ticket: str, task: str) -> Optional[Path]:
        """Return the worker worktree an earlier attempt of the task left, if one is left.

        Args:
            top (Path): The new worker worktree.
            ticket (str): The ticket ID.
            task (str): The task ID.

        Returns:
            Optional[Path]: The worktree the pending hand-off of the task names, else the last one that started for
            the ticket and the task, or ``None``. Never the new worker, nor a worktree whose hand-off was integrated
            or refused.
        """
        current = top.resolve()
        record = self._pending(top, ticket, task).with_suffix(".json")
        named = self._recorded_worktree(record) if record.is_file() else None
        closed = self._closed_worktrees(top, ticket)
        found: List[Tuple[float, Path]] = []
        for path, _ in self.git.worktrees(top):
            resolved = path.resolve()
            if resolved == current or resolved in closed or not path.is_dir():
                continue
            folder = self.git.git_dir(path)
            base = folder / self.BASE_TREE_FILE
            if not base.is_file() or self._marker(folder, self.TICKET_FILE) != ticket:
                continue
            if resolved == named:
                self.logger.debug("The pending hand-off of %s names %s.", task, path)
                return path
            if self._marker(folder, self.TASK_FILE) == task:
                found.append((base.stat().st_mtime, path))
        if not found:
            self.logger.debug("No earlier worker of %s is left.", task)
            return None
        latest = max(found)[1]
        self.logger.debug("The last earlier worker of %s is %s.", task, latest)
        return latest

    def unfinished_workers(self, top: Path, ticket: str) -> Set[Path]:
        """Return the worker worktrees a new attempt of the ticket's unfinished tasks would continue from.

        Args:
            top (Path): A checkout of the repository.
            ticket (str): The ticket ID.

        Returns:
            Set[Path]: For each task not integrated yet, the last worktree that started for it, resolved, its
            hand-off neither integrated nor refused.

        Notes:
            - **These worktrees are the only copy of a worker's work that ended without its hand-off** (TKT-11): the
              branch verdicts keep them (TKT-25), so that ``tickets.py sync`` never prunes the work
              ``previous_worker`` carries into the next attempt. On T1.46 (2026-12-04) the sync of a new session
              pruned such a fixer's worktree as merged, and its 149 files came back only from the backup bundle.
        """
        integrated = set(self.states.integrated_ids(self.states.load_state(top, ticket)))
        closed = self._closed_worktrees(top, ticket)
        latest: Dict[str, Tuple[float, Path]] = {}
        for path, _ in self.git.worktrees(top):
            resolved = path.resolve()
            if resolved in closed or not path.is_dir():
                continue
            folder = self.git.git_dir(path)
            base = folder / self.BASE_TREE_FILE
            task = self._marker(folder, self.TASK_FILE)
            if not base.is_file() or not task or task in integrated or self._marker(folder, self.TICKET_FILE) != ticket:
                continue
            moment = base.stat().st_mtime
            if task not in latest or moment > latest[task][0]:
                latest[task] = (moment, resolved)
        self.logger.debug("%d worktrees hold unfinished tasks of %s.", len(latest), ticket)
        return {path for _, path in latest.values()}

    def members(self, task: str) -> List[str]:
        """Return the plan tasks a fix task is made of, in the order of its ID.

        Args:
            task (str): The task ID, such as ``FIX-K01+K02``.

        Returns:
            List[str]: Its members, none for a plan task or a fix task named after a file (``FIX-tests/a.py``).
        """
        if not task.startswith(self.FIX_PREFIX):
            return []
        parts = task[len(self.FIX_PREFIX) :].split(self.FIX_JOIN)
        members = parts if len(parts) > 1 and all(self.PLAN_TASK.fullmatch(part) for part in parts) else []
        self.logger.debug("%s is made of %s.", task, ", ".join(members) or "no task of the plan")
        return members

    def has_changes(self, top: Path) -> bool:
        """Tell whether a worker worktree changed anything since it started.

        Args:
            top (Path): The worker worktree.

        Returns:
            bool: ``True`` when its files differ from the tree it started from.
        """
        base = self._marker(self.git.git_dir(top), self.BASE_TREE_FILE)
        changed = bool(base) and self.trees.snapshot(top) != base
        self.logger.debug("The worker %s changed %s since it started.", top, "something" if changed else "nothing")
        return changed

    def apply_pending(
        self, top: Path, ticket: str, task: str, copy_name: Optional[str] = None
    ) -> Optional[JsonTypes.Object]:
        """Apply the task's pending hand-off to the new worker worktree, after it recorded the tree it starts from.

        Args:
            top (Path): The new worker worktree.
            ticket (str): The ticket ID.
            task (str): The task ID.
            copy_name (Optional[str]): The name of the copy of a hand-off that no longer applies. Defaults to
                ``PREVIOUS_PATCH_FILE``.

        Returns:
            Optional[JsonTypes.Object]: ``None`` when the task has no pending hand-off with a change, else whether it
            was applied, the hand-off's patch and its files; when it was not applied, the copy of the patch for the
            worker to read and the reason.
        """
        patch = self._pending(top, ticket, task)
        if not patch.is_file() or not patch.stat().st_size:
            self.logger.debug("No pending hand-off of %s to continue.", task)
            return None
        before = self.trees.snapshot(top)
        apply = ["apply", "--binary", "--whitespace=nowarn"]
        if self.git.command(top, *apply, "--check", str(patch), check=False)[0] != 0:
            copy = self.git.git_dir(top) / (copy_name or self.PREVIOUS_PATCH_FILE)
            shutil.copyfile(patch, copy)
            self.logger.warning("The pending hand-off of %s no longer applies: copied to %s.", task, copy)
            return {
                self.APPLIED: False,
                "patch": str(copy),
                "reason": "The ticket's work changed under it since the earlier attempt.",
            }
        self.git.command(top, *apply, str(patch))
        files = sorted(set(self.trees.changed_names(top, before, self.trees.snapshot(top))))
        self.logger.info("Continued %s from its pending hand-off: %d files.", task, len(files))
        return {self.APPLIED: True, "patch": str(patch), "files": list(files)}
