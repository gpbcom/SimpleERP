from __future__ import annotations

# Standard library imports
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# First-party imports
from erp_harness.contracts.contract_lifecycle import ContractLifecycle  # noqa: E402

READY = "Ready"


class ContractFactsError(Exception):
    """Raised when the facts of a work contract cannot be read or are not usable."""


def read_contract(path: str) -> Dict:
    """Read the contract file, or raise ``ContractFactsError``."""
    try:
        contract = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ContractFactsError(f"Cannot read the work contract {path}: {type(error).__name__}.") from error
    if not isinstance(contract, dict):
        raise ContractFactsError(f"The work contract {path} is not a json object.")
    return contract


def refuse_unapproved(contract: Dict) -> None:
    """Raise ``ContractFactsError`` unless the contract is Approved and unedited since its approval."""
    verdict = ContractLifecycle().gate(contract, [], READY)
    if not verdict["may_start"]:
        raise ContractFactsError("The work contract is not usable. " + " ".join(verdict["reasons"]))


def resolve_commit(value: Optional[str], top: str) -> str:
    """Return the full sha of a commit in ``top``, or raise ``ContractFactsError``."""
    if not value:
        raise ContractFactsError("The work contract has no starting commit.")
    done = subprocess.run(
        ["git", "-C", top, "rev-parse", "--verify", f"{value}^{{commit}}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if done.returncode != 0:
        raise ContractFactsError(f"The starting commit {value} does not resolve in {top}.")
    return done.stdout.strip()


def role_checks(checks: object, role: str) -> List[str]:
    """Return the checks of one role: its own list, or the contract-wide list."""
    if isinstance(checks, dict):
        return [str(check) for check in checks.get(role) or []]
    if isinstance(checks, list):
        return [str(check) for check in checks]
    return []


def load_contract(path: str, top: str) -> Dict:
    """Return the facts of an approved contract: ownership, tasks and checks per role, and the starting commit.

    Read the facts a worker needs from an approved work contract (BR-F25-22, BR-F25-24, UC-F25-31, D567).

    This file is the only reader of T1.07's work contract in T1.10. It reuses the lifecycle gate of
    ``ContractLifecycle`` of ``erp_harness.contracts`` and never parses the contract rules a second time.

    Raises:
        ContractFactsError: When the file is unreadable, the contract is not Approved or the commit does not resolve.
    """
    contract = read_contract(path)
    refuse_unapproved(contract)
    ownership = {str(role): [str(file) for file in files] for role, files in contract["file_ownership"].items()}
    tasks: Dict[str, List[str]] = {}
    for task in contract.get("tasks") or []:
        tasks.setdefault(str(task["role"]), []).append(str(task["id"]))
    return {
        "path": path,
        "version": contract.get("version"),
        "starting_commit": resolve_commit(contract.get("starting_commit"), top),
        "ownership": ownership,
        "tasks": tasks,
        "required_checks": {role: role_checks(contract.get("required_checks"), role) for role in tasks},
    }
