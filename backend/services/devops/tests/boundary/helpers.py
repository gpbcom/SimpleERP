from __future__ import annotations

import os
import tomllib
from pathlib import Path
from typing import Dict, Optional

SERVICE_ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILE = "backend/services/platform/src/erp_platform/api/app_factory.py"


def agpl_root() -> Optional[Path]:
    """Find the AGPL sources: ``ERP_AGPL_SOURCES``, else the first parent of the service named ``simpleerp``."""
    configured = os.environ.get("ERP_AGPL_SOURCES")
    if configured:
        return Path(configured)
    for parent in SERVICE_ROOT.parents:
        pyproject = parent / "pyproject.toml"
        if pyproject.is_file():
            try:
                name = tomllib.loads(pyproject.read_text(encoding="utf-8")).get("project", {}).get("name")
            except tomllib.TOMLDecodeError:
                continue
            if name == "simpleerp":
                return parent
    return None


OWN_CODE = (
    "class Invoice:\n"
    "    def __init__(self, total: int) -> None:\n"
    "        self.total = total\n"
    "\n"
    "    def doubled(self) -> int:\n"
    "        return self.total * 2\n"
    "\n"
    "    def label(self) -> str:\n"
    "        return f'invoice {self.total}'\n"
)

FAKE_AGPL: Dict[str, str] = {
    "pyproject.toml": '[project]\nname = "fakeerp"\nversion = "0.1.0"\n',
    "backend/shared/config/pyproject.toml": '[project]\nname = "erp-config"\nversion = "0.1.0"\n',
    "backend/shared/config/src/erp_config/__init__.py": "",
    "backend/shared/config/src/erp_config/loading/__init__.py": "",
    "backend/shared/config/src/erp_config/loading/app_config_loader.py": (
        "class AppConfigLoader:\n"
        "    def __init__(self, path: str) -> None:\n"
        "        self.path = path\n"
        "\n"
        "    def load(self) -> str:\n"
        "        return self.path\n"
    ),
}


def write(root: Path, files: Dict[str, str]) -> None:
    for relative, text in files.items():
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")


def real_source() -> str:
    root = agpl_root()
    assert root is not None, "The AGPL sources are not found. Set ERP_AGPL_SOURCES."
    return (root / SOURCE_FILE).read_text(encoding="utf-8")
