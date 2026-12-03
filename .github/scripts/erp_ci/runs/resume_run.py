from __future__ import annotations

# Standard library imports
import json
import subprocess
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes
from erp_ci.runs.models.exceptions import SEResumeCheckpointBroken
from erp_ci.runs.models.resume_decision import ResumeDecision


class ResumeRun:
    """The resume decision of one interrupted run.

    Attributes:
        EXIT_OK (int): The exit code when the run resumes.
        EXIT_REFUSED (int): The exit code when the run cannot resume.
        EXIT_BROKEN (int): The exit code when the checkpoint is unreadable or incomplete.
        REQUIRED (Tuple[str, ...]): The fields every checkpoint holds.
        RESUMABLE (Tuple[str, ...]): The states a run resumes from.
        STAGES (Dict[str, str]): The stage a rerun resumes at, by last finished stage.
        checkpoint_path (str): The checkpoint file.
        remote (str): The remote whose branches are checked.
        errors (List[str]): The reasons the run is refused.
        logger (Logger): Logger instance.

    Notes:
        The checkpoint (E-F25-23) is a JSON file. The decision checks that every commit it records is still on its
        remote branch, then names the stage the rerun resumes at.

        **Only read-only git commands run**, so the checkout is left unchanged. It must have its remote branches
        fetched.
    """

    EXIT_OK: ClassVar[int] = 0
    EXIT_REFUSED: ClassVar[int] = 1
    EXIT_BROKEN: ClassVar[int] = 3
    REQUIRED: ClassVar[Tuple[str, ...]] = (
        "worker_branches",
        "integration_branch",
        "candidate_commit",
        "stage",
        "state",
    )
    RESUMABLE: ClassVar[Tuple[str, ...]] = ("active", "interrupted")
    STAGES: ClassVar[Dict[str, str]] = {
        "started": "workers",
        "workers_done": "integration",
        "integrated": "verification",
        "verified": "pull_request",
        "pull_request_open": "pull_request",
    }

    def __init__(self, checkpoint_path: str, remote: str = "origin", logger: Optional[Logger] = None) -> None:
        """Initialise the decision.

        Args:
            checkpoint_path (str): The checkpoint file.
            remote (str): The remote whose branches are checked.
            logger (Optional[Logger]): Logger instance.
        """
        self.checkpoint_path = checkpoint_path
        self.remote = remote
        self.errors: List[str] = []
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self) -> JsonTypes.Object:
        """Read and check the checkpoint.

        Returns:
            JsonTypes.Object: The checkpoint.

        Raises:
            SEResumeCheckpointBroken: When the file cannot be read, is not a JSON object, or lacks a field.
        """
        self.logger.debug("Loading the checkpoint %s.", self.checkpoint_path)
        try:
            with open(self.checkpoint_path, encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, json.JSONDecodeError) as error:
            self.logger.error("The checkpoint %s cannot be read.", self.checkpoint_path)
            raise SEResumeCheckpointBroken(
                f"Cannot read the checkpoint {self.checkpoint_path}: {type(error).__name__}."
            ) from error
        if not isinstance(data, dict):
            self.logger.error("The checkpoint %s is not a JSON object.", self.checkpoint_path)
            raise SEResumeCheckpointBroken(f"Invalid checkpoint {self.checkpoint_path}. Must be a JSON object.")
        missing = [name for name in self.REQUIRED if name not in data]
        if missing:
            self.logger.error("The checkpoint %s lacks %d fields.", self.checkpoint_path, len(missing))
            raise SEResumeCheckpointBroken(
                f"Invalid checkpoint {self.checkpoint_path}. Missing fields: {', '.join(missing)}."
            )
        if data["stage"] not in self.STAGES:
            self.logger.error("The checkpoint %s has an unknown stage.", self.checkpoint_path)
            raise SEResumeCheckpointBroken(
                f"Invalid stage: {data['stage']!r}. Must be one of {', '.join(self.STAGES)}."
            )
        if not isinstance(data["worker_branches"], list):
            self.logger.error("The checkpoint %s has no list of worker branches.", self.checkpoint_path)
            raise SEResumeCheckpointBroken("Invalid worker_branches. Must be a list.")
        return data

    def _git(self, *args: str) -> subprocess.CompletedProcess[str]:
        """Run one read-only git command in the working folder.

        Args:
            *args (str): The git arguments.

        Returns:
            subprocess.CompletedProcess[str]: The finished command.
        """
        return subprocess.run(["git", *args], capture_output=True, text=True, check=False)

    def _head(self, branch: str) -> Optional[str]:
        """Return the head of a remote branch.

        Args:
            branch (str): The branch name, without the remote.

        Returns:
            Optional[str]: The commit, or ``None`` when the branch is gone.
        """
        self.logger.debug("Reading the head of %s on %s.", branch, self.remote)
        result = self._git("rev-parse", "--verify", "--quiet", f"refs/remotes/{self.remote}/{branch}^{{commit}}")
        return result.stdout.strip() if result.returncode == 0 else None

    def _on_branch(self, commit: str, branch: str) -> bool:
        """Tell whether a commit is an ancestor of a remote branch.

        Args:
            commit (str): The commit.
            branch (str): The branch name, without the remote.

        Returns:
            bool: ``True`` when the branch exists and holds the commit.
        """
        self.logger.debug("Checking that %s is on %s.", commit, branch)
        if self._head(branch) is None:
            return False
        result = self._git("merge-base", "--is-ancestor", commit, f"refs/remotes/{self.remote}/{branch}")
        return result.returncode == 0

    def _check_workers(self, workers: List[JsonTypes.Value]) -> None:
        """Record each worker commit that is no longer on its branch.

        Args:
            workers (List[JsonTypes.Value]): The ``worker_branches`` of the checkpoint.

        Raises:
            SEResumeCheckpointBroken: When an entry is not a branch with its commits.
        """
        for worker in workers:
            if not isinstance(worker, dict):
                self.logger.error("A worker branch entry is not an object.")
                raise SEResumeCheckpointBroken("Invalid worker_branches. Each entry must be an object.")
            role, branch, commits = worker.get("role"), worker.get("branch"), worker.get("commits")
            if not isinstance(branch, str) or not isinstance(commits, list):
                self.logger.error("A worker branch entry lacks its branch or its commits.")
                raise SEResumeCheckpointBroken("Invalid worker_branches. Each entry needs a branch and its commits.")
            for commit in commits:
                if not self._on_branch(str(commit), branch):
                    self.logger.debug("Commit %s of the %s is gone from %s.", commit, role, branch)
                    self.errors.append(
                        f"Commit {commit} of the {role} is not on {self.remote}/{branch}. "  # noqa: E501
                        "The branch was rewritten or deleted."
                    )

    def _stage(self, data: JsonTypes.Object) -> str:
        """Return the stage the rerun resumes at.

        Args:
            data (JsonTypes.Object): The checkpoint.

        Returns:
            str: The stage.
        """
        self.logger.debug("Computing the stage to resume from.")
        stage = str(data["stage"])
        if stage == "verified":
            verified = data.get("verified_commit")
            head = self._head(str(data["integration_branch"]))
            return "pull_request" if verified and verified == head else "verification"
        return self.STAGES[stage]

    ############################
    # Publicly Exposed Methods #
    ############################

    def decide(self) -> ResumeDecision:
        """Decide where the run resumes, or why it cannot.

        Returns:
            ResumeDecision: The exit code (``EXIT_OK``, ``EXIT_REFUSED`` or ``EXIT_BROKEN``), the lines of stdout and
                the lines of stderr.
        """
        try:
            data = self._load()
            state = str(data["state"]).lower()
            if state not in self.RESUMABLE:
                self.logger.info("The run is %s, so it is not resumed.", state)
                return ResumeDecision(self.EXIT_REFUSED, [], [f"Cannot resume a run whose state is {state}."])
            workers = data["worker_branches"]
            if isinstance(workers, list):
                self._check_workers(workers)
        except SEResumeCheckpointBroken as error:
            self.logger.info("The checkpoint %s is broken.", self.checkpoint_path)
            return ResumeDecision(self.EXIT_BROKEN, [], [str(error)])
        candidate = str(data["candidate_commit"] or "")
        branch = str(data["integration_branch"])
        if candidate and not self._on_branch(candidate, branch):
            self.errors.append(f"Candidate commit {candidate} is not on {self.remote}/{branch}.")
        if self.errors:
            self.logger.info("The run is refused for %d reasons.", len(self.errors))
            return ResumeDecision(self.EXIT_REFUSED, [], list(self.errors))
        pull_request = data.get("draft_pull_request")
        stage = self._stage(data)
        self.logger.info("The run resumes at %s.", stage)
        output = [
            f"resume_at={stage}",
            f"pull_request={'' if pull_request is None else pull_request}",
            f"candidate_commit={candidate}",
        ]
        return ResumeDecision(self.EXIT_OK, output, [])
