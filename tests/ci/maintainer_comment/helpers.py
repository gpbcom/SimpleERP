from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, cast

# Third-party imports
from pydantic import JsonValue

# First-party imports
from tests.ci.maintainer_comment.world import World

REPO = "gpbcom/SimpleERP"
AGENTS = "simple-erp-agents"
MAINTAINER = "alice"
APPROVAL_LABEL = "needs-maintainer-approval"
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json: collaborator permissions, pull requests, closing links.
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
if world.get("failing"):
    print("gh: HTTP 500", file=sys.stderr)
    sys.exit(1)
fields = {}
for flag, value in zip(args, args[1:]):
    if flag in ("-f", "-F", "--field", "--raw-field") and "=" in value:
        key, _, raw = value.partition("=")
        fields[key] = raw
if args[:2] == ["api", "graphql"]:
    nodes = world.get("closing", {}).get(fields.get("number", ""), [])
    issue = {"closedByPullRequestsReferences": {"nodes": nodes}}
    print(json.dumps({"data": {"repository": {"issue": issue}}}))
elif args[0] == "api" and "/collaborators/" in args[1] and args[1].endswith("/permission"):
    login = args[1].split("/collaborators/")[1].split("/")[0]
    answer = world.get("permissions", {}).get(login)
    if answer is None:
        print("gh: Not Found (HTTP 404)", file=sys.stderr)
        sys.exit(1)
    print(json.dumps({"role_name": answer, "permission": "admin" if answer == "admin" else answer}))
elif args[0] == "api" and "/pulls/" in args[1]:
    pull = world.get("pulls", {}).get(args[1].rsplit("/", 1)[1])
    if pull is None:
        print("gh: Not Found (HTTP 404)", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(pull))
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def empty_world() -> Dict[str, JsonValue]:
    """Return a GitHub where nobody has a permission and there is no pull request."""
    return {"permissions": {}, "pulls": {}, "closing": {}}


def collaborator(world: Dict[str, JsonValue], login: str, role: str) -> None:
    """Give ``login`` the role ``role`` on the repository in ``world``."""
    cast(Dict[str, JsonValue], world["permissions"])[login] = role


def maintainer_world(role: str = "maintain") -> Dict[str, JsonValue]:
    """Return a GitHub where ``MAINTAINER`` has the role ``role``."""
    world = empty_world()
    collaborator(world, MAINTAINER, role)
    return world


def pull_data(
    ref: str = "agents/T1.23", sha: str = "abc123", head_repo: str = REPO, author: str = AGENTS
) -> Dict[str, JsonValue]:
    """Return the answer of ``gh api repos/<repo>/pulls/<n>``."""
    return {"head": {"ref": ref, "sha": sha, "repo": {"full_name": head_repo}}, "user": {"login": author}}


def pull_request(world: Dict[str, JsonValue], number: int, data: Optional[Dict[str, JsonValue]] = None) -> None:
    """Add pull request ``number`` to ``world``."""
    cast(Dict[str, JsonValue], world["pulls"])[str(number)] = data if data else pull_data()


def closing_node(
    number: int, ref: str = "agents/T1.23", sha: str = "abc123", head_repo: str = REPO, author: str = AGENTS
) -> Dict[str, JsonValue]:
    """Return one node of ``closedByPullRequestsReferences``."""
    return {
        "number": number,
        "headRefName": ref,
        "headRefOid": sha,
        "headRepository": {"nameWithOwner": head_repo},
        "author": {"login": author},
    }


def closes(world: Dict[str, JsonValue], issue: int, *nodes: Dict[str, JsonValue]) -> None:
    """Make the open pull requests ``nodes`` close issue ``issue`` in ``world``."""
    cast(Dict[str, JsonValue], world["closing"])[str(issue)] = cast(List[JsonValue], list(nodes))


def comment_event(
    body: str,
    login: str = MAINTAINER,
    user_type: str = "User",
    number: int = 7,
    labels: Optional[List[str]] = None,
    author: str = "someone",
    is_pull_request: bool = False,
) -> Dict[str, JsonValue]:
    """Build an ``issue_comment`` payload; ``labels`` defaults to the approval label."""
    names = [APPROVAL_LABEL] if labels is None else labels
    issue: Dict[str, JsonValue] = {
        "number": number,
        "labels": cast(List[JsonValue], [{"name": name} for name in names]),
        "user": {"login": author},
    }
    if is_pull_request:
        issue["pull_request"] = {"url": f"https://api.github.com/repos/{REPO}/pulls/{number}"}
    comment: Dict[str, JsonValue] = {
        "body": body,
        "user": {"login": login, "type": user_type},
        "created_at": "2026-12-01T10:00:00Z",
        "html_url": f"https://github.com/{REPO}/issues/{number}#issuecomment-1",
    }
    return {"action": "created", "comment": comment, "issue": issue}


def parse_outputs(text: str) -> Dict[str, str]:
    """Parse the ``$GITHUB_OUTPUT`` format: ``key=value`` lines and ``key<<DELIM`` blocks."""
    outputs: Dict[str, str] = {}
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        index += 1
        key, heredoc, delimiter = line.partition("<<")
        if heredoc and "=" not in key:
            block: List[str] = []
            while index < len(lines) and lines[index] != delimiter:
                block.append(lines[index])
                index += 1
            index += 1
            outputs[key] = "\n".join(block)
        elif "=" in line:
            key, _, value = line.partition("=")
            outputs[key] = value
    return outputs


def run_maintainer_comment(
    tmp_path: Path, world: Dict[str, JsonValue], event: Dict[str, JsonValue], *args: str
) -> World:
    """Run ``maintainer_comment.py`` with the stand-in gh over ``world`` and ``event``, and return what it left."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    event_path = tmp_path / "event.json"
    event_path.write_text(json.dumps(event), encoding="utf-8")
    output = tmp_path / "output.txt"
    output.write_text("", encoding="utf-8")
    extra = list(args) if "--agents-login" in args else ["--agents-login", AGENTS, *args]
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "revisions" / "maintainer_comment.py"
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
    result = subprocess.run(
        [sys.executable, str(script), "--repo", REPO, "--event", str(event_path), "--output", str(output), *extra],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    calls = [cast(List[str], json.loads(line)) for line in lines]
    return World(result, parse_outputs(output.read_text(encoding="utf-8")), calls)
