from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_harness.layout.derived_files import DerivedFiles
from erp_harness.tickets.tree.git.git_trees import GitTrees
from erp_harness.tickets.tree.git.ticket_git import TicketGit
from erp_harness.tickets.tree.models.exceptions import SETicketTreeError
from erp_harness.tickets.tree.scope.plan_additions import PlanAdditions
from erp_harness.tickets.tree.scope.task_scope import TaskScope
from erp_harness.tickets.tree.state.ticket_homes import TicketHomes
from erp_harness.tickets.tree.state.ticket_states import TicketStates


class TicketIntegrator:
    """The integration of the workers' hand-offs into the ticket's home, in the order given (TKT-5, TKT-11, TKT-16).

    Attributes:
        notes (List[str]): The notes for the person, in the order they arise: the command prints them on stderr.
        git (TicketGit): Runs git.
        trees (GitTrees): Writes the trees and patches.
        states (TicketStates): Reads and writes the tickets' states.
        homes (TicketHomes): Finds the tickets' homes.
        derived (DerivedFiles): The files that belong to no ticket, redrawn after the hand-offs.
        scope (TaskScope): Judges the files of a hand-off that its task does not list.
        additions (PlanAdditions): Records the paths added to a task in ``PLAN.md`` and in 📝 Events.
        logger (Logger): Logger instance.

    Notes:
        - The hand-offs are applied in order, and the integration stops at the first conflict, with ``.rej`` files to
          resolve by hand, then ``--resolved``. The integrated worktrees are removed and the task IDs recorded.
        - **A file that another open ticket already owns is never applied nor taken as this ticket's own** (TKT-16,
          L-34): it is listed under ``refused`` with its owner, and the rest of the hand-off is integrated.
        - **A derived file belongs to no ticket** (TKT-16, TKT-29, D576): ``backend/models/importers.yaml`` and the
          graph of a container folder are never applied from a hand-off nor recorded as the ticket's own. Once every
          hand-off is in, they are written again in the shared checkout from what it holds, and listed under
          ``derived``.
        - **A hand-off's file its task does not list is judged against the plan** (TKT-19): a new path under the
          task's own folders (a fixer's new module, or its own files moved to a new sub-folder) is applied, appended
          to the task's ``files`` in ``PLAN.md`` and written in 📝 Events, listed under ``added``; a file of another
          task, or a new path outside the task's folders, is never applied and is listed under ``refused`` with its
          reason. Integrated again, an added path is the task's own and is added nothing twice (TKT-23).
    """

    def __init__(
        self,
        notes: List[str],
        git: Optional[TicketGit] = None,
        trees: Optional[GitTrees] = None,
        states: Optional[TicketStates] = None,
        homes: Optional[TicketHomes] = None,
        derived: Optional[DerivedFiles] = None,
        scope: Optional[TaskScope] = None,
        additions: Optional[PlanAdditions] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the integration.

        Args:
            notes (List[str]): The notes for the person, shared with the other parts of the command.
            git (Optional[TicketGit]): Runs git. Defaults to a new one.
            trees (Optional[GitTrees]): Writes the trees and patches. Defaults to new ones on ``git``.
            states (Optional[TicketStates]): Reads and writes the states. Defaults to new ones on ``git``.
            homes (Optional[TicketHomes]): Finds the homes. Defaults to new ones on ``git``.
            derived (Optional[DerivedFiles]): The files that belong to no ticket. Defaults to new ones.
            scope (Optional[TaskScope]): Judges a hand-off's files. Defaults to a new one on ``git`` and ``states``.
            additions (Optional[PlanAdditions]): Records the paths added. Defaults to a new one on ``states``.
            logger (Optional[Logger]): Logger instance.
        """
        self.notes = notes
        self.git = git if git else TicketGit()
        self.trees = trees if trees else GitTrees(self.git)
        self.states = states if states else TicketStates(self.git)
        self.homes = homes if homes else TicketHomes(self.git)
        self.derived = derived if derived else DerivedFiles()
        self.scope = scope if scope else TaskScope(self.git, self.states)
        self.additions = additions if additions else PlanAdditions(self.states)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def remove_worktree(self, main: Path, meta: Dict[str, object]) -> None:
        """Remove a worker worktree and its harness branch once its hand-off is integrated or obsolete.

        Args:
            main (Path): The ticket's home.
            meta (Dict[str, object]): The record of the hand-off, with its ``worktree`` and ``branch``.
        """
        path = Path(str(meta.get("worktree") or ""))
        if str(path) and path.exists() and path.resolve() != main.resolve():
            code, _ = self.git.command(main, "worktree", "remove", "--force", str(path), check=False)
            if code != 0:
                self.logger.info("Could not remove the worktree %s.", path)
                self.notes.append(f"note: could not remove the worktree {path}.")
        branch = str(meta.get("branch") or "")
        if branch.startswith(self.homes.WORKTREE_BRANCH_PREFIX) and self.git.branch_exists(main, branch):
            self.git.command(main, "branch", "-D", branch, check=False)
            self.logger.debug("Deleted the branch %s.", branch)

    def integrate(self, top: Path, ticket: str, tasks: List[str], resolved: bool) -> Tuple[Dict[str, object], int]:
        """Apply the hand-offs of the tasks to the ticket's home, in order, stopping at the first conflict.

        Args:
            top (Path): The checkout the command runs in.
            ticket (str): The ticket ID.
            tasks (List[str]): The task IDs, in task order.
            resolved (bool): Whether the conflict of the first task was resolved by hand.

        Returns:
            Tuple[Dict[str, object], int]: The tasks integrated, the conflicts, the files refused, the paths added to
            their task, the tasks left, the derived files written again and the tree of the integrated work; and 1 on
            a conflict, else 0.

        Raises:
            SETicketTreeError: When ``.rej`` files are left, or a task has no hand-off.
        """
        top = self.homes.require_home(top, ticket)
        left = self.trees.rejects(top)
        if left:
            self.logger.info("Refused integrate: %d .rej files are left.", len(left))
            raise SETicketTreeError(f"Resolve and delete these .rej files first: {', '.join(left)}.")
        folder = self.states.state_dir(top, ticket)
        state = self.states.load_state(top, ticket)
        owners = self.states.owners_of_files(top, ticket)
        done: List[object] = []
        conflicts: List[object] = []
        refused: List[object] = []
        added: List[object] = []
        remaining = list(tasks)
        containers = self.derived.container_folders(top)
        applied_names: List[str] = []
        while remaining:
            task = remaining[0]
            patch = folder / self.states.PENDING / f"{self.states.slug(task)}.patch"
            meta_path = patch.with_suffix(".json")
            if not patch.is_file():
                self.logger.info("Refused integrate: %s has no hand-off.", task)
                raise SETicketTreeError(f"No hand-off for {task}: the worker must run handoff --task {task}.")
            meta: Dict[str, object] = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
            listed = meta.get("files") or []
            statuses = [
                line.split("\t") for line in (listed if isinstance(listed, list) else []) if isinstance(line, str)
            ]
            changed = [line[1:] for line in statuses]
            listed_names = sorted({name for names in changed for name in names})
            derived = [name for name in listed_names if self.derived.is_derived(name, containers)]
            names = [name for name in listed_names if name not in derived]
            foreign: Dict[str, str] = {}
            for name in names:
                owner = self.states.owner_of(name, owners)
                if owner:
                    foreign[name] = owner
            verdict = self.scope.judge(
                top, ticket, task, statuses, {*foreign, *derived}, str(meta.get("base_tree") or "HEAD")
            )
            excluded = [f"--exclude={name}" for name in [*foreign, *derived, *verdict.refused]]
            if not resolved and patch.stat().st_size:
                apply = ["apply", "--binary", "--whitespace=nowarn", *excluded]
                code, _ = self.git.command(top, *apply, "--check", str(patch), check=False)
                if code != 0:
                    self.git.command(top, *apply, "--reject", str(patch), check=False)
                    conflicts.append({"task": task, "rejects": self.trees.rejects(top), "patch": str(patch)})
                    self.logger.info("The hand-off of %s conflicts.", task)
                    break
                self.git.command(top, *apply, str(patch))
            for name, owner in sorted(foreign.items()):
                refused.append({"task": task, "file": name, "owner": owner})
            for name, owner in sorted(verdict.refused.items()):
                refused.append({"task": task, "file": name, "owner": owner, "reason": verdict.reasons[name]})
            added.extend(self.additions.record(top, ticket, verdict.added))
            kept = [name for name in names if name not in foreign and name not in verdict.refused]
            applied = folder / self.states.APPLIED
            applied.mkdir(parents=True, exist_ok=True)
            number = len(list(applied.glob("*.patch"))) + 1
            patch.replace(applied / f"{number:03d}-{self.states.slug(task)}.patch")
            if meta_path.is_file():
                meta_path.replace(applied / f"{number:03d}-{self.states.slug(task)}.json")
            integrated = state.get("integrated")
            state["integrated"] = [*(integrated if isinstance(integrated, list) else []), task]
            paths = state.get(self.states.PATHS_KEY)
            if isinstance(paths, list):
                state[self.states.PATHS_KEY] = sorted({*paths, *kept})
            self.remove_worktree(top, meta)
            applied_names += kept
            done.append(task)
            remaining.pop(0)
            self.logger.info("Integrated %s of %s.", task, ticket)
        written: List[str] = []
        if not conflicts:
            written, notes = self.derived.refresh(top, applied_names)
            self.notes.extend(f"note: {note}" for note in notes)
            state["base"] = self.git.head(top)
            state["tree"] = self.trees.snapshot(top)
            self.trees.write_patch(top, str(state["base"]), str(state["tree"]), folder / self.states.INTEGRATED_PATCH)
        self.states.save_state(top, ticket, state)
        result: Dict[str, object] = {
            "integrated": done,
            "conflicts": conflicts,
            "refused": refused,
            "added": added,
            "remaining": remaining,
            "derived": written,
            "tree": state.get("tree") or "",
        }
        return result, 1 if conflicts else 0
