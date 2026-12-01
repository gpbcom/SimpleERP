from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, Optional

# First-party imports
from tests.ci.report_revision.world import World

REPO = "gpbcom/SimpleERP"
MAINTAINER = "maintainer-login"
NUMBER = "42"
SERVER = "https://github.example"
RUN_ID = "987654"
RUN_URL = f"{SERVER}/{REPO}/actions/runs/{RUN_ID}"
HEAD_BEFORE = "a" * 40
HEAD_AFTER = "b" * 40
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over world.json: it answers the pull request's head and logs every call to calls.jsonl.
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
path = args[1] if len(args) > 1 else ""
posting = any(a in ("-f", "-F") for a in args)
if args[:1] == ["api"] and "/pulls/" in path and not posting and not path.endswith("/requested_reviewers"):
    if "--jq" in args or "-q" in args:
        print(world["head"])
    else:
        print(json.dumps({"head": {"sha": world["head"]}}))
elif args[:1] == ["api"] and posting and path.endswith(("/comments", "/requested_reviewers")):
    if world.get("fail_post"):
        print("HTTP 500: could not post", file=sys.stderr)
        sys.exit(1)
    print("{}")
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def run_report_revision(
    tmp_path: Path,
    outcome: str,
    head: str = HEAD_AFTER,
    head_before: Optional[str] = HEAD_BEFORE,
    problem: Optional[str] = None,
    pull_request: Optional[str] = NUMBER,
    fail_post: bool = False,
    run_address: bool = True,
) -> World:
    """Run ``report_revision.py`` with the stand-in gh, whose pull request is at ``head``, and return what it did."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(parents=True, exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps({"head": head, "fail_post": fail_post}), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "revisions" / "report_revision.py"
    command = [sys.executable, str(script), "--repo", REPO, "--number", NUMBER]
    command += ["--maintainer", MAINTAINER, "--outcome", outcome]
    if pull_request:
        command += ["--pull-request", pull_request]
    if head_before:
        command += ["--head-before", head_before]
    if problem:
        command += ["--problem", problem]
    env: Dict[str, str] = {key: value for key, value in os.environ.items() if not key.startswith("GITHUB_")}
    env["PATH"] = f"{bin_dir}{os.pathsep}{os.environ['PATH']}"
    if run_address:
        env.update({"GITHUB_SERVER_URL": SERVER, "GITHUB_REPOSITORY": REPO, "GITHUB_RUN_ID": RUN_ID})
    result = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return World(result, [json.loads(line) for line in lines])
