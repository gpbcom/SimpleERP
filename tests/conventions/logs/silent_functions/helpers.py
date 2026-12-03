from __future__ import annotations

from pathlib import Path
from typing import Dict

LIBRARY_FILE = "backend/shared/demo/src/erp_demo/thing.py"
SERVICE_FILE = "backend/demo/src/erp_demo/service/item_service.py"
HARNESS_FILE = ".claude/scripts/erp_harness/demo/demo_reader.py"
MODELS_FILE = "backend/models/src/erp_models/demo/thing.py"
MODELS_PART_FILE = "backend/demo/src/erp_demo/models/thing.py"
TESTS_PART_FILE = "backend/demo/src/erp_demo/tests/thing.py"
HEAD = "from __future__ import annotations\n\n"
TWO_STATEMENTS = "        first = 1\n        return first\n"


def write_tree(root: Path, files: Dict[str, str]) -> Path:
    base = {
        "pyproject.toml": "[tool.ruff.lint.per-file-ignores]\n",
        "backend/demo/Dockerfile": "FROM scratch\n",
        "backend/demo/pyproject.toml": '[project]\nname = "erp-demo"\n',
    }
    for name, text in {**base, **files}.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    return root


def a_class(header: str, body: str = TWO_STATEMENTS, decorator: str = "", name: str = "run") -> str:
    method = f"{decorator}    def {name}(self) -> int:\n{body}"
    return f"{HEAD}class Thing{header}:\n{method}"
