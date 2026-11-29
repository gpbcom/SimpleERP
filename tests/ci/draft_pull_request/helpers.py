from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple, cast

# Third-party imports
from pydantic import JsonValue

# First-party imports
from tests.ci.draft_pull_request.drafting import Drafting

REPO = "gpbcom/SimpleERP"
BRANCH = "agent/ticket-314"
BASE = "develop"
OTHER_SHA = "b" * 40
SCREENSHOT = "docs/specs/02-functional/f99-x/images/s-f99-01.png"
PLACEHOLDERS = [
    "issue",
    "problem",
    "changes",
    "acceptance",
    "verified_commit",
    "commands",
    "known_limits",
    "review",
    "screenshots",
    "ci",
]
SCENARIOS = ["fresh", "existing", "labelled", "checkpoint", "frontend", "diverged", "failed", "closed"]
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json: the branch head and its pull requests.
# Every call is logged, with the content of its --body-file read at call time.
import json, os, subprocess, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
body = None
if "--body-file" in args:
    body = Path(args[args.index("--body-file") + 1]).read_text()
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps({"args": args, "body": body}) + "\n")
prs = world["prs"]

def value_of(flag):
    return args[args.index(flag) + 1]

def answer(value):
    if "--jq" not in args:
        print(value if isinstance(value, str) else json.dumps(value))
        return
    out = subprocess.run(["jq", "-r", value_of("--jq")], input=json.dumps(value), capture_output=True, text=True)
    sys.stdout.write(out.stdout)
    sys.exit(out.returncode)

def save():
    (here / "world.json").write_text(json.dumps(world))

if args[0] == "api" and "/git/ref/heads/" in args[1]:
    answer({"object": {"sha": world["remote_head"]}})
elif args[:2] == ["pr", "view"]:
    pr = prs.get(args[2])
    if pr is None:
        print("no pull request found", file=sys.stderr)
        sys.exit(1)
    answer({"number": int(args[2]), **pr})
elif args[:2] == ["pr", "list"]:
    found = [{"number": int(n), "isDraft": p["isDraft"], "labels": p["labels"]} for n, p in prs.items()
             if p["headRefName"] == value_of("--head") and p["state"] == "OPEN"]
    answer(found)
elif args[:2] == ["pr", "create"]:
    number = str(world.get("next", 101))
    prs[number] = {"state": "OPEN", "headRefName": value_of("--head"), "isDraft": "--draft" in args, "labels": []}
    save()
    print("https://github.com/" + value_of("-R") + "/pull/" + number)
elif args[:2] == ["pr", "edit"]:
    if "--remove-label" in args:
        label = value_of("--remove-label")
        prs[args[2]]["labels"] = [x for x in prs[args[2]]["labels"] if x["name"] != label]
        save()
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def pull_request(
    state: str = "OPEN", branch: str = BRANCH, draft: bool = True, labels: Tuple[str, ...] = ()
) -> Dict[str, JsonValue]:
    """Return one pull request of the stand-in GitHub."""
    named: List[JsonValue] = [{"name": label} for label in labels]
    return {"state": state, "headRefName": branch, "isDraft": draft, "labels": named}


def a_world(*numbered: Tuple[int, Dict[str, JsonValue]]) -> Dict[str, JsonValue]:
    """Return a GitHub whose branch head is the verified commit, holding these pull requests."""
    prs: Dict[str, JsonValue] = {str(number): pr for number, pr in numbered}
    return {"remote_head": "verified", "prs": prs}


def a_verification(**changes: JsonValue) -> Dict[str, JsonValue]:
    """Return a Passed verification of the checkout's commit, with ``changes`` applied."""
    checks: List[JsonValue] = [
        {"name": "tests", "command": "uv run pytest tests -n 2", "exit_code": 0, "evidence": "reports/pytest.xml"},
        {"name": "lint", "command": "uv run ruff check backend", "exit_code": 0, "evidence": "reports/ruff.txt"},
    ]
    base: Dict[str, JsonValue] = {
        "ticket": 314,
        "candidate_commit": "HEAD",
        "cycle": 0,
        "state": "Passed",
        "verdict": "PASS",
        "checks": checks,
    }
    return {**base, **changes}


def a_summary(**changes: JsonValue) -> Dict[str, JsonValue]:
    """Return the release engineer's summary, with ``changes`` applied."""
    changed: List[JsonValue] = ["Added the invoice export.", "Wired the export to the queue."]
    acceptance: List[JsonValue] = [
        {"criterion": "An export lists every invoice.", "result": "passed"},
        {"criterion": "An empty month exports nothing.", "result": "passed"},
    ]
    limits: List[JsonValue] = ["Exports over 10000 rows are cut."]
    base: Dict[str, JsonValue] = {
        "title": "T9.01: Invoice export",
        "issue": 314,
        "problem": "Accountants cannot get invoices out of the system.",
        "changes": changed,
        "acceptance": acceptance,
        "known_limits": limits,
        "review": "Read the export service first, then its API route.",
    }
    return {**base, **changes}


def git(folder: Path, *args: str) -> str:
    """Run git in ``folder`` and return its output."""
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t"}
    env["GIT_COMMITTER_EMAIL"] = "t@t"
    done = subprocess.run(["git", *args], cwd=folder, env=env, capture_output=True, text=True, check=True)
    return done.stdout.strip()


def a_checkout(folder: Path) -> str:
    """Make a git repository holding a screenshot of the specification, and return its HEAD commit."""
    folder.mkdir()
    git(folder, "init", "-q", "-b", BRANCH)
    shot = folder / SCREENSHOT
    shot.parent.mkdir(parents=True)
    shot.write_bytes(b"\x89PNG\r\n\x1a\n")
    (folder / "README.md").write_text("# Project\n", encoding="utf-8")
    git(folder, "add", "-A")
    git(folder, "commit", "-q", "-m", "The verified commit")
    return git(folder, "rev-parse", "HEAD")


def run_draft(
    tmp_path: Path,
    world: Dict[str, JsonValue],
    *args: str,
    verification: Optional[Dict[str, JsonValue]] = None,
    summary: Optional[Dict[str, JsonValue]] = None,
    checkpoint: Optional[Dict[str, JsonValue]] = None,
    template: Optional[str] = None,
    body_file: Optional[Path] = None,
) -> Drafting:
    """Run ``draft_pull_request.py`` in a fresh checkout with the stand-in gh over ``world``.

    A ``candidate_commit`` of ``HEAD`` and a ``remote_head`` of ``verified`` stand for the checkout's own commit.
    The body file and the JSON inputs sit in ``inputs/``, outside the checkout.
    """
    checkout = tmp_path / "checkout"
    sha = a_checkout(checkout)
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    fresh = {**world, "remote_head": sha if world["remote_head"] == "verified" else world["remote_head"]}
    (bin_dir / "world.json").write_text(json.dumps(fresh), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    checked = dict(verification if verification is not None else a_verification())
    if checked.get("candidate_commit") == "HEAD":
        checked["candidate_commit"] = sha
    paths = {"verification": checked, "summary": summary if summary is not None else a_summary()}
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "draft_pull_request.py"
    command = [sys.executable, str(script), "--repo", REPO, "--branch", BRANCH, "--base", BASE]
    for name, content in paths.items():
        (inputs / f"{name}.json").write_text(json.dumps(content), encoding="utf-8")
        command += [f"--{name}", str(inputs / f"{name}.json")]
    target = body_file if body_file is not None else inputs / "body.md"
    command += ["--body-file", str(target)]
    if checkpoint is not None:
        (inputs / "checkpoint.json").write_text(json.dumps(checkpoint), encoding="utf-8")
        command += ["--checkpoint", str(inputs / "checkpoint.json")]
    if template is not None:
        (inputs / "template.md").write_text(template, encoding="utf-8")
        command += ["--template", str(inputs / "template.md")]
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
    result = subprocess.run(command + list(args), cwd=checkout, env=env, capture_output=True, text=True, check=False)
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    logged = [cast(Dict[str, JsonValue], json.loads(line)) for line in lines]
    calls = [cast(List[str], entry["args"]) for entry in logged]
    bodies = [str(entry["body"]) for entry in logged if entry["body"] is not None]
    status = git(checkout, "status", "--porcelain")
    return Drafting(result, calls, bodies, sha, status, git(checkout, "rev-parse", "HEAD"))


def run_scenario(tmp_path: Path, name: str) -> Drafting:
    """Run one of the ``SCENARIOS`` the agents' limits must hold in."""
    world = a_world()
    args: List[str] = []
    verification: Optional[Dict[str, JsonValue]] = None
    checkpoint: Optional[Dict[str, JsonValue]] = None
    match name:
        case "existing":
            world = a_world((12, pull_request()))
        case "labelled":
            world = a_world((12, pull_request(labels=("automerge",))))
        case "checkpoint":
            world = a_world((57, pull_request()))
            checkpoint = {"draft_pull_request": 57}
        case "frontend":
            args = ["--frontend", "--screenshot", SCREENSHOT]
        case "diverged":
            world = {**a_world(), "remote_head": OTHER_SHA}
        case "failed":
            verification = a_verification(state="Failed", verdict="FAIL")
        case "closed":
            world = a_world((57, pull_request(state="CLOSED")))
            checkpoint = {"draft_pull_request": 57}
    return run_draft(tmp_path, world, *args, verification=verification, checkpoint=checkpoint)
