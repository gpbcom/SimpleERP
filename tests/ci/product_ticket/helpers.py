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

REPO = "gpbcom/SimpleERP"
BRANCH = "bugfix/gh-42-wrong-total"
MARKER = f"<!-- simpleerp-fix: {BRANCH} -->"
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json: issues with their parent, open PRODUCT tickets, comments.
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
call = {"args": args}
if "--body-file" in args:
    call["body"] = Path(args[args.index("--body-file") + 1]).read_text()
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(call) + "\n")
fields = {}
for flag, value in zip(args, args[1:]):
    if flag in ("-f", "-F") and "=" in value:
        key, _, raw = value.partition("=")
        fields[key] = raw


def save():
    (here / "world.json").write_text(json.dumps(world))


if args[:2] == ["api", "graphql"]:
    issue = world["issues"][fields["number"]]
    parent = {"number": issue["parent"]} if issue.get("parent") else None
    node = {"number": int(fields["number"]), "title": issue["title"], "parent": parent}
    print(json.dumps({"data": {"repository": {"issue": node}}}))
elif args[0] == "api" and args[1].endswith("/comments"):
    feature = args[1].split("/")[-2]
    print(json.dumps([{"body": body} for body in world["comments"].get(feature, [])]))
elif args[:2] == ["issue", "list"]:
    print(json.dumps(world["existing"]))
elif args[:2] == ["issue", "create"]:
    number = world["next"]
    world["next"] = number + 1
    world["existing"].append({"number": number, "body": call["body"]})
    save()
    print(f"https://github.com/{args[args.index('-R') + 1]}/issues/{number}")
elif args[:2] == ["issue", "comment"]:
    world["comments"].setdefault(args[2], []).append(call["body"])
    save()
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def a_world(parent: Optional[int] = 7, existing: Optional[List[Dict[str, JsonValue]]] = None) -> Dict[str, JsonValue]:
    """Return a USER ticket #42 under the USER feature ``parent``, with the open PRODUCT tickets ``existing``."""
    issue: Dict[str, JsonValue] = {"title": "The total is wrong", "parent": parent}
    tickets: List[JsonValue] = list(existing or [])
    return {"issues": {"42": issue}, "existing": tickets, "comments": {}, "next": 77}


def run_product_ticket(
    tmp_path: Path, world: Dict[str, JsonValue], output: Optional[Path] = None
) -> Tuple[subprocess.CompletedProcess[str], Dict[str, JsonValue], List[Dict[str, JsonValue]]]:
    """Run ``product_ticket.py`` with the stand-in gh over ``world``, and return the result, the world and the calls."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "agent_fix" / "product_ticket.py"
    env = {key: value for key, value in os.environ.items() if key != "GITHUB_OUTPUT"}
    env["PATH"] = f"{bin_dir}{os.pathsep}{os.environ['PATH']}"
    if output is not None:
        env["GITHUB_OUTPUT"] = str(output)
    command = [sys.executable, str(script), "--repo", REPO, "--issue", "42", "--pull-request", "55", "--branch", BRANCH]
    result = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    after = cast(Dict[str, JsonValue], json.loads((bin_dir / "world.json").read_text(encoding="utf-8")))
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return result, after, [cast(Dict[str, JsonValue], json.loads(line)) for line in lines]


def calls_of(calls: List[Dict[str, JsonValue]], *head: str) -> List[List[str]]:
    """Return the argument lists of the calls that start with ``head``."""
    lists = [cast(List[str], call["args"]) for call in calls]
    return [args for args in lists if args[: len(head)] == list(head)]


def body_of(calls: List[Dict[str, JsonValue]], *head: str) -> str:
    """Return the body file of the first call that starts with ``head``."""
    return str(next(call["body"] for call in calls if cast(List[str], call["args"])[: len(head)] == list(head)))
