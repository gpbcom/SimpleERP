from __future__ import annotations

from pathlib import Path
from typing import Dict

ROUTER = "backend/demo/src/erp_demo/api/v1/items.py"
OTHER_ROUTER = "backend/demo/src/erp_demo/api/v1/another.py"
SERVICE_FILE = "backend/demo/src/erp_demo/service/item_service.py"
NO_DOCKERFILE_ROUTER = "backend/plain/src/erp_plain/api/v1/items.py"
HEAD = "from __future__ import annotations\n\nfrom fastapi import APIRouter\n\nrouter = APIRouter()\n\n"


def write_tree(root: Path, files: Dict[str, str]) -> Path:
    base = {
        "pyproject.toml": "[tool.ruff]\n",
        "backend/demo/Dockerfile": "FROM scratch\n",
        "backend/demo/pyproject.toml": '[project]\nname = "erp-demo"\n',
    }
    for name, text in {**base, **files}.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    return root


def function_endpoint(body: str) -> str:
    return HEAD + '@router.get("/items")\nasync def read() -> str:\n' + body + "    return 'x'\n"


def registered_endpoint(register: str, body: str, handler: str = "handler") -> str:
    return (
        "from __future__ import annotations\n\n\nclass ItemRouter:\n"
        "    def __init__(self, router: object) -> None:\n"
        f"        router.{register}\n\n"
        f"    async def {handler}(self) -> str:\n" + body + "        return 'x'\n"
    )
