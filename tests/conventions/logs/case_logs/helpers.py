from __future__ import annotations

from pathlib import Path
from typing import Dict

SERVICE_FILE = "backend/demo/src/erp_demo/service/item/item.py"
SHARED_FILE = "backend/shared/lib/src/erp_lib/utils/kind.py"
MODELS_FILE = "backend/models/src/erp_models/catalogs/kind.py"
HARNESS_FILE = ".claude/scripts/erp_harness/specs/kind.py"
HEAD = "from __future__ import annotations\n\n"


def write_tree(root: Path, files: Dict[str, str]) -> Path:
    base = {
        "pyproject.toml": "[tool.ruff]\n",
        "backend/demo/Dockerfile": "FROM scratch\n",
        "backend/demo/pyproject.toml": '[project]\nname = "erp-demo"\n',
        "backend/shared/lib/pyproject.toml": '[project]\nname = "erp-lib"\n',
        "backend/models/pyproject.toml": '[project]\nname = "erp-models"\n',
    }
    for name, text in {**base, **files}.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    return root


def matching(cases: str, doc: str = "", prefix: str = "") -> str:
    """Return a module whose method ``Item.pick`` matches ``value`` against the given case blocks."""
    return f"{HEAD}\nclass Item:\n    def pick(self, value: str) -> int:\n{doc}{prefix}        match value:\n{cases}"
