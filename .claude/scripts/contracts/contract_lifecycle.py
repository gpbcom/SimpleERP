"""Move a work contract through its lifecycle: propose, approve, revise, refuse, change and gate.

UC-F25-30 and BR-F25-23: an approval belongs to one version and one digest of the content, any change after it goes
back to Draft, and an agent approving is refused and audited. BR-F25-07 and D434: the approval label back on the
ticket, or the ticket out of Ready, refuses the approval and stops the run.
"""

from __future__ import annotations

# Standard library imports
import hashlib
import json
import sys
from copy import deepcopy
from pathlib import Path
from types import ModuleType
from typing import Dict, List, Optional

# First-party imports
sys.path.insert(0, str(Path(__file__).resolve().parent))
import contract_check  # noqa: E402

DIGEST_FIELDS: List[str] = [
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
]
CONTENT_FIELDS: List[str] = [name for name in DIGEST_FIELDS if name != "version"]
APPROVAL_LABEL = "needs-maintainer-approval"
REGISTRY = "contract_lifecycle_registry"
READY = "Ready"
ARCHITECT = "Architect"
END_STATES: List[str] = ["Refused", "Closed", "Abandoned"]
REASON_ACTIONS: List[str] = ["revise", "refuse", "accept-gap"]
ACTIONS: List[str] = ["approve", "revise", "refuse", "accept-gap"]


def _shared_exception() -> type:
    """Return the one ``ContractTransitionRefused`` class, kept in ``sys.modules`` across loads of this file.

    The tests load this file by path again at every call, so a class defined here would differ from one load to the
    next, and ``pytest.raises`` would never match what ``propose`` raised. The first load registers the class.
    """
    registry = sys.modules.get(REGISTRY)
    if registry is None:
        registry = ModuleType(REGISTRY)
        registry.ContractTransitionRefused = type(
            "ContractTransitionRefused",
            (Exception,),
            {"__doc__": "Raised when a contract cannot make the transition asked of it.", "__module__": REGISTRY},
        )
        sys.modules[REGISTRY] = registry
    return registry.ContractTransitionRefused


ContractTransitionRefused = _shared_exception()


def digest(contract: Dict) -> str:
    """Return the SHA-256 hex digest of the content of a contract (version included)."""
    fields = {name: contract.get(name) for name in DIGEST_FIELDS}
    text = json.dumps(fields, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _audited(contract: Dict, actor: str, action: str, result: str, reason: str, now: str) -> Dict:
    """Return a copy of the contract with one audit entry added."""
    copy = deepcopy(contract)
    copy.setdefault("audit", [])
    copy["audit"].append(
        {
            "actor": actor,
            "action": action,
            "version": contract.get("version"),
            "result": result,
            "reason": reason,
            "on": now,
        }
    )
    return copy


def _refusal(contract: Dict, decision: Dict, reasons: List[str], stop_run: bool, now: str) -> Dict:
    """Build the result of a refused decision: the state is unchanged and the refusal is audited."""
    action = str(decision.get("action"))
    updated = _audited(contract, str(decision.get("actor")), action, "refused", " ".join(reasons), now)
    return {"contract": updated, "result": "refused", "stop_run": stop_run, "reasons": reasons}


def _applied(contract: Dict, decision: Dict, reason: str, now: str) -> Dict:
    """Build the result of an applied decision, audited."""
    updated = _audited(contract, str(decision.get("actor")), str(decision.get("action")), "applied", reason, now)
    return {"contract": updated, "result": "applied", "stop_run": False, "reasons": []}


def _label_reasons(ticket_labels: List[str], ticket_status: str) -> List[str]:
    """Return why the ticket's label or status stops an approval or a start."""
    reasons: List[str] = []
    if APPROVAL_LABEL in ticket_labels:
        reasons.append(f"The ticket carries the label {APPROVAL_LABEL}. The maintainer's approval is withdrawn.")
    if ticket_status != READY:
        reasons.append(f"The ticket is in {ticket_status!r}, not in {READY}.")
    return reasons


def _approval_blockers(contract: Dict) -> Dict[str, List]:
    """Re-run the check and return the sentences of the overlaps, then those of the open gaps and errors."""
    checked = contract_check.check_contract(contract)
    overlaps = [flag["message"] for flag in checked["flags"] if flag["kind"] == "overlap"]
    open_items = [flag["message"] for flag in checked["flags"] if flag["kind"] == "gap" and not flag["accepted"]]
    return {"flags": checked["flags"], "overlaps": overlaps, "open": checked["errors"] + open_items}


def _accept_gap(contract: Dict, decision: Dict, now: str) -> Dict:
    """Mark the gap named by the decision's subject as accepted, or refuse when it is no gap."""
    subject = decision.get("subject")
    for flag in contract.get("flags", []):
        if flag.get("subject") != subject:
            continue
        if flag.get("kind") == "overlap":
            reasons = [f"The overlap on {subject} can never be accepted. Change the file ownership instead."]
            return _refusal(contract, decision, reasons, False, now)
        result = _applied(contract, decision, str(decision.get("comment")), now)
        for item in result["contract"]["flags"]:
            if item.get("subject") == subject:
                item["accepted"] = {"by": decision.get("actor"), "reason": decision.get("comment"), "on": now}
        return result
    return _refusal(contract, decision, [f"The contract has no gap named {subject!r}."], False, now)


def _approve(contract: Dict, decision: Dict, now: str) -> Dict:
    """Approve the contract, or refuse for the first reason among the overlap and the open gaps."""
    blockers = _approval_blockers(contract)
    if blockers["overlaps"]:
        return _refusal(contract, decision, blockers["overlaps"], False, now)
    if blockers["open"]:
        return _refusal(contract, decision, blockers["open"], False, now)
    result = _applied(contract, decision, str(decision.get("comment") or ""), now)
    approved = result["contract"]
    approved["flags"] = blockers["flags"]
    approved["state"] = "Approved"
    approved["approval"] = {
        "by": decision.get("actor"),
        "version": contract.get("version"),
        "starting_commit": contract.get("starting_commit"),
        "digest": digest(contract),
        "on": now,
    }
    return result


def propose(contract: Dict, now: str) -> Dict:
    """Move a Draft contract to Proposed, storing the flags of its check and the date.

    Raises:
        ContractTransitionRefused: When the state is not Draft or the check finds errors.
    """
    if contract.get("state") != "Draft":
        raise ContractTransitionRefused(f"Only a Draft contract can be proposed. This one is {contract.get('state')}.")
    checked = contract_check.check_contract(contract)
    if checked["errors"]:
        raise ContractTransitionRefused("The contract breaks field rules. " + " ".join(checked["errors"]))
    proposed = deepcopy(contract)
    proposed["flags"] = checked["flags"]
    proposed["state"] = "Proposed"
    proposed["proposed_on"] = now
    return proposed


def decide(contract: Dict, decision: Dict, now: str) -> Dict:
    """Apply a maintainer's decision to a Proposed contract.

    Returns:
        Dict: ``contract`` (a new one), ``result`` (``applied`` or ``refused``), ``stop_run`` and ``reasons``.
    """
    action = decision.get("action")
    if decision.get("actor_is_agent") or not decision.get("actor_is_maintainer"):
        reasons = ["Only a maintainer can decide on a work contract. An agent never can."]
        return _refusal(contract, decision, reasons, False, now)
    if action not in ACTIONS:
        return _refusal(contract, decision, [f"The action {action!r} is unknown."], False, now)
    if action == "approve":
        labels = [str(label) for label in decision.get("ticket_labels") or []]
        reasons = _label_reasons(labels, str(decision.get("ticket_status") or ""))
        if reasons:
            return _refusal(contract, decision, reasons, True, now)
    if contract.get("state") != "Proposed":
        reasons = [f"Only a Proposed contract can be decided. This one is {contract.get('state')}."]
        return _refusal(contract, decision, reasons, False, now)
    if decision.get("version") != contract.get("version"):
        sentence = (
            f"The decision is for version {decision.get('version')}. The contract is at {contract.get('version')}."
        )
        return _refusal(contract, decision, [sentence], False, now)
    if action in REASON_ACTIONS and not str(decision.get("comment") or "").strip():
        return _refusal(contract, decision, [f"The action {action} needs a comment."], False, now)
    if action == "accept-gap":
        return _accept_gap(contract, decision, now)
    if action == "approve":
        return _approve(contract, decision, now)
    result = _applied(contract, decision, str(decision.get("comment")), now)
    result["contract"]["state"] = "Draft" if action == "revise" else "Refused"
    result["contract"]["approval"] = None
    return result


def change(contract: Dict, revised: Dict, actor_role: str, now: str) -> Dict:
    """Replace the content of a contract. A different content raises the version and returns it to Draft.

    Raises:
        ContractTransitionRefused: When the role is not the Architect or the contract is in an end state.
    """
    if actor_role != ARCHITECT:
        raise ContractTransitionRefused(f"Only the {ARCHITECT} can change a work contract, not {actor_role!r}.")
    if contract.get("state") in END_STATES:
        raise ContractTransitionRefused(f"A contract in the state {contract.get('state')} cannot be changed.")
    candidate = deepcopy(contract)
    for name in CONTENT_FIELDS:
        candidate[name] = deepcopy(revised.get(name))
    if digest(candidate) == digest(contract):
        return deepcopy(contract)
    new_version = int(contract.get("version") or 0) + 1
    candidate["version"] = new_version
    candidate["state"] = "Draft"
    candidate["approval"] = None
    candidate["flags"] = []
    candidate["proposed_on"] = None
    previous = {name: deepcopy(contract.get(name)) for name in DIGEST_FIELDS}
    candidate["history"] = list(contract.get("history") or []) + [
        {"version": contract.get("version"), "digest": digest(contract), "content": previous, "on": now}
    ]
    updated = _audited(candidate, actor_role, "change", "applied", "The content changed.", now)
    updated["audit"][-1]["version"] = new_version
    return updated


def gate(contract: Dict, ticket_labels: List[str], ticket_status: str) -> Dict:
    """Tell whether a worker may start: an approved, unedited contract of a ticket in Ready with no approval label."""
    reasons: List[str] = []
    approval: Optional[Dict] = contract.get("approval") if isinstance(contract.get("approval"), dict) else None
    if contract.get("state") != "Approved":
        reasons.append(f"The contract is {contract.get('state')}, not Approved.")
    if approval is None:
        reasons.append("The contract has no approval record.")
    else:
        if approval.get("version") != contract.get("version"):
            reasons.append("The approval is for another version of the contract.")
        if approval.get("digest") != digest(contract):
            reasons.append("The contract changed after its approval.")
    reasons.extend(_label_reasons(list(ticket_labels), ticket_status))
    return {"may_start": not reasons, "reasons": reasons}


def abandon(contract: Dict, reason: str, now: str) -> Dict:
    """End a contract that is not worked any more.

    Raises:
        ContractTransitionRefused: When the contract is already in an end state.
    """
    if contract.get("state") in END_STATES:
        raise ContractTransitionRefused(f"A contract in the state {contract.get('state')} cannot be abandoned.")
    updated = _audited(contract, "system", "abandon", "applied", reason, now)
    updated["state"] = "Abandoned"
    return updated
