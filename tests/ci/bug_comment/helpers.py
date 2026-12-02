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
COMMIT = "0123456789abcdef0123456789abcdef01234567"
SPEC_FIRST = "docs/specs/02-functional/f25-devops-agents/use-cases/uc-f25-09-report-bug.md"
SPEC_SECOND = "docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-report.md"
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh: records its arguments, keeps a copy of the body file it is given, and fails when told to.
import json, shutil, sys
from pathlib import Path

here = Path(__file__).resolve().parent
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
if "--body-file" in args:
    shutil.copyfile(args[args.index("--body-file") + 1], here / "body.md")
if (here / "fail").exists():
    print((here / "fail").read_text(), file=sys.stderr)
    sys.exit(1)
"""


def a_record(
    outcome: str = "reproduced",
    cause: Optional[Dict[str, JsonValue]] = None,
    steps: Optional[List[str]] = None,
    evidence: Optional[List[str]] = None,
) -> Dict[str, JsonValue]:
    """Return a record as K05 writes it, for request 77, reproduced with no cause unless told otherwise."""
    return {
        "request": 77,
        "commit": COMMIT,
        "outcome": outcome,
        "steps": cast(JsonValue, ["Open the quotes list", "Click Export"] if steps is None else steps),
        "evidence": cast(JsonValue, ["screenshots/export-500.png"] if evidence is None else evidence),
        "cause": cause,
    }


def a_cause() -> Dict[str, JsonValue]:
    """Return a found cause with two code locations and two cited specification pages, given by path."""
    return {
        "status": "found",
        "causes": [
            {"path": "backend/sales/src/erp_sales/service/export.py", "line": 42, "explanation": "Divides by zero."},
            {"path": "backend/sales/src/erp_sales/api/export.py", "line": 7, "explanation": "Skips the check."},
        ],
        "specs": [SPEC_FIRST, SPEC_SECOND],
    }


def run_bug_comment(
    tmp_path: Path, record: Optional[Dict[str, JsonValue]], raw: Optional[str] = None, gh_fails: Optional[str] = None
) -> Tuple[subprocess.CompletedProcess[str], List[List[str]], str]:
    """Run ``bug_comment.py`` with the stand-in gh, and return the process, the gh calls and the body it was given."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    if gh_fails is not None:
        (bin_dir / "fail").write_text(gh_fails, encoding="utf-8")
    record_file = tmp_path / "record.json"
    record_file.write_text(raw if raw is not None else json.dumps(record), encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "bugs" / "bug_comment.py"
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
    result = subprocess.run(
        [sys.executable, str(script), "--repo", REPO, "--record", str(record_file)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    body_file = bin_dir / "body.md"
    body = body_file.read_text(encoding="utf-8") if body_file.exists() else ""
    return result, [cast(List[str], json.loads(line)) for line in lines], body
