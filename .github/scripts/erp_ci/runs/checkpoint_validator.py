from __future__ import annotations

# Standard library imports
import math
import re
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Sequence, Tuple, cast

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.runs.models.exceptions import SECheckpointRefused


class CheckpointValidator:
    """Validate a run checkpoint, and the change of a stored one.

    Attributes:
        STAGES (Tuple[str, ...]): The last stage finished.
        STATES (Tuple[str, ...]): The lifecycle states of a checkpoint.
        ENDED (Tuple[str, ...]): The states in which a checkpoint never changes.
        STOP_CAUSES (Tuple[str, ...]): Why a run stopped.
        FIELDS (Tuple[str, ...]): Every field of a checkpoint, and no other is allowed.
        METRICS (Tuple[str, ...]): The metrics, each added up across resumes.
        COUNTERS (Tuple[str, ...]): The metrics that are whole numbers.
        COMMIT (str): The pattern of a commit identifier.
        repo (str): The repository, ``owner/name``.
        issue (int): The issue number.
        logger (Logger): Logger instance.
    """

    STAGES: ClassVar[Tuple[str, ...]] = ("started", "workers_done", "integrated", "verified", "pull_request_open")
    STATES: ClassVar[Tuple[str, ...]] = ("queued", "active", "interrupted", "finished", "abandoned")
    ENDED: ClassVar[Tuple[str, ...]] = ("finished", "abandoned")
    STOP_CAUSES: ClassVar[Tuple[str, ...]] = ("none", "lost_runner", "timeout", "turn_limit", "budget")
    FIELDS: ClassVar[Tuple[str, ...]] = (
        "run",
        "repository",
        "issue",
        "starting_commit",
        "worker_branches",
        "integration_branch",
        "candidate_commit",
        "stage",
        "verified_commit",
        "draft_pull_request",
        "stop_cause",
        "metrics",
        "saved_at",
        "state",
        "owner",
    )
    METRICS: ClassVar[Tuple[str, ...]] = ("elapsed_s", "ai_cost_usd", "repair_cycles", "maintainer_interventions")
    COUNTERS: ClassVar[Tuple[str, ...]] = ("repair_cycles", "maintainer_interventions")
    COMMIT: ClassVar[str] = r"[0-9a-f]{40}"

    def __init__(self, repo: str, issue: int, logger: Optional[Logger] = None) -> None:
        """Keep the repository and the issue a checkpoint must name.

        Args:
            repo (str): The repository, ``owner/name``.
            issue (int): The issue number.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.issue = issue
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _commit(self, field: str, value: JsonTypes.Value, optional: bool) -> Optional[str]:
        """Validate a commit identifier.

        Args:
            field (str): The field name, for the message.
            value (JsonTypes.Value): The value to check.
            optional (bool): Whether None is allowed.

        Returns:
            Optional[str]: The commit, or None when optional and absent.

        Raises:
            SECheckpointRefused: When the value is not 40 lowercase hexadecimal characters.
        """
        self.logger.debug("Checking the commit %s.", field)
        if value is None and optional:
            return None
        if not isinstance(value, str) or not re.fullmatch(self.COMMIT, value):
            self.logger.error("Invalid %s: not a commit.", field)
            raise SECheckpointRefused(f"Invalid {field}: {value!r}. Must be 40 lowercase hexadecimal characters.")
        return value

    def _text(self, field: str, value: JsonTypes.Value, optional: bool = False) -> Optional[str]:
        """Validate a non-empty string.

        Args:
            field (str): The field name, for the message.
            value (JsonTypes.Value): The value to check.
            optional (bool): Whether None is allowed.

        Returns:
            Optional[str]: The stripped string, or None when optional and absent.

        Raises:
            SECheckpointRefused: When the value is not a non-empty string.
        """
        self.logger.debug("Checking the text %s.", field)
        if value is None and optional:
            return None
        if not isinstance(value, str) or not value.strip():
            self.logger.error("Invalid %s: not a text.", field)
            raise SECheckpointRefused(f"Invalid {field}: {value!r}. Must be a non-empty string.")
        return value.strip()

    def _choice(self, field: str, value: JsonTypes.Value, choices: Sequence[str]) -> str:
        """Validate a member of an enum.

        Args:
            field (str): The field name, for the message.
            value (JsonTypes.Value): The value to check.
            choices (Sequence[str]): The allowed values.

        Returns:
            str: The value.

        Raises:
            SECheckpointRefused: When the value is not one of the choices.
        """
        self.logger.debug("Checking the choice %s.", field)
        if not isinstance(value, str) or value not in choices:
            self.logger.error("Invalid %s: not one of the choices.", field)
            raise SECheckpointRefused(f"Invalid {field}: {value!r}. Must be one of {', '.join(choices)}.")
        return value

    def _workers(self, value: JsonTypes.Value) -> List[JsonTypes.Object]:
        """Validate the worker branches.

        Args:
            value (JsonTypes.Value): The value to check.

        Returns:
            List[JsonTypes.Object]: The branches, each with its role, branch and commits.

        Raises:
            SECheckpointRefused: When the list or one of its entries is invalid.
        """
        self.logger.debug("Checking the worker branches.")
        if not isinstance(value, list):
            self.logger.error("Invalid worker_branches: not a list.")
            raise SECheckpointRefused(f"Invalid worker_branches: {value!r}. Must be a list.")
        workers: List[JsonTypes.Object] = []
        for entry in value:
            if not isinstance(entry, dict) or set(entry) != {"role", "branch", "commits"}:
                self.logger.error("Invalid worker_branches: an entry lacks its role, branch or commits.")
                raise SECheckpointRefused(
                    f"Invalid worker_branches: {entry!r}. Must hold a role, a branch and commits."
                )
            commits = entry["commits"]
            if not isinstance(commits, list):
                self.logger.error("Invalid worker_branches commits: not a list.")
                raise SECheckpointRefused(f"Invalid worker_branches commits: {commits!r}. Must be a list.")
            workers.append(
                {
                    "role": self._text("worker_branches role", entry["role"]),
                    "branch": self._text("worker_branches branch", entry["branch"]),
                    "commits": [self._commit("worker_branches commit", commit, False) for commit in commits],
                }
            )
        return workers

    def _metrics(self, value: JsonTypes.Value) -> JsonTypes.Object:
        """Validate the metrics.

        Args:
            value (JsonTypes.Value): The value to check.

        Returns:
            JsonTypes.Object: The four metrics.

        Raises:
            SECheckpointRefused: When a metric is missing, unknown, negative or not a number.
        """
        self.logger.debug("Checking the metrics.")
        if not isinstance(value, dict) or set(value) != set(self.METRICS):
            self.logger.error("Invalid metrics: not the expected counters.")
            raise SECheckpointRefused(f"Invalid metrics: {value!r}. Must hold {', '.join(self.METRICS)}.")
        for name in self.METRICS:
            number = value[name]
            whole = name in self.COUNTERS
            kind = int if whole else (int, float)
            if isinstance(number, bool) or not isinstance(number, kind) or not math.isfinite(number) or number < 0:
                self.logger.error("Invalid metrics %s: not a number of 0 or more.", name)
                raise SECheckpointRefused(f"Invalid metrics {name}: {number!r}. Must be a number of 0 or more.")
        return dict(value)

    ############################
    # Publicly Exposed Methods #
    ############################

    def validate(self, data: JsonTypes.Value, require_saved_at: bool) -> JsonTypes.Object:
        """Validate a whole checkpoint.

        Args:
            data (JsonTypes.Value): The decoded checkpoint.
            require_saved_at (bool): Whether ``saved_at`` must be present, as in a stored checkpoint.

        Returns:
            JsonTypes.Object: The checkpoint, normalised.

        Raises:
            SECheckpointRefused: When a field is missing, unknown or invalid.
        """
        if not isinstance(data, dict):
            self.logger.error("Invalid checkpoint: not a JSON object.")
            raise SECheckpointRefused(f"Invalid checkpoint: {data!r}. Must be a JSON object.")
        required = [name for name in self.FIELDS if name != "saved_at" or require_saved_at]
        missing = [name for name in required if name not in data]
        unknown = [name for name in data if name not in self.FIELDS]
        if missing or unknown:
            self.logger.error("Invalid fields: %d missing and %d unknown.", len(missing), len(unknown))
            raise SECheckpointRefused(
                f"Invalid fields: missing {missing}, unknown {unknown}. Must match the checkpoint."
            )
        issue = data["issue"]
        if isinstance(issue, bool) or not isinstance(issue, int) or issue != self.issue:
            self.logger.error("Invalid issue: not the issue of the run.")
            raise SECheckpointRefused(f"Invalid issue: {issue!r}. Must be {self.issue}.")
        if data["repository"] != self.repo:
            self.logger.error("Invalid repository: not the repository of the run.")
            raise SECheckpointRefused(f"Invalid repository: {data['repository']!r}. Must be {self.repo}.")
        pull_request = data["draft_pull_request"]
        if pull_request is not None and (
            isinstance(pull_request, bool) or not isinstance(pull_request, int) or pull_request < 1
        ):
            self.logger.error("Invalid draft_pull_request: not a number or null.")
            raise SECheckpointRefused(f"Invalid draft_pull_request: {pull_request!r}. Must be a number or null.")
        saved_at = data.get("saved_at", "")
        if not isinstance(saved_at, str):
            self.logger.error("Invalid saved_at: not a string.")
            raise SECheckpointRefused(f"Invalid saved_at: {saved_at!r}. Must be a string.")
        self.logger.debug("Validating the checkpoint of run %s.", data["run"])
        return {
            "run": self._text("run", data["run"]),
            "repository": self.repo,
            "issue": issue,
            "starting_commit": self._commit("starting_commit", data["starting_commit"], False),
            "worker_branches": list(self._workers(data["worker_branches"])),
            "integration_branch": self._text("integration_branch", data["integration_branch"], True),
            "candidate_commit": self._commit("candidate_commit", data["candidate_commit"], True),
            "stage": self._choice("stage", data["stage"], self.STAGES),
            "verified_commit": self._commit("verified_commit", data["verified_commit"], True),
            "draft_pull_request": pull_request,
            "stop_cause": self._choice("stop_cause", data["stop_cause"], self.STOP_CAUSES),
            "metrics": self._metrics(data["metrics"]),
            "saved_at": saved_at,
            "state": self._choice("state", data["state"], self.STATES),
            "owner": self._text("owner", data["owner"]),
        }

    def check_invariants(self, stored: JsonTypes.Object, new: JsonTypes.Object) -> None:
        """Refuse a save that rewrites or loses what the stored checkpoint recorded.

        Args:
            stored (JsonTypes.Object): The checkpoint on GitHub.
            new (JsonTypes.Object): The checkpoint to save.

        Raises:
            SECheckpointRefused: When the stored run has ended, or the save changes the starting commit, loses a
                worker branch or commit, replaces the draft pull request or lowers a metric.
        """
        self.logger.debug("Checking the invariants of run %s.", stored["run"])
        if stored["state"] in self.ENDED:
            self.logger.error("Run %s has ended, so its checkpoint is never changed.", stored["run"])
            raise SECheckpointRefused(
                f"Run {stored['run']} is {stored['state']}. A checkpoint that has ended is never changed."
            )
        if stored["starting_commit"] != new["starting_commit"]:
            self.logger.error("The starting commit of run %s changes.", stored["run"])
            raise SECheckpointRefused("The starting commit never changes.")
        kept = {str(w["branch"]): w for w in cast(List[JsonTypes.Object], new["worker_branches"])}
        for worker in cast(List[JsonTypes.Object], stored["worker_branches"]):
            branch = str(worker["branch"])
            now = kept.get(branch)
            if now is None or now["role"] != worker["role"]:
                self.logger.error("The worker branch %s is lost.", branch)
                raise SECheckpointRefused(f"The worker branch {branch} is lost. No worker branch is dropped.")
            lost = [c for c in cast(List[str], worker["commits"]) if c not in cast(List[str], now["commits"])]
            if lost:
                self.logger.error("The worker branch %s loses %d commits.", branch, len(lost))
                raise SECheckpointRefused(f"The worker branch {branch} loses commits: {lost}. No commit is dropped.")
        pull_request = stored["draft_pull_request"]
        if pull_request is not None and new["draft_pull_request"] != pull_request:
            self.logger.error("The draft pull request of run %s is replaced.", stored["run"])
            raise SECheckpointRefused(f"The draft pull request {pull_request} is recorded. It is never replaced.")
        old_metrics = cast(Dict[str, float], stored["metrics"])
        new_metrics = cast(Dict[str, float], new["metrics"])
        for name in self.METRICS:
            if new_metrics[name] < old_metrics[name]:
                self.logger.error("The metric %s decreases.", name)
                raise SECheckpointRefused(f"The metric {name} decreases. Metrics are added up across resumes.")
