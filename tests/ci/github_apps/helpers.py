from __future__ import annotations

# Standard library imports
import json
from pathlib import Path
from typing import Dict, List, cast

# Third-party imports
from pydantic import JsonValue

ROOT = Path(__file__).resolve().parents[3]
APPS = ROOT / ".github" / "apps"
WORKFLOWS = ROOT / ".github" / "workflows"
HARNESS = ROOT / ".claude" / "harness.json"
SECRET_KEYS = ("private_key", "pem", "client_secret", "webhook_secret", "secret")
Manifest = Dict[str, JsonValue]


def load_manifest(name: str) -> Manifest:
    data = json.loads((APPS / f"{name}.json").read_text(encoding="utf-8"))
    assert isinstance(data, dict), name
    return cast(Manifest, data)


def allowed_bots() -> List[str]:
    data = json.loads((APPS / "allowed-bots.json").read_text(encoding="utf-8"))
    return cast(List[str], data["allowed_bots"])


def harness_repo() -> str:
    data = json.loads(HARNESS.read_text(encoding="utf-8"))
    return str(data["repo"])


def bot_login(manifest: Manifest) -> str:
    slug = str(manifest["name"]).lower().replace(" ", "-")
    return f"{slug}[bot]"


def keys_at_any_depth(value: JsonValue) -> List[str]:
    found: List[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            found.append(key)
            found.extend(keys_at_any_depth(child))
    elif isinstance(value, list):
        for child in value:
            found.extend(keys_at_any_depth(child))
    return found
