from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, cast

from pydantic import JsonValue

REPO = "gpbcom/SimpleERP"
BOT = "github-actions[bot]"
SHA = "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678"
LABEL = "needs-maintainer-approval"
SCRIPT = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "work_contract_github.py"
DIGEST_FIELDS = (
    "ticket",
    "kind",
    "study_note",
    "starting_commit",
    "base_branch",
    "acceptance_criteria",
    "shared_contracts",
    "file_ownership",
    "tasks",
    "required_checks",
    "handoff_evidence",
    "version",
)
Contract = Dict[str, JsonValue]


def digest_of(contract: Contract) -> str:
    """Return the content digest of a contract, as E-F25-19 defines it."""
    fields = {name: contract[name] for name in DIGEST_FIELDS}
    return hashlib.sha256(json.dumps(fields, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def a_contract(state: str = "Proposed", version: int = 1) -> Contract:
    """Return a clean contract with no flag, owned by two roles."""
    return {
        "ticket": "T9.01",
        "kind": "feature",
        "study_note": {"pages": ["docs/specs/page.md"], "files": ["src/x.py"]},
        "starting_commit": SHA,
        "base_branch": "develop",
        "acceptance_criteria": [{"id": "AC1", "text": "It works.", "check": "pytest tests", "tasks": ["K1", "K2"]}],
        "shared_contracts": [],
        "file_ownership": {"Test Engineer": ["tests/test_x.py"], "Backend Engineer": ["src/x.py"]},
        "tasks": [
            {
                "id": "K1",
                "title": "Tests",
                "role": "Test Engineer",
                "depends_on": [],
                "files": ["tests/test_x.py"],
                "check": "pytest",
                "failing_test": True,
            },
            {
                "id": "K2",
                "title": "Code",
                "role": "Backend Engineer",
                "depends_on": ["K1"],
                "files": ["src/x.py"],
                "check": "pytest",
                "failing_test": False,
            },
        ],
        "required_checks": ["pytest"],
        "handoff_evidence": ["commits", "changed files", "checks with exit codes", "blockers"],
        "flags": [],
        "version": version,
        "state": state,
        "proposed_on": "2026-01-01T00:00:00Z",
        "approval": None,
        "owner": "alice",
        "history": [],
        "audit": [],
    }


def an_approved_contract() -> Contract:
    """Return a contract in state Approved, with the approval of its own digest."""
    contract = a_contract("Approved")
    contract["approval"] = {
        "by": "alice",
        "version": 1,
        "starting_commit": SHA,
        "digest": digest_of(contract),
        "on": "2026-01-02T00:00:00Z",
    }
    return contract


def an_overlapping_contract() -> Contract:
    """Return a Proposed contract whose file ``src/x.py`` belongs to two roles."""
    contract = a_contract()
    contract["file_ownership"] = {"Test Engineer": ["src/x.py"], "Backend Engineer": ["src/x.py"]}
    contract["flags"] = [
        {
            "kind": "overlap",
            "code": "overlap",
            "subject": "src/x.py",
            "roles": ["Backend Engineer", "Test Engineer"],
            "message": "src/x.py belongs to Backend Engineer and Test Engineer.",
            "accepted": None,
        }
    ]
    return contract


def a_gap_contract() -> Contract:
    """Return a Proposed contract with one open gap on ``docs/y.md``."""
    contract = a_contract()
    contract["flags"] = [
        {
            "kind": "gap",
            "code": "unowned-file",
            "subject": "docs/y.md",
            "roles": [],
            "message": "docs/y.md has no owner.",
            "accepted": None,
        }
    ]
    return contract


def contract_comment(contract: Contract, author: str = BOT, created: str = "2026-01-01T10:00:00Z") -> Contract:
    """Return a comment of ``author`` that shows ``contract`` and carries its marker."""
    marker = "<!-- work-contract\n" + json.dumps(contract) + "\n-->"
    body = f"## Work contract v{contract['version']} ({contract['state']})\n\n" + marker
    return {"author": {"login": author}, "body": body, "createdAt": created}


def a_status(
    contract: Contract, creator: str = BOT, context: str = "work-contract/#7", description: Optional[str] = None
) -> Contract:
    """Return the commit status the approval of ``contract`` leaves, or one that differs on purpose."""
    text = description or f"v{contract['version']} {digest_of(contract)[:12]} approved by alice"
    return {"context": context, "state": "success", "description": text, "creator": {"login": creator}}


def a_world(
    comments: Optional[List[Contract]] = None,
    labels: Optional[List[str]] = None,
    status: Optional[str] = "Ready",
    statuses: Optional[List[Contract]] = None,
    permissions: Optional[Dict[str, str]] = None,
) -> Contract:
    """Return the GitHub the stand-in answers from: one issue #7, some collaborators, the commit statuses."""
    items: List[JsonValue] = [] if status is None else [{"status": {"name": status}}]
    entries: List[JsonValue] = [cast(JsonValue, comment) for comment in (comments or [])]
    issue: Contract = {
        "number": 7,
        "title": "Add the export",
        "body": "Export the ledger.",
        "labels": [{"name": name} for name in (labels or [])],
        "projectItems": items,
        "comments": entries,
    }
    people: Dict[str, JsonValue] = {"alice": "admin", "carol": "maintain", "bob": "write", "dependabot[bot]": "admin"}
    people.update(permissions or {})
    return {
        "bot": BOT,
        "issue": issue,
        "permissions": people,
        "statuses": {SHA: [cast(JsonValue, entry) for entry in (statuses or [])]},
        "posted": [],
        "status_writes": [],
    }


def run_script(tmp_path: Path, world: Contract, *args: str) -> subprocess.CompletedProcess[str]:
    """Run the script with the stand-in gh first on PATH, over ``world``."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    shutil.copyfile(Path(__file__).resolve().parent / "gh_world.py", gh)
    gh.chmod(0o755)
    (tmp_path / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (tmp_path / "calls.jsonl").write_text("", encoding="utf-8")
    env = {
        **os.environ,
        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
        "GH_WORLD": str(tmp_path / "world.json"),
        "GH_CALLS": str(tmp_path / "calls.jsonl"),
    }
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], env=env, capture_output=True, text=True, check=False, cwd=tmp_path
    )


def world_after(tmp_path: Path) -> Contract:
    """Return the world as the last run left it."""
    return cast(Contract, json.loads((tmp_path / "world.json").read_text(encoding="utf-8")))


def posted(tmp_path: Path) -> List[str]:
    """Return the bodies of the comments the script wrote."""
    return [str(body) for body in cast(List[JsonValue], world_after(tmp_path)["posted"])]


def status_writes(tmp_path: Path) -> List[Dict[str, str]]:
    """Return the statuses the script wrote, each with its ``sha``, ``context``, ``state`` and ``description``."""
    return cast(List[Dict[str, str]], world_after(tmp_path)["status_writes"])


def contracts_posted(tmp_path: Path) -> List[Contract]:
    """Return the contracts held by the marker of the comments the script wrote."""
    found: List[Contract] = []
    for body in posted(tmp_path):
        if "<!-- work-contract" in body:
            raw = body.split("<!-- work-contract", 1)[1].rsplit("-->", 1)[0]
            found.append(cast(Contract, json.loads(raw)))
    return found


def first_flag(contract: Contract) -> Dict[str, JsonValue]:
    """Return the first flag of ``contract``."""
    return cast(List[Dict[str, JsonValue]], contract["flags"])[0]


def decide(tmp_path: Path, world: Contract, actor: str, text: str) -> subprocess.CompletedProcess[str]:
    """Run ``decide`` on issue 7 for a comment of ``actor`` holding ``text``."""
    path = tmp_path / "comment.txt"
    path.write_text(text, encoding="utf-8")
    return run_script(
        tmp_path, world, "decide", "--repo", REPO, "--issue", "7", "--actor", actor, "--body-file", str(path)
    )


def gate(tmp_path: Path, world: Contract) -> subprocess.CompletedProcess[str]:
    """Run ``gate`` on issue 7."""
    return run_script(tmp_path, world, "gate", "--repo", REPO, "--issue", "7")
