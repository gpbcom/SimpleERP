from __future__ import annotations

# Standard library imports
import subprocess
from datetime import UTC, datetime
from logging import Logger, getLogger
from pathlib import Path
from types import ModuleType
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.hooks.harness_script_loader import HarnessScriptLoader
from erp_harness.hooks.models.pre_tool_use_decision import PreToolUseDecision
from erp_harness.hooks.models.write_target import WriteTarget
from erp_harness.hooks.pre_tool_use_guard import PreToolUseGuard


class OwnershipGuard(PreToolUseGuard):
    """The PreToolUse guard on file writes: a team worker writes only the files its role owns (BR-F25-22).

    Attributes:
        WRITE_TOOLS (Tuple[str, ...]): The tools that write a file.
        RECORD_MODULE (str): The name the worker record module is loaded under.
        record_path (Path): The worker record script, ``.claude/scripts/team/worker_record.py``.
        loader (HarnessScriptLoader): Loads the worker record script.
        logger (Logger): Logger instance.

    Notes:
        - In a worktree that holds a worker marker (UC-F25-31, step 4), a write outside the worker's worktree or to a
          file the role does not own is refused, and recorded as a blocker in the role's ``blockers.json`` (error
          flow 4e).
        - **Without a marker it lets every write through**: outside team mode it never blocks.
    """

    WRITE_TOOLS: ClassVar[Tuple[str, ...]] = ("Write", "Edit", "MultiEdit", "NotebookEdit")
    RECORD_MODULE: ClassVar[str] = "worker_record"

    def __init__(
        self, record_path: Path, loader: Optional[HarnessScriptLoader] = None, logger: Optional[Logger] = None
    ) -> None:
        """Create the guard.

        Args:
            record_path (Path): The worker record script.
            loader (Optional[HarnessScriptLoader]): Loads the worker record script. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.record_path = record_path
        self.loader = loader if loader else HarnessScriptLoader()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _top_above(self, folder: Path) -> Optional[Path]:
        """Return the git top of the nearest existing folder at or above a folder.

        Args:
            folder (Path): The folder.

        Returns:
            Optional[Path]: The resolved top, or ``None`` outside a repository.
        """
        existing = folder
        while not existing.exists() and existing != existing.parent:
            existing = existing.parent
        result = subprocess.run(
            ["git", "-C", str(existing), "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False
        )
        if result.returncode != 0 or not result.stdout.strip():
            return None
        return Path(result.stdout.strip()).resolve()

    def _target_of(self, payload: Dict[str, object]) -> Optional[WriteTarget]:
        """Return the file a tool call writes.

        Args:
            payload (Dict[str, object]): The PreToolUse payload.

        Returns:
            Optional[WriteTarget]: The tool, the written path and the working folder, or ``None`` when it is no write.
        """
        tool = payload.get("tool_name")
        tool_input = payload.get("tool_input")
        if tool not in self.WRITE_TOOLS or not isinstance(tool_input, dict):
            return None
        key = "notebook_path" if tool == "NotebookEdit" else "file_path"
        raw = tool_input.get(key)
        if not isinstance(raw, str) or not raw:
            return None
        cwd = Path(str(payload.get("cwd") or ".")).resolve()
        path = Path(raw)
        return WriteTarget(str(tool), (path if path.is_absolute() else cwd / path), cwd)

    def _record_blocker(self, record: ModuleType, top: Path, marker: Dict[str, str], entry: Dict[str, object]) -> None:
        """Append a refused write to the role's ``blockers.json``, and go on whatever happens.

        Args:
            record (ModuleType): The worker record module.
            top (Path): The top of the worker's worktree.
            marker (Dict[str, str]): The worker marker: its ticket and its role.
            entry (Dict[str, object]): The blocker.
        """
        ticket = str(marker.get("ticket", ""))
        role = str(marker.get("role", ""))
        try:
            record.append_entry(record.blockers_path(top, ticket, role), entry)
        except (OSError, ValueError) as error:
            self.logger.info("The blocker of %s was not recorded (%s).", role, type(error).__name__)

    def _judge(
        self, record: ModuleType, top: Path, marker: Dict[str, str], target: WriteTarget
    ) -> Optional[PreToolUseDecision]:
        """Return the refusal of a write by a marked worker.

        Args:
            record (ModuleType): The worker record module.
            top (Path): The top of the worker's worktree.
            marker (Dict[str, str]): The worker marker: its ticket and its role.
            target (WriteTarget): The write.

        Returns:
            Optional[PreToolUseDecision]: The refusal, or ``None`` when the role owns the file.
        """
        ticket = str(marker.get("ticket", ""))
        role = str(marker.get("role", ""))
        path = target.path
        owner: Optional[str] = None
        shown = str(path)
        try:
            relative = path.resolve().relative_to(top).as_posix()
        except ValueError:
            reason = f"{path} is outside the worktree of {role}, which writes only its own files (BR-F25-22)."
        else:
            shown = relative
            try:
                team = record.load_team(top, ticket)
            except (record.TeamRecordError, OSError, ValueError):
                return PreToolUseDecision(
                    "deny", f"The team record of {ticket} cannot be read, so {relative} is not written (BR-F25-22)."
                )
            ownership = team.get("ownership")
            if not isinstance(ownership, dict) or role not in ownership:
                return PreToolUseDecision(
                    "deny", f"The team record of {ticket} has no files for {role}, so {relative} is not written."
                )
            owner = record.owner_of(relative, ownership)
            if owner == role:
                return None
            if owner:
                reason = f"{relative} belongs to {owner}, not to {role} (BR-F25-22). Record it as a blocker."
            else:
                reason = f"No role owns {relative}, so {role} does not write it (BR-F25-22). Record it as a blocker."
        entry: Dict[str, object] = {
            "file": shown,
            "tool": target.tool,
            "owner": owner,
            "at": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        self._record_blocker(record, top, marker, entry)
        return PreToolUseDecision("deny", reason)

    ############################
    # Publicly Exposed Methods #
    ############################

    def decide(self, payload: Dict[str, object]) -> Optional[PreToolUseDecision]:
        """Judge one write of a tool call.

        Args:
            payload (Dict[str, object]): The PreToolUse payload: ``tool_name``, ``tool_input`` and ``cwd``.

        Returns:
            Optional[PreToolUseDecision]: A ``deny`` decision, or ``None`` to let the write through.
        """
        target = self._target_of(payload)
        if target is None:
            return None
        record = self.loader.load(self.record_path, self.RECORD_MODULE, register=True)
        candidates: List[Optional[Path]] = [self._top_above(target.path.parent), self._top_above(target.cwd)]
        for top in candidates:
            if top is None:
                continue
            marker = record.read_marker(top)
            if marker:
                decision = self._judge(record, top, marker, target)
                self.logger.info("Judged a write of a marked worker: %s.", decision.decision if decision else "allow")
                return decision
        return None
