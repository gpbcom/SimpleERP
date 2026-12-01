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
from tests.ci.record_approval.world import ApprovalRun

REPO = "gpbcom/SimpleERP"
MAINTAINER = "maintainer-m"
DECIDED_AT = "2026-12-01T10:30:00Z"
COMMENT_URL = "https://github.com/gpbcom/SimpleERP/issues/314#issuecomment-1001"
ISSUE = 314
PULL_REQUEST = 315
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json: issues and pull requests with their comments.
import json, sys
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

def save():
    (here / "world.json").write_text(json.dumps(world))

path = next((a for a in args if a.startswith("repos/")), "")
parts = path.split("/")
if args[:1] == ["api"] and path and "--paginate" in args and parts[-1] == "comments":
    print(json.dumps(world["items"][parts[-2]]["comments"]))
elif args[:1] == ["api"] and path and parts[-1] == "comments" and "body" in fields and "-X" not in args:
    comments = world["items"][parts[-2]]["comments"]
    comments.append({"id": len(comments) + 1, "body": fields["body"], "user": {"login": "simpleerp-bot"}})
    save()
    print(json.dumps(comments[-1]))
elif args[:3] == ["api", "-X", "PATCH"] and path and parts[-2] in ("issues", "pulls"):
    world["items"][parts[-1]]["state"] = fields["state"]
    if "state_reason" in fields:
        world["items"][parts[-1]]["state_reason"] = fields["state_reason"]
    save()
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def a_world() -> Dict[str, JsonValue]:
    """Return an open issue #314 and an open pull request #315, each with one comment of a person."""
    items: Dict[str, JsonValue] = {
        str(ISSUE): {"state": "open", "comments": [{"id": 1, "body": "I decide this."}]},
        str(PULL_REQUEST): {"state": "open", "comments": [{"id": 1, "body": "I decide this."}]},
    }
    return {"items": items}


def run_record_approval(
    tmp_path: Path,
    world: Dict[str, JsonValue],
    decision: str,
    kind: str = "issue",
    reason: Optional[str] = None,
    comment_url: str = COMMENT_URL,
) -> ApprovalRun:
    """Run ``record_approval.py`` with the stand-in gh over ``world``, and return what it left."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "revisions" / "record_approval.py"
    number = ISSUE if kind == "issue" else PULL_REQUEST
    command = [
        sys.executable,
        str(script),
        "--repo",
        REPO,
        "--number",
        str(number),
        "--kind",
        kind,
        "--decision",
        decision,
        "--maintainer",
        MAINTAINER,
        "--decided-at",
        DECIDED_AT,
        "--comment-url",
        comment_url,
    ]
    if reason is not None:
        command += ["--reason", reason]
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
    result = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    after = cast(Dict[str, JsonValue], json.loads((bin_dir / "world.json").read_text(encoding="utf-8")))
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return ApprovalRun(result, after, [cast(List[str], json.loads(line)) for line in lines])
