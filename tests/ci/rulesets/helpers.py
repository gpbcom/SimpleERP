from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, cast

# Third-party imports
from pydantic import JsonValue

REPO = "gpbcom/SimpleERP"
WRITE_FAILURE = "Upgrade to GitHub Pro or make this repository public to enable this feature."
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over the rulesets of one repository kept in world.json: {"rulesets": [...], "fail_writes": bool}.
import json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")

def save():
    (here / "world.json").write_text(json.dumps(world))

def body():
    return json.loads(Path(args[args.index("--input") + 1]).read_text())

method = args[args.index("-X") + 1] if "-X" in args else "GET"
path = next((a for a in args if a.startswith("repos/")), "")
parts = path.split("/")
if args[0] != "api" or len(parts) < 4 or parts[3] != "rulesets":
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
rulesets = world["rulesets"]
if method == "GET" and len(parts) == 4:
    print(json.dumps([{"id": r["id"], "name": r["name"]} for r in rulesets]))
elif method == "GET":
    found = [r for r in rulesets if str(r["id"]) == parts[4]]
    if not found:
        print("Not Found", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(found[0]))
elif world.get("fail_writes"):
    print("gh: " + world["write_failure"] + " (HTTP 403)", file=sys.stderr)
    sys.exit(1)
elif method == "POST":
    new = {**body(), "id": max([r["id"] for r in rulesets] + [0]) + 1, "source_type": "Repository"}
    rulesets.append(new)
    save()
    print(json.dumps(new))
elif method == "PUT":
    for position, current in enumerate(rulesets):
        if str(current["id"]) == parts[4]:
            rulesets[position] = {**body(), "id": current["id"], "source_type": "Repository"}
    save()
    print(json.dumps({"id": int(parts[4])}))
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
"""


def ruleset(
    name: str = "protect-develop", enforcement: str = "active", rules: Optional[List[str]] = None
) -> Dict[str, JsonValue]:
    """Return a fixture ruleset of the shape GitHub's API takes, with one rule per type name in ``rules``."""
    types = rules if rules is not None else ["deletion", "non_fast_forward", "pull_request"]
    return {
        "name": name,
        "target": "branch",
        "enforcement": enforcement,
        "conditions": {"ref_name": {"include": ["refs/heads/develop"], "exclude": []}},
        "rules": [{"type": kind} for kind in types],
    }


def on_github(source: Dict[str, JsonValue], ruleset_id: int, **changes: JsonValue) -> Dict[str, JsonValue]:
    """Return ``source`` as GitHub holds it: with its id and server-side keys, and ``changes`` applied."""
    return {**source, "id": ruleset_id, "source_type": "Repository", "node_id": f"RRS_{ruleset_id}", **changes}


def write_folder(tmp_path: Path, *rulesets: Dict[str, JsonValue]) -> Path:
    """Write each ruleset as ``<name>.json`` in a folder of ``tmp_path`` and return the folder."""
    folder = tmp_path / "rulesets"
    folder.mkdir(exist_ok=True)
    for source in rulesets:
        (folder / f"{source['name']}.json").write_text(json.dumps(source), encoding="utf-8")
    return folder


def write_world(tmp_path: Path, *rulesets: Dict[str, JsonValue], fail_writes: bool = False) -> None:
    """Write the stand-in gh and the rulesets GitHub holds (each with its ``id``), and empty its call log."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    world: Dict[str, JsonValue] = {
        "rulesets": cast(List[JsonValue], list(rulesets)),
        "fail_writes": fail_writes,
        "write_failure": WRITE_FAILURE,
    }
    (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")


def read_world(tmp_path: Path) -> List[Dict[str, JsonValue]]:
    """Return the rulesets GitHub holds after the runs so far."""
    world = json.loads((tmp_path / "bin" / "world.json").read_text(encoding="utf-8"))
    return cast(List[Dict[str, JsonValue]], world["rulesets"])


def run_script(tmp_path: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """Run ``rulesets.py`` with the stand-in gh first on ``PATH``, after ``write_world``."""
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "repository" / "rulesets.py"
    env = {**os.environ, "PATH": f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}"}
    return subprocess.run([sys.executable, str(script), *args], env=env, capture_output=True, text=True, check=False)


def calls(tmp_path: Path) -> List[List[str]]:
    """Return the arguments of every gh call so far."""
    lines = (tmp_path / "bin" / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return [cast(List[str], json.loads(line)) for line in lines]


def writes(tmp_path: Path) -> List[List[str]]:
    """Return the gh calls so far that create or replace a ruleset."""
    return [call for call in calls(tmp_path) if "POST" in call or "PUT" in call]
