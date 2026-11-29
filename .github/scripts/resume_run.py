"""Decide where an interrupted run of the agent team resumes (UC-F25-37, BR-F25-30, D567).

Usage:
    python3 .github/scripts/resume_run.py --checkpoint <file> [--remote origin]

The checkpoint (E-F25-23) is a JSON file. The script checks that every commit it records is still on its remote
branch, then prints the stage the rerun resumes at, one ``key=value`` per line:

    resume_at=<workers|integration|verification|pull_request>
    pull_request=<number, or empty>
    candidate_commit=<sha, or empty>

Exit codes: 0 when the run resumes, 1 when it is refused (a recorded commit is gone from its branch, or the run is
finished, abandoned or queued), 3 when the checkpoint cannot be read or lacks a field. The checkout must have its
remote branches fetched. Only read-only git commands run, so the checkout is left unchanged.
"""

from __future__ import annotations

# Standard library imports
import argparse
import json
import subprocess
import sys
from typing import ClassVar, Dict, List, Optional, Sequence, Tuple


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

    def __init__(self, checkpoint_path: str, remote: str = "origin") -> None:
        """Initialise the decision.

        Args:
            checkpoint_path (str): The checkpoint file.
            remote (str): The remote whose branches are checked.
        """
        self.checkpoint_path = checkpoint_path
        self.remote = remote
        self.errors: List[str] = []

    ############################
    # Internal Helpers Methods #
    ############################

    def _load(self) -> Dict[str, object]:
        """Read and check the checkpoint.

        Returns:
            Dict[str, object]: The checkpoint.

        Raises:
            ValueError: When the file cannot be read, is not a JSON object, or lacks a field.
        """
        try:
            with open(self.checkpoint_path, encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"Cannot read the checkpoint {self.checkpoint_path}: {type(error).__name__}.") from error
        if not isinstance(data, dict):
            raise ValueError(f"Invalid checkpoint {self.checkpoint_path}. Must be a JSON object.")
        missing = [name for name in self.REQUIRED if name not in data]
        if missing:
            raise ValueError(f"Invalid checkpoint {self.checkpoint_path}. Missing fields: {', '.join(missing)}.")
        if data["stage"] not in self.STAGES:
            raise ValueError(f"Invalid stage: {data['stage']!r}. Must be one of {', '.join(self.STAGES)}.")
        if not isinstance(data["worker_branches"], list):
            raise ValueError("Invalid worker_branches. Must be a list.")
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
        if self._head(branch) is None:
            return False
        result = self._git("merge-base", "--is-ancestor", commit, f"refs/remotes/{self.remote}/{branch}")
        return result.returncode == 0

    def _check_workers(self, workers: List[object]) -> None:
        """Record each worker commit that is no longer on its branch.

        Args:
            workers (List[object]): The ``worker_branches`` of the checkpoint.

        Raises:
            ValueError: When an entry is not a branch with its commits.
        """
        for worker in workers:
            if not isinstance(worker, dict):
                raise ValueError("Invalid worker_branches. Each entry must be an object.")
            role, branch, commits = worker.get("role"), worker.get("branch"), worker.get("commits")
            if not isinstance(branch, str) or not isinstance(commits, list):
                raise ValueError("Invalid worker_branches. Each entry needs a branch and its commits.")
            for commit in commits:
                if not self._on_branch(str(commit), branch):
                    self.errors.append(
                        f"Commit {commit} of the {role} is not on {self.remote}/{branch}. "  # noqa: E501
                        "The branch was rewritten or deleted."
                    )

    def _stage(self, data: Dict[str, object]) -> str:
        """Return the stage the rerun resumes at.

        Args:
            data (Dict[str, object]): The checkpoint.

        Returns:
            str: The stage.
        """
        stage = str(data["stage"])
        if stage == "verified":
            verified = data.get("verified_commit")
            head = self._head(str(data["integration_branch"]))
            return "pull_request" if verified and verified == head else "verification"
        return self.STAGES[stage]

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self) -> int:
        """Decide, print the decision and return the exit code.

        Returns:
            int: ``EXIT_OK``, ``EXIT_REFUSED`` or ``EXIT_BROKEN``.
        """
        try:
            data = self._load()
            state = str(data["state"]).lower()
            if state not in self.RESUMABLE:
                print(f"Cannot resume a run whose state is {state}.", file=sys.stderr)
                return self.EXIT_REFUSED
            workers = data["worker_branches"]
            if isinstance(workers, list):
                self._check_workers(workers)
        except ValueError as error:
            print(str(error), file=sys.stderr)
            return self.EXIT_BROKEN
        candidate = str(data["candidate_commit"] or "")
        branch = str(data["integration_branch"])
        if candidate and not self._on_branch(candidate, branch):
            self.errors.append(f"Candidate commit {candidate} is not on {self.remote}/{branch}.")
        if self.errors:
            for reason in self.errors:
                print(reason, file=sys.stderr)
            return self.EXIT_REFUSED
        pull_request = data.get("draft_pull_request")
        print(f"resume_at={self._stage(data)}")
        print(f"pull_request={'' if pull_request is None else pull_request}")
        print(f"candidate_commit={candidate}")
        return self.EXIT_OK

    @classmethod
    def main(cls, argv: Sequence[str]) -> int:
        """Parse the command line and run the decision.

        Args:
            argv (Sequence[str]): The arguments, without the program name.

        Returns:
            int: The exit code.
        """
        parser = argparse.ArgumentParser(description="Decide where an interrupted run resumes.")
        parser.add_argument("--checkpoint", required=True, help="The checkpoint file (JSON).")
        parser.add_argument("--remote", default="origin", help="The remote whose branches are checked.")
        args = parser.parse_args(list(argv))
        return cls(args.checkpoint, args.remote).run()


if __name__ == "__main__":
    sys.exit(ResumeRun.main(sys.argv[1:]))
