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
from tests.ci.triage.links.linking import Linking

REPO = "gpbcom/SimpleERP"
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json: issues with a state and comments.
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
issues = world["issues"]


def option(name):
    return args[args.index(name) + 1] if name in args else None


def save():
    (here / "world.json").write_text(json.dumps(world))


if args[:2] == ["issue", "view"] and args[2] in issues:
    issue = issues[args[2]]
    print(json.dumps({"state": issue["state"], "comments": [{"body": c["body"]} for c in issue["comments"]]}))
elif args[:2] == ["issue", "comment"] and args[2] in issues and option("--body") is not None:
    issues[args[2]]["comments"].append({"body": option("--body")})
    save()
elif args[:2] == ["issue", "close"] and args[2] in issues and option("--reason") == "not planned":
    issues[args[2]]["state"] = "CLOSED"
    save()
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def issue(state: str = "OPEN") -> Dict[str, JsonValue]:
    return {"state": state, "comments": []}


def triage_world(request_state: str = "OPEN", numbers: Optional[List[int]] = None) -> Dict[str, JsonValue]:
    """Return a request #7, an open USER ticket #5 and an unrelated issue #9, or only the issues in ``numbers``."""
    every = {5: issue(), 7: issue(request_state), 9: issue()}
    kept = numbers if numbers is not None else list(every)
    issues: Dict[str, JsonValue] = {str(number): every[number] for number in kept}
    return {"issues": issues}


def decision(
    kind: str,
    duplicate_of: JsonValue = None,
    triage: Optional[Dict[str, JsonValue]] = None,
    number: JsonValue = 7,
) -> Dict[str, JsonValue]:
    return {"issue": number, "decision": kind, "duplicate_of": duplicate_of, "triage": cast(JsonValue, triage)}


def run_links(
    tmp_path: Path, world: Dict[str, JsonValue], verdict: Dict[str, JsonValue], keep: bool = False
) -> Linking:
    """Run ``links.py`` on ``verdict`` with the stand-in gh over ``world``, and return what it left.

    With ``keep``, the world an earlier run left in ``tmp_path`` is used again instead of ``world``.
    """
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    if not keep:
        (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    decision_file = tmp_path / "decision.json"
    decision_file.write_text(json.dumps(verdict), encoding="utf-8")
    script = Path(__file__).resolve().parents[4] / ".github" / "scripts" / "triage" / "links.py"
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
    result = subprocess.run(
        [sys.executable, str(script), "--repo", REPO, "--decision", str(decision_file)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    after = cast(Dict[str, JsonValue], json.loads((bin_dir / "world.json").read_text(encoding="utf-8")))
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return Linking(result, after, [cast(List[str], json.loads(line)) for line in lines])
