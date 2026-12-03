from __future__ import annotations

# Standard library imports
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Union

SERVICES_KEY = "services"
PACKAGES_KEY = "packages"
TYPESCRIPT_KEY = "typescript"
REPOSITORY_KEY = "repository"
IMAGES_KEY = "images"
TERRAFORM_KEY = "terraform"
HELM_KEY = "helm"
E2E_KEY = "e2e"
KEYS = [
    SERVICES_KEY,
    PACKAGES_KEY,
    TYPESCRIPT_KEY,
    REPOSITORY_KEY,
    IMAGES_KEY,
    TERRAFORM_KEY,
    HELM_KEY,
    E2E_KEY,
]
SALES = "backend/sales"
STOCK = "backend/stock"
BACKOFFICE = "frontend/backoffice"
CUSTOMER_PORTAL = "frontend/portals/customer"
UI = "frontend/packages/ui"
OPENAPI_DOCUMENT = "openapi.json"
ALL_SERVICES = [SALES, STOCK]
ALL_PACKAGES = ["backend/models", "backend/shared/logging", "plugins/hello", "sdk"]
ALL_TYPESCRIPT = [BACKOFFICE, UI, CUSTOMER_PORTAL]
ALL_TERRAFORM = [
    "infra/terraform/modules/clouds/ovhcloud",
    "infra/terraform/modules/network",
    "infra/terraform/ovhcloud",
    "infra/terraform/scaleway",
]
ALL_IMAGES: List[Dict[str, str]] = [
    {"folder": SALES, "name": "sales"},
    {"folder": STOCK, "name": "stock"},
    {"folder": BACKOFFICE, "name": "backoffice"},
    {"folder": CUSTOMER_PORTAL, "name": "portal-customer"},
]
REPO_FILES: Dict[str, str] = {
    f"{SALES}/pyproject.toml": "[project]\nname = 'sales'\n",
    f"{SALES}/Dockerfile": "FROM scratch\n",
    f"{STOCK}/pyproject.toml": "[project]\nname = 'stock'\n",
    f"{STOCK}/Dockerfile": "FROM scratch\n",
    "backend/drafts/pyproject.toml": "[project]\nname = 'drafts'\n",
    "backend/_template/pyproject.toml": "[project]\nname = 'template'\n",
    "backend/_template/Dockerfile": "FROM scratch\n",
    "backend/.hidden/pyproject.toml": "[project]\nname = 'hidden'\n",
    "backend/.hidden/Dockerfile": "FROM scratch\n",
    "backend/README.md": "Back end.\n",
    "backend/models/pyproject.toml": "[project]\nname = 'erp-models'\n",
    "backend/shared/logging/pyproject.toml": "[project]\nname = 'erp-logging'\n",
    "plugins/hello/pyproject.toml": "[project]\nname = 'hello'\n",
    "sdk/pyproject.toml": "[project]\nname = 'erp-sdk'\n",
    f"{BACKOFFICE}/package.json": "{}\n",
    f"{BACKOFFICE}/Dockerfile": "FROM scratch\n",
    f"{CUSTOMER_PORTAL}/package.json": "{}\n",
    f"{CUSTOMER_PORTAL}/Dockerfile": "FROM scratch\n",
    f"{UI}/package.json": "{}\n",
    f"{UI}/Dockerfile": "FROM scratch\n",
    "frontend/mobile/README.md": "Not started.\n",
    "infra/terraform/modules/network/main.tf": "# network\n",
    "infra/terraform/modules/clouds/ovhcloud/main.tf": "# ovhcloud module\n",
    "infra/terraform/ovhcloud/main.tf": "# ovhcloud root\n",
    "infra/terraform/scaleway/main.tf": "# scaleway root\n",
    "infra/terraform/ovhcloud/tests/ovhcloud.tftest.hcl": "# test\n",
    "infra/terraform/ovhcloud/.terraform/modules/x/main.tf": "# cache\n",
    "infra/terraform/README.md": "Terraform.\n",
    "infra/helm/Chart.yaml": "apiVersion: v2\nname: simpleerp\nversion: 0.1.0\n",
}


def script_path() -> Path:
    return Path(__file__).resolve().parents[3] / ".github" / "scripts" / "changes" / "detect_changes.py"


def write_repo(root: Path) -> None:
    for relative, content in REPO_FILES.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def write_repo_without_front_ends(root: Path) -> None:
    write_repo(root)
    shutil.rmtree(root / "frontend")


def run_detector(root: Path, changed: List[str], *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script_path()), "--root", str(root), *args],
        input="\n".join(changed) + "\n",
        capture_output=True,
        text=True,
        check=False,
    )


def outputs(result: subprocess.CompletedProcess[str]) -> Dict[str, str]:
    return dict(line.split("=", 1) for line in result.stdout.splitlines())


def compact(value: Union[List[str], List[Dict[str, str]]]) -> str:
    return json.dumps(value, separators=(",", ":"))


def nothing() -> Dict[str, str]:
    return {
        SERVICES_KEY: "[]",
        PACKAGES_KEY: "[]",
        TYPESCRIPT_KEY: "[]",
        REPOSITORY_KEY: "false",
        IMAGES_KEY: "[]",
        TERRAFORM_KEY: "[]",
        HELM_KEY: "false",
        E2E_KEY: "false",
    }


def everything() -> Dict[str, str]:
    return {
        SERVICES_KEY: compact(ALL_SERVICES),
        PACKAGES_KEY: compact(ALL_PACKAGES),
        TYPESCRIPT_KEY: compact(sorted(ALL_TYPESCRIPT)),
        REPOSITORY_KEY: "true",
        IMAGES_KEY: compact(sorted(ALL_IMAGES, key=lambda image: image["folder"])),
        TERRAFORM_KEY: compact(ALL_TERRAFORM),
        HELM_KEY: "true",
        E2E_KEY: "true",
    }


def detect(root: Path, changed: List[str], *args: str) -> Dict[str, str]:
    write_repo(root)
    result = run_detector(root, changed, *args)
    assert result.returncode == 0, result.stderr
    return outputs(result)
