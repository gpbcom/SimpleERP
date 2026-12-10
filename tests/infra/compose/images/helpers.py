from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import Dict, List, Optional, cast

# Third-party imports
import yaml
from pydantic import JsonValue

ROOT = Path(__file__).resolve().parents[4]
E2E = ROOT / "compose.e2e.yaml"
COMPOSE = ROOT / "infra" / "compose" / "compose.yaml"
PREFIX = "ghcr.io/gpbcom/simpleerp"
TAG = "0123456789abcdef0123456789abcdef01234567"
SERVICES = ["platform", "backoffice", "postgres"]
# A service of the hosted edition (D388) carries this label, and no profile of the open product runs it.
EDITION_LABEL = "com.simpleerp.edition"
HOSTED = "hosted"
PATTERN = re.compile(r"\$\{(?P<name>[A-Za-z_][A-Za-z0-9_]*)(?:(?P<op>:-|:\?)(?P<arg>[^}]*))?\}")


def environment() -> Dict[str, str]:
    return {"ERP_IMAGE_PREFIX": PREFIX, "ERP_IMAGE_TAG": TAG}


def resolve_one(match: re.Match[str], env: Dict[str, str]) -> str:
    name = match.group("name")
    op: Optional[str] = match.group("op")
    value = env.get(name, "")
    if value:
        return value
    if op == ":-":
        return resolve(match.group("arg"), env)
    if op == ":?":
        raise KeyError(f"{name}: {match.group('arg')}")
    return ""


def resolve(text: str, env: Dict[str, str]) -> str:
    """Resolve ``${VAR}``, ``${VAR:-default}`` and ``${VAR:?message}`` against ``env``."""
    out = ""
    last = 0
    for match in PATTERN.finditer(text):
        out += text[last : match.start()] + resolve_one(match, env)
        last = match.end()
    return out + text[last:]


def services(path: Path, profile: Optional[str] = None) -> Dict[str, Dict[str, JsonValue]]:
    """Return the services of a Compose file, all of them or those that one profile starts."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict), path
    found = cast(Dict[str, Dict[str, JsonValue]], data.get("services", {}))
    if profile is None:
        return found
    return {name: service for name, service in found.items() if profile in cast(List[str], service["profiles"])}


def is_hosted(service: Dict[str, JsonValue]) -> bool:
    labels = service.get("labels")
    return isinstance(labels, dict) and labels.get(EDITION_LABEL) == HOSTED


def image_of(path: Path, profile: Optional[str], service: str, env: Dict[str, str]) -> str:
    """Return the image of a service, named ``<service>-<profile>`` when the profile has its own copy of it."""
    started = services(path, profile)
    found = started.get(f"{service}-{profile}", started.get(service, {}))["image"]
    assert isinstance(found, str), service
    return resolve(found, env)
