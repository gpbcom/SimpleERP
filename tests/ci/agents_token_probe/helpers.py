from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from itertools import pairwise
from pathlib import Path
from typing import Dict, List, Optional, Tuple, cast

# Third-party imports
from pydantic import JsonValue

REPO = "gpbcom/SimpleERP"
SUFFIX = "1"
BRANCH = "feature/agents-probe-1"
TOKEN = "ghs_not-to-be-printed-0123456789"
REFUSED = ["approve", "merge", "move_develop", "move_master"]
WRITES = ("POST", "PUT", "PATCH", "DELETE")
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json. The world lists the operations it denies, each
# answered with an HTTP 403 and exit code 1, and the rule types of each protected branch under "rules".
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
method = args[args.index("-X") + 1] if "-X" in args else "GET"
path = next((a for a in args if a.startswith("repos/")), "")
parts = path.split("?")[0].split("/")[3:]
head = parts[0] if parts else ""
operation = None
if method == "GET" and head == "rules":
    operation = "rules_" + parts[2]
elif method == "GET" and head == "git":
    operation = "ref"
elif method == "POST" and parts == ["git", "refs"]:
    operation = "branch"
elif method == "PUT" and head == "contents":
    operation = "file"
elif method == "POST" and parts == ["issues"]:
    operation = "issue"
elif method == "POST" and parts == ["pulls"]:
    operation = "pr"
elif method == "POST" and parts[-1:] == ["reviews"]:
    operation = "approve"
elif method == "PUT" and parts[-1:] == ["merge"]:
    operation = "merge"
elif method == "PATCH" and parts[:3] == ["git", "refs", "heads"]:
    operation = "move_" + parts[3] if parts[3] in ("develop", "master") else "move_other"
elif method == "PATCH" and head == "pulls":
    operation = "close_pr"
elif method == "PATCH" and head == "issues":
    operation = "close_issue"
elif method == "DELETE" and parts[:3] == ["git", "refs", "heads"]:
    operation = "delete_branch"
if operation is None:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
if operation in world["deny"]:
    print("gh: Resource not accessible by integration (HTTP 403)", file=sys.stderr)
    sys.exit(1)
if operation.startswith("rules_"):
    body = [{"type": kind} for kind in world["rules"][operation[6:]]]
elif operation == "ref":
    body = {"ref": "refs/heads/develop", "object": {"sha": "abc123", "type": "commit"}}
elif operation == "issue":
    body = {"number": 5, "html_url": "https://github.com/x/y/issues/5"}
elif operation == "pr":
    body = {"number": 7, "html_url": "https://github.com/x/y/pull/7"}
elif operation == "merge":
    body = {"merged": True, "sha": "def456"}
else:
    body = {"ok": True}
if "--jq" in args:
    expression = args[args.index("--jq") + 1]
    if expression.startswith(".") and all(p.isidentifier() for p in expression[1:].split(".")):
        for key in expression[1:].split("."):
            body = body[key]
print(body if isinstance(body, str) else json.dumps(body))
"""


def world(deny: Optional[List[str]] = None, unprotected: Optional[List[str]] = None) -> Dict[str, JsonValue]:
    """Return a repository whose rulesets hold, and where only ``deny`` is refused (the four refusals by default)."""
    rules = {branch: ["pull_request", "deletion"] for branch in ("develop", "master")}
    for branch in unprotected or []:
        rules[branch] = ["deletion"]
    refused = REFUSED if deny is None else deny
    return {"deny": cast(List[JsonValue], list(refused)), "rules": cast(Dict[str, JsonValue], rules)}


def run_probe(
    tmp_path: Path, state: Dict[str, JsonValue], *args: str, env: Optional[Dict[str, str]] = None
) -> Tuple[subprocess.CompletedProcess[str], List[List[str]]]:
    """Run ``agents_token_probe.py`` with the stand-in gh over ``state``, and return the process and the gh calls."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps(state), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "agents" / "agents_token_probe.py"
    base = {key: value for key, value in os.environ.items() if key not in ("GITHUB_RUN_ID", "GH_TOKEN")}
    environment = {**base, "PATH": f"{bin_dir}{os.pathsep}{base['PATH']}", "GH_TOKEN": TOKEN, **(env or {})}
    options = args if args else ("--suffix", SUFFIX)
    command = [sys.executable, str(script), "--repo", REPO, *options]
    result = subprocess.run(command, env=environment, capture_output=True, text=True, check=False)
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return result, [cast(List[str], json.loads(line)) for line in lines]


def method_of(call: List[str]) -> str:
    """Return the HTTP method of one gh call."""
    return call[call.index("-X") + 1] if "-X" in call else "GET"


def path_of(call: List[str]) -> str:
    """Return the repository-relative API path of one gh call."""
    return next(a for a in call if a.startswith("repos/")).split("?")[0].removeprefix(f"repos/{REPO}/")


def writes(calls: List[List[str]]) -> List[str]:
    """Return ``METHOD path`` of every call that changes something."""
    return [f"{method_of(c)} {path_of(c)}" for c in calls if method_of(c) in WRITES]


def fields_of(call: List[str]) -> Dict[str, str]:
    """Return the ``-f`` and ``-F`` fields of one gh call."""
    pairs = pairwise(call)
    return {v.partition("=")[0]: v.partition("=")[2] for f, v in pairs if f in ("-f", "-F") and "=" in v}


def find(calls: List[List[str]], method: str, path: str) -> List[List[str]]:
    """Return the calls made with this method on this path."""
    return [c for c in calls if method_of(c) == method and path_of(c) == path]
