from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import List

import yaml

from erp_harness.models.json_types import JsonTypes
from tests.infra.compose.images.helpers import COMPOSE, resolve

GITIGNORE = COMPOSE.parent / ".gitignore"
SERVICES = ["backoffice", "platform", "postgres"]


def load() -> JsonTypes.Object:
    """Load the Compose file as a mapping."""
    loaded = yaml.safe_load(COMPOSE.read_text(encoding="utf-8"))
    assert isinstance(loaded, dict)
    return loaded


def variable_names(image: str) -> List[str]:
    """Return the names of the ``${NAME...}`` variables of an image reference, in order."""
    return re.findall(r"\$\{([A-Za-z_][A-Za-z0-9_]*)", image)


def docker_available() -> bool:
    """Tell whether the ``docker compose`` command can be run."""
    if shutil.which("docker") is None:
        return False
    result = subprocess.run(["docker", "compose", "version"], capture_output=True, check=False)
    return result.returncode == 0


def sandbox(tmp_path: Path) -> Path:
    """Copy the Compose file to ``tmp_path`` with a throwaway file for every ``file:`` secret."""
    target = tmp_path / "compose"
    target.mkdir()
    shutil.copy(COMPOSE, target / COMPOSE.name)
    secrets = load().get("secrets") or {}
    assert isinstance(secrets, dict)
    for secret in secrets.values():
        if isinstance(secret, dict) and isinstance(secret.get("file"), str):
            secret_file = (target / resolve(str(secret["file"]), {})).resolve()
            secret_file.parent.mkdir(parents=True, exist_ok=True)
            secret_file.write_text("throwaway\n", encoding="utf-8")
    return target


def compose(directory: Path, profiles: List[str], *args: str) -> subprocess.CompletedProcess[str]:
    """Run ``docker compose`` with some profiles in ``directory``, with ``ERP_IMAGE_TAG`` as the only ERP variable."""
    env = {key: value for key, value in os.environ.items() if not key.startswith("ERP_")}
    env["ERP_IMAGE_TAG"] = "test"
    command = ["docker", "compose", "-f", str(directory / COMPOSE.name)]
    for name in profiles:
        command += ["--profile", name]
    return subprocess.run(
        command + list(args),
        capture_output=True,
        text=True,
        check=False,
        encoding="utf-8",
        env=env,
        cwd=str(directory),
    )
