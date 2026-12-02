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
BASE = "develop"
BASE_SHA = "b" * 40
RED_SHA = "r" * 40
GREEN_SHA = "g" * 40
RUN_URL = "https://github.com/gpbcom/SimpleERP/actions/runs/777"
SCRIPT = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "agent_fix" / "fix_pull_request.py"
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over scenario.json: the ticket title, the refs that exist, the open pull requests.
# Every call is appended to calls.jsonl with the content of any --body-file at the time of the call.
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
scenario = json.loads((here / "scenario.json").read_text())
args = sys.argv[1:]
body = None
if "--body-file" in args:
    body = Path(args[args.index("--body-file") + 1]).read_text()
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps({"args": args, "body": body}) + "\n")
repo = scenario["repo"]
if args[:2] == ["issue", "view"]:
    print(json.dumps({"title": scenario["title"]}))
elif args[0] == "api" and args[1].startswith("repos/" + repo + "/git/ref/heads/"):
    name = args[1].split("/git/ref/heads/")[1]
    sha = scenario["refs"].get(name)
    if sha is None:
        print("gh: Not Found (HTTP 404)", file=sys.stderr)
        sys.exit(1)
    if "--jq" in args:
        print(sha)
    else:
        print(json.dumps({"ref": "refs/heads/" + name, "object": {"sha": sha}}))
elif args[:3] == ["api", "-X", "POST"]:
    print(json.dumps({}))
elif args[:2] == ["pr", "list"]:
    head = args[args.index("--head") + 1]
    number = scenario["open_prs"].get(head)
    print(json.dumps([{"number": number}] if number else []))
elif args[:2] == ["pr", "edit"]:
    pass
elif args[:2] == ["pr", "create"]:
    print("https://github.com/" + repo + "/pull/" + str(scenario["created_number"]))
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(99)
"""

Calls = List[Dict[str, JsonValue]]
Outcome = Tuple["subprocess.CompletedProcess[str]", Calls, str]


def a_scenario(
    title: str = "Invoice total is wrong",
    refs: Optional[Dict[str, str]] = None,
    open_prs: Optional[Dict[str, int]] = None,
    created_number: int = 41,
) -> Dict[str, JsonValue]:
    """Return a scenario for the stand-in gh: a ticket title, the existing refs and the open pull requests."""
    known = {BASE: BASE_SHA} if refs is None else refs
    return {
        "repo": REPO,
        "title": title,
        "refs": cast(JsonValue, known),
        "open_prs": cast(JsonValue, open_prs or {}),
        "created_number": created_number,
    }


def red_record(path: Path, verdict: str = "red", commit: str = RED_SHA) -> Path:
    """Write the record of the red run to ``path`` and return it."""
    record = {
        "verdict": verdict,
        "commit": commit,
        "files": ["backend/sales/tests/test_invoice_total.py"],
        "tests": ["test_total_includes_tax"],
        "command": "uv run pytest backend/sales/tests/test_invoice_total.py",
        "exit_code": 1,
    }
    path.write_text(json.dumps(record), encoding="utf-8")
    return path


def green_record(path: Path, verdict: str = "green", red_commit: str = RED_SHA) -> Path:
    """Write the record of the green run to ``path`` and return it."""
    record = {
        "verdict": verdict,
        "commit": GREEN_SHA,
        "red_commit": red_commit,
        "files": ["backend/sales/tests/test_invoice_total.py"],
        "tests": ["test_total_includes_tax"],
        "command": "uv run pytest backend/sales/tests/test_invoice_total.py",
        "exit_code": 0,
    }
    path.write_text(json.dumps(record), encoding="utf-8")
    return path


def run_script(tmp_path: Path, scenario: Dict[str, JsonValue], *args: str) -> Outcome:
    """Run ``fix_pull_request.py`` with the stand-in gh, and return the process, the gh calls and GITHUB_OUTPUT."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "scenario.json").write_text(json.dumps(scenario), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    output = tmp_path / "github_output"
    output.write_text("", encoding="utf-8")
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "GITHUB_OUTPUT": str(output)}
    result = subprocess.run([sys.executable, str(SCRIPT), *args], env=env, capture_output=True, text=True, check=False)
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    calls = [cast(Dict[str, JsonValue], json.loads(line)) for line in lines]
    return result, calls, output.read_text(encoding="utf-8")


def run_branch(tmp_path: Path, scenario: Dict[str, JsonValue], issue: int = 314) -> Outcome:
    """Run the ``branch`` command for ``issue``."""
    return run_script(tmp_path, scenario, "branch", "--repo", REPO, "--issue", str(issue), "--base", BASE)


def run_open(
    tmp_path: Path,
    scenario: Dict[str, JsonValue],
    red: Optional[Path] = None,
    green: Optional[Path] = None,
    branch: str = "bugfix/GH-314-invoice-total-is-wrong",
) -> Outcome:
    """Run the ``open`` command with a valid pair of records unless others are given."""
    red_path = red if red else red_record(tmp_path / "red.json")
    green_path = green if green else green_record(tmp_path / "green.json")
    return run_script(
        tmp_path,
        scenario,
        "open",
        "--repo",
        REPO,
        "--issue",
        "314",
        "--branch",
        branch,
        "--base",
        BASE,
        "--red-record",
        str(red_path),
        "--green-record",
        str(green_path),
        "--run-url",
        RUN_URL,
    )


def gh_args(calls: Calls) -> List[List[str]]:
    """Return the arguments of every gh call."""
    return [cast(List[str], call["args"]) for call in calls]


def body_of(calls: Calls, verb: str) -> str:
    """Return the body file content of the first ``gh pr <verb>`` call."""
    for call in calls:
        if cast(List[str], call["args"])[:2] == ["pr", verb]:
            return str(call["body"])
    return ""


def writes(calls: Calls) -> List[List[str]]:
    """Return the gh calls that write: a POST, a pull request create, edit, merge, ready or label."""
    verbs = (["pr", "create"], ["pr", "edit"], ["pr", "merge"], ["pr", "ready"])
    return [
        args
        for args in gh_args(calls)
        if args[:3] == ["api", "-X", "POST"] or args[:2] in verbs or "--label" in args or "--add-label" in args
    ]
