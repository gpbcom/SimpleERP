from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes

PAGE = "docs/specs/02-functional/f25/new-page.md"
DECISION = "docs/specs/06-decisions/f25/d454-a-decision.md"
OTHER = "docs/specs/02-functional/f25/other-page.md"
HEADER = "# New page\n\nAn intro line.\n"
BASE_FILES = {
    PAGE: HEADER,
    DECISION: "# D454: A decision\n",
    OTHER: "# Other page\n",
}
SCRIPT = Path(__file__).resolve().parents[4] / ".github" / "scripts" / "spec_checks" / "new_statements.py"


def git(folder: Path, *args: str) -> str:
    """Run git in ``folder`` with a fixed identity, and return its output."""
    command = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args]
    return subprocess.run(command, cwd=folder, capture_output=True, text=True, check=True).stdout


def write_files(folder: Path, files: Dict[str, str]) -> None:
    """Write each file of ``files`` under ``folder``."""
    for name, text in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def make_repo(tmp_path: Path) -> Path:
    """Return a git repository whose ``base`` branch holds the fixture pages."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-b", "base")
    write_files(repo, BASE_FILES)
    git(repo, "add", "-A")
    git(repo, "commit", "-m", "Base")
    return repo


def commit_head(repo: Path, files: Dict[str, str]) -> None:
    """Commit ``files`` on a ``head`` branch made from ``base``."""
    git(repo, "checkout", "-b", "head", "base")
    write_files(repo, files)
    git(repo, "add", "-A")
    git(repo, "commit", "-m", "Head")


def run_raw(*args: str) -> subprocess.CompletedProcess[str]:
    """Run ``new_statements.py`` with exactly ``args``."""
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=False)


def run_script(repo: Path, base: str = "base") -> Tuple[subprocess.CompletedProcess[str], Path]:
    """Run the script on ``repo`` from ``base`` to ``head``, and return the process and its output path."""
    out = repo.parent / "statements.json"
    result = run_raw("--root", str(repo), "--base", base, "--head", "head", "--out", str(out))
    return result, out


def report_of(
    tmp_path: Path, page_text: str, extra: Optional[Dict[str, str]] = None
) -> Dict[str, List[JsonTypes.Object]]:
    """Commit ``page_text`` as the head of ``PAGE`` (and ``extra`` files), run the script and return its report."""
    repo = make_repo(tmp_path)
    commit_head(repo, {PAGE: page_text, **(extra or {})})
    result, out = run_script(repo)
    assert result.returncode == 0, result.stderr
    return json.loads(out.read_text(encoding="utf-8"))


def texts(report: Dict[str, List[JsonTypes.Object]]) -> List[JsonTypes.Value]:
    """Return the text of every statement of ``report``."""
    return [statement["text"] for statement in report["statements"]]
