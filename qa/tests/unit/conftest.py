from __future__ import annotations

import shutil
from pathlib import Path

import pytest

QA_ROOT = Path(__file__).resolve().parents[2]
COPIED = ("CLAUDE.md", "docs", "contracts", "config", ".claude/agents", "tools/mermaid")


@pytest.fixture
def qa_root() -> Path:
    """The real QA root of this checkout."""
    return QA_ROOT


@pytest.fixture
def tmp_qa_root(tmp_path: Path) -> Path:
    """A copy of the QA root's documents, contracts, configuration and agents, to break without harm."""
    root = tmp_path / "qa"
    root.mkdir()
    for name in COPIED:
        source = QA_ROOT / name
        target = root / name
        if source.is_dir():
            shutil.copytree(source, target)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    modules = QA_ROOT / "node_modules"
    if modules.is_dir():
        (root / "node_modules").symlink_to(modules, target_is_directory=True)
    return root


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"
