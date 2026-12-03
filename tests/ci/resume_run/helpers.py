"""Real git repositories and checkpoints to test ``.github/scripts/resume_run.py`` (UC-F25-37, BR-F25-30)."""

from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes
from tests.harness.ticket_tree.helpers import environment, git, repo_root

SCRIPT = repo_root() / ".github" / "scripts" / "resume_run.py"
INTEGRATION_BRANCH = "agent/integration"
WORKER_BRANCHES = {"backend-engineer": "agent/backend", "test-engineer": "agent/tests"}


def commit_file(clone: Path, name: str, message: str) -> str:
    """Write one file, commit it on the checked out branch and return the new commit."""
    (clone / name).write_text(f"{name}\n", encoding="utf-8")
    git(clone, "add", "-A")
    git(clone, "commit", "-q", "-m", message)
    return git(clone, "rev-parse", "HEAD")


def a_run_checkout(tmp_path: Path) -> Dict[str, str]:
    """Build a bare remote and a clone, and return the commits and the paths of the run.

    The remote holds ``main`` (the starting commit), two worker branches of two commits each and the integration
    branch, whose head is the candidate. The clone keeps only ``main`` locally, so the other branches are known
    through ``refs/remotes/origin`` alone.
    """
    remote = tmp_path / "remote.git"
    git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    clone = tmp_path / "clone"
    clone.mkdir()
    git(clone, "init", "-q", "-b", "main")
    git(clone, "remote", "add", "origin", str(remote))
    starting = commit_file(clone, "start.txt", "starting commit")
    git(clone, "push", "-q", "origin", "main")
    found: Dict[str, str] = {"remote": str(remote), "clone": str(clone), "starting": starting}
    for role, branch in WORKER_BRANCHES.items():
        git(clone, "checkout", "-q", "-b", branch, starting)
        found[f"{role}-1"] = commit_file(clone, f"{role}-1.txt", f"{role} one")
        found[f"{role}-2"] = commit_file(clone, f"{role}-2.txt", f"{role} two")
        git(clone, "push", "-q", "origin", branch)
    git(clone, "checkout", "-q", "-b", INTEGRATION_BRANCH, starting)
    for role in WORKER_BRANCHES:
        git(clone, "cherry-pick", found[f"{role}-1"], found[f"{role}-2"])
    found["candidate"] = git(clone, "rev-parse", "HEAD")
    git(clone, "push", "-q", "origin", INTEGRATION_BRANCH)
    git(clone, "checkout", "-q", "main")
    for branch in [*WORKER_BRANCHES.values(), INTEGRATION_BRANCH]:
        git(clone, "branch", "-q", "-D", branch)
    git(clone, "fetch", "-q", "origin")
    return found


def a_checkpoint(
    run: Dict[str, str],
    stage: str = "integrated",
    state: str = "interrupted",
    verified_commit: Optional[str] = None,
    draft_pull_request: Optional[int] = None,
) -> JsonTypes.Object:
    """Return the checkpoint of E-F25-23 for the run built by ``a_run_checkout``."""
    workers: List[JsonTypes.Object] = [
        {"role": role, "branch": branch, "commits": [run[f"{role}-1"], run[f"{role}-2"]]}
        for role, branch in WORKER_BRANCHES.items()
    ]
    return {
        "run": 81,
        "repository": "SimpleERP",
        "issue": 12,
        "starting_commit": run["starting"],
        "worker_branches": workers,
        "integration_branch": INTEGRATION_BRANCH,
        "candidate_commit": run["candidate"],
        "stage": stage,
        "verified_commit": verified_commit,
        "draft_pull_request": draft_pull_request,
        "stop_cause": "lost runner",
        "metrics": {"elapsed_min": 30, "cost_usd": 4.1, "repair_cycles": 0, "interventions": 0},
        "saved_at": "2026-11-16T11:12:00Z",
        "state": state,
        "owner": "Claire P.",
    }


def run_resume(tmp_path: Path, checkout: Path, checkpoint: JsonTypes.Value) -> subprocess.CompletedProcess[str]:
    """Write ``checkpoint`` (a mapping, or raw text) and run the script in ``checkout``."""
    path = tmp_path / "checkpoint.json"
    path.write_text(checkpoint if isinstance(checkpoint, str) else json.dumps(checkpoint), encoding="utf-8")
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--checkpoint", str(path), "--remote", "origin"],
        cwd=checkout,
        capture_output=True,
        text=True,
        env=environment(),
        check=False,
        timeout=60,
    )


def outputs(result: subprocess.CompletedProcess[str]) -> Dict[str, str]:
    """Return the ``key=value`` lines of the script's standard output."""
    return dict(line.split("=", 1) for line in result.stdout.splitlines() if "=" in line)


def force_push_without(run: Dict[str, str], role: str) -> None:
    """Rewrite the remote branch of ``role`` so that its last recorded commit is gone."""
    clone = Path(run["clone"])
    branch = WORKER_BRANCHES[role]
    git(clone, "checkout", "-q", "-b", branch, run["starting"])
    commit_file(clone, "other.txt", "another history")
    git(clone, "push", "-q", "--force", "origin", branch)
    git(clone, "checkout", "-q", "main")
    git(clone, "branch", "-q", "-D", branch)
    git(clone, "fetch", "-q", "origin")


def delete_remote_branch(run: Dict[str, str], role: str) -> None:
    """Delete the remote branch of ``role`` and forget its remote-tracking ref."""
    clone = Path(run["clone"])
    git(clone, "push", "-q", "origin", "--delete", WORKER_BRANCHES[role])
    git(clone, "fetch", "-q", "--prune", "origin")
