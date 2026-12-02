from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Third-party imports
from pydantic import JsonValue

SCRIPT = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "agent_fix" / "fix_test_first.py"
RUNNER = f"{sys.executable} -m pytest -p no:cacheprovider -q"
FAILING_TEST = "from app import total\n\n\ndef test_the_total_adds_the_tax() -> None:\n    assert total(100) == 120\n"
PASSING_TEST = "from app import total\n\n\ndef test_the_total_is_positive() -> None:\n    assert total(100) > 0\n"
BROKEN_TEST = "import module_that_does_not_exist\n\n\ndef test_it() -> None:\n    assert True\n"
BUGGY_SOURCE = "def total(amount: int) -> int:\n    return amount\n"
FIXED_SOURCE = "def total(amount: int) -> int:\n    return amount + 20\n"


def git(repo: Path, *args: str) -> str:
    """Run one git command in the repository and return its output without the final newline."""
    result = subprocess.run(
        ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def a_repository(base: Path) -> Path:
    """Build a git repository on the branch main with a buggy module and a pytest configuration, then branch off."""
    repo = base / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    (repo / "app.py").write_text(BUGGY_SOURCE, encoding="utf-8")
    (repo / "pytest.ini").write_text("[pytest]\npythonpath = .\n", encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "Base")
    git(repo, "checkout", "-q", "-b", "fix")
    return repo


def commit_files(repo: Path, files: Dict[str, str], message: str = "Change") -> str:
    """Write the files, commit them and return the new commit SHA."""
    for name, content in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def add_failing_test(repo: Path, content: str = FAILING_TEST) -> str:
    """Add a tests-only commit holding tests/test_bug.py and return its SHA."""
    return commit_files(repo, {"tests/test_bug.py": content}, "Reproduce the bug")


def add_fix(repo: Path, files: Optional[Dict[str, str]] = None) -> str:
    """Add a commit that fixes the module, or that writes the given files, and return its SHA."""
    return commit_files(repo, files if files is not None else {"app.py": FIXED_SOURCE}, "Fix the bug")


def run_script(
    repo: Path, mode: str, *args: str, env: Optional[Dict[str, str]] = None
) -> Tuple[subprocess.CompletedProcess[str], Optional[Dict[str, JsonValue]]]:
    """Run the script in the repository and return the process with the record it wrote, or None."""
    record = repo.parent / f"{mode}-record.json"
    full_env = {key: value for key, value in os.environ.items() if not key.startswith("GITHUB_")}
    full_env.update(env or {})
    result = subprocess.run(
        [sys.executable, str(SCRIPT), mode, *args, "--runner", RUNNER, "--record", str(record)],
        cwd=repo,
        capture_output=True,
        text=True,
        env=full_env,
    )
    parsed = json.loads(record.read_text(encoding="utf-8")) if record.exists() else None
    return result, parsed


def run_red(
    repo: Path, head: str = "HEAD", env: Optional[Dict[str, str]] = None
) -> Tuple[subprocess.CompletedProcess[str], Optional[Dict[str, JsonValue]]]:
    """Run the red mode against main and the head, and return the process with its record."""
    return run_script(repo, "red", "--base", "main", "--head", head, env=env)


def run_green(
    repo: Path, red_record: Path, head: str = "HEAD"
) -> Tuple[subprocess.CompletedProcess[str], Optional[Dict[str, JsonValue]]]:
    """Run the green mode against a red record and the head, and return the process with its record."""
    return run_script(repo, "green", "--red-record", str(red_record), "--head", head)


def red_record_path(repo: Path) -> Path:
    """Return where run_red writes its record."""
    return repo.parent / "red-record.json"


def write_red_record(repo: Path, verdict: str, commit: str, files: List[str]) -> Path:
    """Write a red record by hand, for the cases the red mode would never write."""
    path = repo.parent / "handmade-red.json"
    path.write_text(
        json.dumps({"verdict": verdict, "commit": commit, "files": files, "tests": files, "reason": "x"}),
        encoding="utf-8",
    )
    return path
