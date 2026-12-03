from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes

REPO = "gpbcom/SimpleERP"
ISSUE = 42
TITLE = "Add a barcode scanner"
BRANCH = "feature/specs-42"
SPEC = {"docs/specs/02-functional/f25/new-page.md": "# New page\n"}
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh: logs every call to calls.jsonl, reads world.json (the USER feature and the open pull requests).
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
if args[:2] == ["issue", "view"]:
    print(json.dumps({"title": world["title"], "state": world["state"]}))
elif args[:2] == ["pr", "list"]:
    print(json.dumps(world["open_prs"]))
elif args[:2] == ["pr", "create"]:
    body_file = args[args.index("--body-file") + 1]
    (here / "body.txt").write_text(Path(body_file).read_text())
    print("https://github.com/" + world["repo"] + "/pull/" + str(world["next_number"]))
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def git(folder: Path, *args: str) -> str:
    """Run git in ``folder`` with a fixed identity, and return its output."""
    command = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args]
    result = subprocess.run(command, cwd=folder, capture_output=True, text=True, check=True)
    return result.stdout


def write_files(folder: Path, files: Dict[str, str]) -> None:
    """Write each file of ``files`` under ``folder``."""
    for name, text in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def make_clone(tmp_path: Path) -> Path:
    """Return a clone of a bare ``origin`` that holds ``develop`` with one spec page and one source file."""
    origin = tmp_path / "origin.git"
    seed = tmp_path / "seed"
    seed.mkdir()
    git(tmp_path, "init", "--bare", "-b", "develop", str(origin))
    git(seed, "init", "-b", "develop")
    write_files(seed, {"docs/specs/index.md": "# Specs\n", "backend/app.py": "x = 1\n"})
    git(seed, "add", "-A")
    git(seed, "commit", "-m", "Seed develop")
    git(seed, "remote", "add", "origin", str(origin))
    git(seed, "push", "origin", "develop")
    clone = tmp_path / "work"
    git(tmp_path, "clone", str(origin), str(clone))
    return clone


def push_branch(clone: Path, branch: str, files: Dict[str, str]) -> None:
    """Push ``branch`` to origin, made from ``develop`` with ``files``, and leave ``clone`` on ``develop``."""
    git(clone, "checkout", "-b", branch, "origin/develop")
    if files:
        write_files(clone, files)
        git(clone, "add", "-A")
        git(clone, "commit", "-m", "Draft the specs")
    git(clone, "push", "origin", branch)
    git(clone, "checkout", "develop")
    git(clone, "branch", "-D", branch)


def run_step(
    tmp_path: Path, clone: Path, branch: str = BRANCH, open_prs: Optional[List[JsonTypes.Object]] = None
) -> Tuple[subprocess.CompletedProcess[str], List[List[str]], str, str]:
    """Run ``spec_pull_request.py`` in ``clone`` with the stand-in gh.

    Returns the process, the gh calls it made, the body it gave ``gh pr create`` and the text of ``$GITHUB_OUTPUT``.
    """
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    world = {"repo": REPO, "title": TITLE, "state": "OPEN", "open_prs": open_prs or [], "next_number": 77}
    (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    output = tmp_path / "github_output.txt"
    output.write_text("", encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "specs" / "spec_pull_request.py"
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "GITHUB_OUTPUT": str(output)}
    result = subprocess.run(
        [sys.executable, str(script), "--repo", REPO, "--issue", str(ISSUE), "--branch", branch],
        cwd=clone,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    body_path = bin_dir / "body.txt"
    body = body_path.read_text(encoding="utf-8") if body_path.exists() else ""
    return result, [json.loads(line) for line in lines], body, output.read_text(encoding="utf-8")


def creations(calls: List[List[str]]) -> List[List[str]]:
    """Return the ``gh pr create`` calls among ``calls``."""
    return [call for call in calls if call[:2] == ["pr", "create"]]
