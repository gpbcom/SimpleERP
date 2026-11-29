from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict

# Third-party imports
import pytest

PLATFORM_README = (
    "# Platform\n"
    "\n"
    "[the docs](../../../docs/a.md)\n"
    "[the models](../../models/README.md)\n"
    "[the other service](../devops/README.md)\n"
    "[a file of the folder](pyproject.toml)\n"
    '<a href="../../../docs/a.md">html</a>\n'
)

DEVOPS_README = "# Devops\n\n[the platform](../platform/README.md)\n[the docs](../../../docs/a.md)\n"

D576_PAGE = "docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md"

TREE: Dict[str, str] = {
    "backend/services/platform/Dockerfile": "FROM scratch\n",
    "backend/services/platform/pyproject.toml": "[project]\nname = 'platform'\n",
    "backend/services/platform/README.md": PLATFORM_README,
    "backend/services/devops/Dockerfile": "FROM scratch\n",
    "backend/services/devops/pyproject.toml": "[project]\nname = 'devops'\n",
    "backend/services/devops/README.md": DEVOPS_README,
    "backend/services/README.md": "# Services\n\nSee backend/services/platform/x.\n",
    "backend/models/README.md": "# Models\n",
    "docs/a.md": "See backend/services/platform/x and /backend/services/devops/y.\n",
    D576_PAGE: "Was backend/services/platform/x.\n",
    "docs/tickets/T9.99/TICKET.md": "Touches backend/services/platform/x.\n",
    ".claude/x.md": "Touches backend/services/platform/x.\n",
    "tests/harness/x.py": "PATH = 'backend/services/platform/x'\n",
    "frontend/node_modules/x/README.md": "Touches backend/services/platform/x.\n",
}


@pytest.fixture
def a_tree(tmp_path: Path) -> Path:
    """Build the small repository, with two services under ``backend/services/``, in ``tmp_path``."""
    for name, text in TREE.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text, encoding="utf-8")
    return tmp_path
