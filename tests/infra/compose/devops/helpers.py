from __future__ import annotations

import json
import os
import secrets
import shutil
import subprocess
import urllib.request
import uuid
from pathlib import Path
from typing import ClassVar, Dict, List, Optional


class DevopsStack:
    ROOT: ClassVar[Path] = Path(__file__).resolve().parents[4]
    COMPOSE: ClassVar[List[str]] = ["docker", "compose", "-f", "infra/compose/compose.yaml", "--profile", "devops"]
    PASSWORDS: ClassVar[List[str]] = ["owner-password", "service-password", "loader-password"]
    UP_TIMEOUT_S: ClassVar[int] = 900
    COMMAND_TIMEOUT_S: ClassVar[int] = 180

    def __init__(self, secrets_dir: Path) -> None:
        self.secrets_dir = secrets_dir
        self.project = f"erp-devops-test-{uuid.uuid4().hex[:10]}"
        self.env: Dict[str, str] = {
            **os.environ,
            "ERP_IMAGE_PREFIX": self.project,
            "ERP_IMAGE_TAG": "test",
            "ERP_DEVOPS_API_PORT": "0",
            "ERP_DEVOPS_PORT": "0",
            "ERP_DEVOPS_SECRETS_DIR": str(secrets_dir),
        }

    @classmethod
    def docker_runs(cls) -> bool:
        if shutil.which("docker") is None:
            return False
        return subprocess.run(["docker", "info"], capture_output=True, timeout=60, check=False).returncode == 0

    def write_passwords(self) -> None:
        self.secrets_dir.chmod(0o755)
        for name in self.PASSWORDS:
            path = self.secrets_dir / name
            path.write_text(secrets.token_urlsafe(24) + "\n", encoding="utf-8")
            path.chmod(0o644)

    def compose(self, *arguments: str, timeout_s: int = COMMAND_TIMEOUT_S) -> str:
        result = subprocess.run(
            [*self.COMPOSE, "-p", self.project, *arguments],
            capture_output=True,
            text=True,
            env=self.env,
            cwd=self.ROOT,
            timeout=timeout_s,
            check=False,
        )
        assert result.returncode == 0, f"{arguments}\n{result.stdout[-3000:]}\n{result.stderr[-6000:]}"
        return result.stdout

    def up(self, *arguments: str) -> None:
        self.compose("up", "--detach", "--wait", *arguments, "devops", timeout_s=self.UP_TIMEOUT_S)

    def remove(self) -> None:
        subprocess.run(
            [*self.COMPOSE, "-p", self.project, "down", "--volumes", "--timeout", "5"],
            capture_output=True,
            env=self.env,
            cwd=self.ROOT,
            timeout=self.COMMAND_TIMEOUT_S,
            check=False,
        )
        subprocess.run(
            ["docker", "image", "rm", "--force", f"{self.project}-devops:test"],
            capture_output=True,
            timeout=self.COMMAND_TIMEOUT_S,
            check=False,
        )

    def call(self, method: str, path: str, body: Optional[Dict[str, str]] = None) -> str:
        address = self.compose("port", "devops", "8000").strip()
        request = urllib.request.Request(  # noqa: S310
            f"http://{address}{path}",
            method=method,
            data=None if body is None else json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json", "X-SimpleERP-Role": "maintainer"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310
            return str(response.read().decode("utf-8"))
