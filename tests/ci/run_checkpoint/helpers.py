from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, cast

# Third-party imports
from pydantic import JsonValue

# First-party imports
from tests.ci.run_checkpoint.stored import Stored

REPO = "gpbcom/SimpleERP"
ISSUE = 15
APP_LOGIN = "simple-erp-agents[bot]"
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over the comments of one issue, kept in world.json. It answers three calls only: the paginated
# list (its --jq applied with jq), the POST that creates a comment and the PATCH that edits one.
import json, subprocess, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
fields = {}
for flag, value in zip(args, args[1:]):
    if flag in ("-f", "-F") and "=" in value:
        key, _, raw = value.partition("=")
        fields[key] = raw
path = next((a for a in args if a.startswith("repos/")), "")
comments = world["comments"]
issue_path = "repos/" + world["repo"] + "/issues/" + str(world["issue"])


def save():
    (here / "world.json").write_text(json.dumps(world))


if args[:1] == ["api"] and "-X" not in args and path == issue_path + "/comments?per_page=100" and "--paginate" in args:
    listing = json.dumps(
        [
            {"id": c["id"], "body": c["body"], "user": {"login": c.get("login", world["app_login"])}}
            for c in comments
        ]
    )
    jq = args[args.index("--jq") + 1]
    done = subprocess.run(["jq", "-c", jq], input=listing, capture_output=True, text=True, check=True)
    print(done.stdout, end="")
elif args[:3] == ["api", "-X", "POST"] and path == issue_path + "/comments":
    world["next_id"] += 1
    comments.append({"id": world["next_id"], "body": fields["body"], "login": world["app_login"]})
    save()
    print(json.dumps({"id": world["next_id"]}))
elif args[:3] == ["api", "-X", "PATCH"] and path.startswith("repos/" + world["repo"] + "/issues/comments/"):
    number = int(path.rsplit("/", 1)[1])
    target = next(c for c in comments if c["id"] == number)
    target["body"] = fields["body"]
    save()
    print(json.dumps({"id": number}))
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def a_commit(letter: str) -> str:
    """Return a 40 character commit identifier made of ``letter``."""
    return letter * 40


def a_checkpoint(**changes: JsonValue) -> Dict[str, JsonValue]:
    """Return a valid checkpoint of run 81 with ``changes`` applied."""
    checkpoint: Dict[str, JsonValue] = {
        "run": "81",
        "repository": REPO,
        "issue": ISSUE,
        "starting_commit": a_commit("a"),
        "worker_branches": [
            {"role": "backend-engineer", "branch": "agent/81/backend", "commits": [a_commit("b"), a_commit("c")]},
            {"role": "test-engineer", "branch": "agent/81/tests", "commits": [a_commit("d")]},
        ],
        "integration_branch": None,
        "candidate_commit": None,
        "stage": "workers_done",
        "verified_commit": None,
        "draft_pull_request": None,
        "stop_cause": "none",
        "metrics": {"elapsed_s": 1800, "ai_cost_usd": 4.1, "repair_cycles": 1, "maintainer_interventions": 0},
        "saved_at": "2000-01-01T00:00:00Z",
        "state": "active",
        "owner": "claire-p",
    }
    checkpoint.update(changes)
    return checkpoint


def comment_body(checkpoint: Dict[str, JsonValue]) -> str:
    """Return the text of the comment that stores ``checkpoint``."""
    return (
        f"<!-- agent-run-checkpoint run={checkpoint['run']} -->\n"
        "Checkpoint of the agent run, saved apart from the code.\n\n"
        f"```json\n{json.dumps(checkpoint, indent=2)}\n```\n"
    )


def a_world(*comments: str) -> Dict[str, JsonValue]:
    """Return an issue holding these comment bodies, after a person's remark."""
    stored: List[JsonValue] = [{"id": 1, "body": "Please build this."}]
    for number, body in enumerate(comments, start=2):
        stored.append({"id": number, "body": body})
    return {"repo": REPO, "issue": ISSUE, "next_id": 100, "app_login": APP_LOGIN, "comments": stored}


def a_planted_world(planted: str, *comments: str) -> Dict[str, JsonValue]:
    """Return an issue like ``a_world`` with ``planted`` added, written by a user who is not the agents' App."""
    world = a_world(*comments)
    stored = cast(List[JsonValue], world["comments"])
    stored.append({"id": 50, "body": planted, "login": "mallory"})
    return world


def write_checkpoint(tmp_path: Path, checkpoint: Dict[str, JsonValue]) -> Path:
    """Write ``checkpoint`` to a file outside the checkout and return its path."""
    folder = tmp_path / "input"
    folder.mkdir(exist_ok=True)
    path = folder / "checkpoint.json"
    path.write_text(json.dumps(checkpoint), encoding="utf-8")
    return path


def git_state(checkout: Path) -> Dict[str, str]:
    """Return what git says of ``checkout``: its status, HEAD, refs, reflog and object count."""
    state: Dict[str, str] = {}
    for key, command in {
        "status": ["status", "--porcelain", "--untracked-files=all"],
        "head": ["rev-parse", "HEAD"],
        "refs": ["for-each-ref"],
        "reflog": ["reflog", "--all"],
        "objects": ["count-objects", "-v"],
    }.items():
        done = subprocess.run(["git", *command], cwd=checkout, capture_output=True, text=True, check=True)
        state[key] = done.stdout
    return state


def run_checkpoint(tmp_path: Path, world: Dict[str, JsonValue], *args: str) -> Stored:
    """Run ``run_checkpoint.py`` as the agents' App, whose login is ``APP_LOGIN``."""
    return run_checkpoint_as(tmp_path, world, APP_LOGIN, *args)


def run_checkpoint_as(tmp_path: Path, world: Dict[str, JsonValue], login: str, *args: str) -> Stored:
    """Run ``run_checkpoint.py`` in a one-commit repository with the stand-in gh over ``world``.

    ``login`` is set as ``AGENT_APP_LOGIN``, and left out of the environment when it is empty.
    """
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    checkout = tmp_path / "checkout"
    if not (checkout / ".git").exists():
        checkout.mkdir(exist_ok=True)
        for command in (
            ["init", "-q"],
            ["config", "user.email", "t@example.org"],
            ["config", "user.name", "T"],
            ["commit", "-q", "--allow-empty", "-m", "first"],
        ):
            subprocess.run(["git", *command], cwd=checkout, check=True, capture_output=True)
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "run_checkpoint.py"
    env = {key: value for key, value in os.environ.items() if key != "AGENT_APP_LOGIN"}
    env["PATH"] = f"{bin_dir}{os.pathsep}{os.environ['PATH']}"
    if login:
        env["AGENT_APP_LOGIN"] = login
    before = git_state(checkout)
    result = subprocess.run(
        [sys.executable, str(script), *args], cwd=checkout, env=env, capture_output=True, text=True, check=False
    )
    after = git_state(checkout)
    done = cast(Dict[str, JsonValue], json.loads((bin_dir / "world.json").read_text(encoding="utf-8")))
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return Stored(result, done, [cast(List[str], json.loads(line)) for line in lines], before, after)
