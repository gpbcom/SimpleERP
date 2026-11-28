from __future__ import annotations

# Standard library imports
import subprocess
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import ModuleType
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[3]
SIGNALS_PATH = ROOT / ".claude" / "scripts" / "verification" / "signals.py"

REAL_SPEC = (
    "import { test } from '@playwright/test';\ntest('opens', async ({ page }) => {\n  await page.goto('/');\n});\n"
)
MOCKED_SPEC = (
    "import { test } from '@playwright/test';\n"
    "test('opens', async ({ page }) => {\n"
    "  await page.route('**/api/**', (route) => route.fulfill({ status: 200 }));\n"
    "});\n"
)


def signals_module() -> ModuleType:
    spec = spec_from_file_location("signals", SIGNALS_PATH)
    assert spec is not None
    assert spec.loader is not None
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def git(top: Path, *arguments: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(top), *arguments], check=True, capture_output=True, text=True, encoding="utf-8"
    )
    return done.stdout.strip()


def write(top: Path, relative: str, content: str) -> None:
    path = top / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def a_repository(top: Path, files: Dict[str, str]) -> str:
    top.mkdir(parents=True, exist_ok=True)
    git(top, "init", "-q", "-b", "develop")
    git(top, "config", "user.email", "test@example.com")
    git(top, "config", "user.name", "Test")
    write(top, "README.md", "base\n")
    for relative, content in files.items():
        write(top, relative, content)
    git(top, "add", "-A")
    git(top, "commit", "-q", "-m", "base")
    return git(top, "rev-parse", "HEAD")


def a_commit(top: Path, files: Dict[str, str]) -> str:
    for relative, content in files.items():
        write(top, relative, content)
    git(top, "add", "-A")
    git(top, "commit", "-q", "-m", "change")
    return git(top, "rev-parse", "HEAD")


def a_check(name: str, command: str, status: str = "passed") -> Dict[str, object]:
    return {"name": name, "command": command, "status": status}


def a_criterion(identifier: str, check: str) -> Dict[str, str]:
    return {"id": identifier, "check": check}


def kinds(found: List[Dict[str, object]]) -> List[str]:
    return sorted(str(signal["kind"]) for signal in found)
