from __future__ import annotations

# Standard library imports
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from types import ModuleType
from typing import Dict, List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes

ROOT = Path(__file__).resolve().parents[4]
SCRIPT = ROOT / ".github" / "scripts" / "spec_checks" / "tool_checks.py"
RESOLVER = ROOT / ".claude" / "skills" / "ticket" / "scripts" / "spec_ids.py"
NAMES = ["ids", "links", "templates"]
FEATURE = "docs/specs/02-functional/f25/"
BR_PAGE = FEATURE + "br-f25-01-sample-rule.md"
BR_BODY = "# BR-F25-01 Sample rule\n\n## Statement\n\nA rule.\n\n## Why\n\nBecause.\n\n## Examples\n\nNone.\n"
BASE_FILES: Dict[str, str] = {
    "docs/specs/_templates/decision.md": "# Decision\n\n## Context\n\n## Choice\n\n## Related\n",
    "docs/specs/_templates/business-rule.md": "# Business rule\n\n## Statement\n\n## Why\n\n## Examples\n",
    "docs/specs/06-decisions/technical/d443-sample-decision.md": (
        "# D443 Sample decision\n\n**Status:** ✅ decided\n\n## Context\n\nc\n\n## Choice\n\nc\n\n## Related\n\nr\n"
    ),
    BR_PAGE: BR_BODY,
}


def git(folder: Path, *args: str) -> str:
    """Run git in ``folder`` with a fixed identity, and return its output."""
    command = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args]
    return subprocess.run(command, cwd=folder, capture_output=True, text=True, check=True).stdout


def write_files(root: Path, files: Dict[str, str]) -> None:
    """Write ``files`` under ``root``, creating their folders."""
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def make_repo(tmp_path: Path, head_files: Dict[str, str], base_extra: Optional[Dict[str, str]] = None) -> Path:
    """Create a repository with a ``base`` commit and a head commit that writes ``head_files``."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    write_files(root, {**BASE_FILES, **(base_extra or {})})
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "base")
    git(root, "tag", "base")
    write_files(root, head_files)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "head", "--allow-empty")
    return root


def run_script(root: Path, args: List[str]) -> subprocess.CompletedProcess[str]:
    """Run the script with ``args``, from ``root``."""
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, cwd=root)


def checks_of(
    tmp_path: Path, head_files: Dict[str, str], base_extra: Optional[Dict[str, str]] = None
) -> Dict[str, List[JsonTypes.Object]]:
    """Run the script on a fixture repository, and return the findings by check name."""
    root = make_repo(tmp_path, head_files, base_extra)
    out = tmp_path / "tools.json"
    result = run_script(root, ["--root", str(root), "--base", "base", "--head", "HEAD", "--out", str(out)])
    assert result.returncode == 0, result.stderr
    report = json.loads(out.read_text(encoding="utf-8"))["tool_checks"]
    assert [check["name"] for check in report] == NAMES
    for check in report:
        assert check["passed"] == (not check["findings"])
    return {check["name"]: check["findings"] for check in report}


def load_module(path: Path, name: str) -> ModuleType:
    """Load the module at ``path`` with importlib."""
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module
