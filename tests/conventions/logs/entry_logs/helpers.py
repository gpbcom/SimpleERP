from __future__ import annotations

import textwrap
from pathlib import Path
from typing import Dict

SERVICE_FILE = "backend/demo/src/erp_demo/service/item/item.py"
REPOSITORY_FILE = "backend/demo/src/erp_demo/storage/item/item.py"
ROUTER = "backend/demo/src/erp_demo/api/v1/items.py"
MOUNTED_FILE = "backend/demo/src/erp_demo/api/a2a/app.py"
SHARED_SERVICE_FILE = "backend/shared/lib/src/erp_lib/service/item/item.py"
MODELS_FILE = "backend/models/src/erp_models/service/item/item.py"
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


def class_with_method(class_line: str, method: str, body: str, decorator: str = "", doc: str = "") -> str:
    return f"{HEAD}\nclass {class_line}:\n{decorator}    {method}:\n{doc}{body}"


def mounted_class(method: str, body: str, doc: str = "") -> str:
    return (
        f"{HEAD}\nclass MountedApp:\n    pass\n\n\nclass Middle(MountedApp):\n    pass\n\n\n"
        f"class Demo(Middle):\n    {method}:\n{doc}{body}"
    )


def endpoint_file(body: str, doc: str = "") -> str:
    """Return a router module whose endpoint holds a method body, written at function level."""
    function_body = textwrap.indent(textwrap.dedent(doc + body).replace("self.", ""), "    ")
    return (
        f"{HEAD}from fastapi import APIRouter\n\nrouter = APIRouter()\n\n\n"
        f'@router.get("/items")\nasync def read() -> int:\n{function_body}'
    )
