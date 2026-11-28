from __future__ import annotations

# Standard library imports
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import ModuleType
from typing import Dict, List

REPO_ROOT = Path(__file__).resolve().parents[3]
MODULE_PATH = REPO_ROOT / ".claude" / "scripts" / "verification" / "check_runs.py"
RESULT_KEYS = ["name", "command", "exit_code", "evidence", "status", "reason"]


def load_check_runs() -> ModuleType:
    """Import ``check_runs.py`` by path, when a test runs, so that collection works before it exists."""
    spec = spec_from_file_location("check_runs_under_test", MODULE_PATH)
    assert spec is not None, f"Cannot load {MODULE_PATH}."
    assert spec.loader is not None, f"Cannot load {MODULE_PATH}."
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def a_check(name: str, command: str) -> Dict[str, str]:
    """Return one required check of the work contract."""
    return {"name": name, "command": command}


def run(checks: List[Dict[str, str]], tmp_path: Path, timeout_s: int = 30) -> List[Dict[str, object]]:
    """Run the checks in ``tmp_path`` and return their results."""
    return load_check_runs().run_checks(tmp_path, checks, tmp_path / "evidence", timeout_s)
