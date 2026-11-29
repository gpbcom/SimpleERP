from __future__ import annotations

# Standard library imports
import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Callable, Dict, List

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "verification")]

# First-party imports
from verification import (  # noqa: E402
    BLOCKED,
    CHANGES_REQUESTED,
    Record,
    VerificationError,
    full_commit,
    items_of,
    latest_verification,
    load_contract,
    load_verifications,
    store_dir,
    top_of,
)
from weakening import find_weakenings  # noqa: E402

MAX_REPAIR_CYCLES = 2
MAINTAINER = "maintainer"
RELEASE_ENGINEER = "release engineer"
CODE_REVIEWER = "code reviewer"
OPEN = "open"
REPAIRED = "repaired"
ESCALATED = "escalated"


class RepairError(Exception):
    """Raised when a command is refused, with the reason for the person or the agent."""


class Escalation(Exception):
    """Raised when a command sends the work to the maintainer, with the blocker already written."""

    def __init__(self, blocker: Record) -> None:
        """Keep the blocker that was written for the maintainer."""
        super().__init__(str(blocker["reason"]))
        self.blocker = blocker


def now() -> str:
    """Return the current time in UTC, to the second."""
    return datetime.now(UTC).isoformat(timespec="seconds")


def ticket_folder(top: Path, ticket: str) -> Path:
    """Return the folder of the ticket in the git common directory."""
    return store_dir(top, ticket).parent


def load_json(path: Path, default: Record) -> Record:
    """Read a JSON object, or return ``default`` when the file does not exist."""
    if not path.is_file():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: object) -> None:
    """Write JSON to ``path``, replacing the file as a whole."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def load_state(top: Path, ticket: str) -> Record:
    """Return the repair state of a ticket, empty when no cycle was opened."""
    empty: Record = {
        "ticket": ticket,
        "cycle": 0,
        "contract_version": None,
        "file_ownership": {},
        "cycles": [],
        "events": [],
    }
    return load_json(ticket_folder(top, ticket) / "repairs.json", empty)


def save_state(top: Path, state: Record) -> None:
    """Write the repair state of its ticket."""
    save_json(ticket_folder(top, str(state["ticket"])) / "repairs.json", state)


def add_event(state: Record, role: str, event: str, detail: str) -> None:
    """Add one audit event to the state (UC-F25-35)."""
    state["events"] = [*items_of(state, "events"), {"event": event, "role": role, "at": now(), "detail": detail}]


def current_cycle(state: Record) -> Record:
    """Return the latest cycle of the state, or refuse when none was opened."""
    cycles = items_of(state, "cycles")
    if not cycles:
        raise RepairError("No repair cycle is open for this ticket.")
    return cycles[-1]


def string_list(value: object) -> List[str]:
    """Return the strings of a list field."""
    return [item for item in value if isinstance(item, str)] if isinstance(value, list) else []


def ownership_of(state: Record) -> Dict[str, List[str]]:
    """Return the file ownership of the contract the state was opened with."""
    value = state.get("file_ownership")
    owned = value if isinstance(value, dict) else {}
    return {str(role): string_list(paths) for role, paths in owned.items()}


def owners_of(file: str, ownership: Dict[str, List[str]]) -> List[str]:
    """Return the roles owning ``file``: an exact path first, then the longest folder prefix."""
    exact = [role for role, paths in ownership.items() if file in paths]
    if exact:
        return exact
    best = 0
    found: List[str] = []
    for role, paths in ownership.items():
        for path in paths:
            folder = path.rstrip("/") + "/"
            if file.startswith(folder) and len(folder) >= best:
                if len(folder) > best:
                    found = []
                best = len(folder)
                if role not in found:
                    found.append(role)
    return found


def files_of(finding: Record) -> List[str]:
    """Return the files a finding is about: the ones given to ``assign``, else its own file."""
    assigned = string_list(finding.get("files"))
    if assigned:
        return assigned
    own = finding.get("file")
    return [own] if isinstance(own, str) and own.strip() else []


def assign_roles(finding: Record, ownership: Dict[str, List[str]]) -> None:
    """Set the roles and the unowned files of a finding from the contract ownership."""
    roles: List[str] = []
    unowned: List[str] = []
    for file in files_of(finding):
        owners = owners_of(file, ownership)
        if not owners:
            unowned.append(file)
        roles.extend(role for role in owners if role not in roles)
    finding["roles"] = roles
    finding["unowned"] = unowned


def live(cycle: Record) -> List[Record]:
    """Return the findings of a cycle that are not escalated."""
    return [finding for finding in items_of(cycle, "findings") if finding["status"] != ESCALATED]


def assignments_of(cycle: Record) -> Dict[str, List[str]]:
    """Return, for each role, the findings of the cycle it still has to repair."""
    assignments: Dict[str, List[str]] = {}
    for finding in live(cycle):
        for role in string_list(finding.get("roles")):
            if finding["status"] == OPEN and role not in string_list(finding.get("done_roles")):
                assignments.setdefault(role, []).append(str(finding["id"]))
    return assignments


def unowned_of(cycle: Record) -> List[str]:
    """Return the files of the cycle's findings that no role owns."""
    found: List[str] = []
    for finding in live(cycle):
        found.extend(file for file in string_list(finding.get("unowned")) if file not in found)
    return found


def waiting_of(cycle: Record) -> List[str]:
    """Return the findings that have no file and wait for ``assign``."""
    return [str(finding["id"]) for finding in live(cycle) if not files_of(finding)]


def summary(cycle: Record) -> Record:
    """Return what the roles must do in a cycle."""
    unowned = unowned_of(cycle)
    return {
        "cycle": cycle["cycle"],
        "assignments": assignments_of(cycle),
        "unowned": unowned,
        "waiting": waiting_of(cycle),
        "contract_change_requested": bool(unowned),
    }


def find_finding(cycle: Record, identifier: str) -> Record:
    """Return a finding of the cycle by its identifier, or refuse it."""
    for finding in items_of(cycle, "findings"):
        if finding["id"] == identifier:
            return finding
    raise RepairError(f"The finding {identifier} is not a finding of the cycle {cycle['cycle']}.")


def write_blocker(top: Path, ticket: str, blocker: Record) -> Record:
    """Append a blocker for the maintainer to ``blockers.json`` and record the escalation."""
    path = ticket_folder(top, ticket) / "blockers.json"
    held = load_json(path, {"ticket": ticket, "blockers": []})
    held["blockers"] = [*items_of(held, "blockers"), blocker]
    save_json(path, held)
    state = load_state(top, ticket)
    add_event(state, RELEASE_ENGINEER, "escalated", str(blocker["reason"]))
    save_state(top, state)
    return blocker


def escalation_of(top: Path, ticket: str, reason: str, records: List[Record]) -> Escalation:
    """Write the blocker carrying every verification, its findings and its evidence, and return it to raise."""
    folder = ticket_folder(top, ticket)
    findings: List[Record] = []
    verifications: List[Record] = []
    for record in records:
        number = record["number"]
        verifications.append(
            {
                "number": number,
                "candidate_commit": record["candidate_commit"],
                "cycle": record["cycle"],
                "state": record["state"],
                "checks": record.get("checks", []),
                "evidence": str(folder / "evidence" / str(number)),
            }
        )
        findings.extend({"verification": number, **finding} for finding in items_of(record, "findings"))
    blocker: Record = {
        "to": MAINTAINER,
        "reason": reason,
        "at": now(),
        "verifications": verifications,
        "findings": findings,
    }
    return Escalation(write_blocker(top, ticket, blocker))


def new_cycle(number: int, record: Record, ownership: Dict[str, List[str]]) -> Record:
    """Return a cycle for a rejected record, each finding assigned to the roles that own its file."""
    findings: List[Record] = []
    for item in items_of(record, "findings"):
        finding: Record = {
            "id": item["id"],
            "file": item.get("file"),
            "line": item.get("line"),
            "source": item.get("source"),
            "consequence": item.get("consequence"),
            "correction": item.get("correction"),
            "status": OPEN,
            "done_roles": [],
            "refusals": [],
        }
        assign_roles(finding, ownership)
        findings.append(finding)
    return {"cycle": number, "verification": record["number"], "started": False, "findings": findings}


def command_open(top: Path, args: argparse.Namespace) -> Record:
    """Open the next repair cycle of the rejected candidate, or escalate to the maintainer (BR-F25-28)."""
    latest = latest_verification(top, args.ticket)
    if latest is None:
        raise RepairError(f"The ticket {args.ticket} has no verification.")
    records = load_verifications(top, args.ticket)
    if latest["state"] == BLOCKED:
        reason = "The verification is Blocked, so the maintainer decides. No repair cycle is used."
        raise escalation_of(top, args.ticket, reason, records)
    if latest["state"] != CHANGES_REQUESTED:
        raise RepairError(f"Only a rejected candidate is repaired, and this verification is {latest['state']}.")
    state = load_state(top, args.ticket)
    cycles = items_of(state, "cycles")
    if cycles and cycles[-1]["verification"] == latest["number"]:
        return summary(cycles[-1])
    number = max(len(cycles), int(str(state.get("cycle", 0)))) + 1
    if number > MAX_REPAIR_CYCLES:
        reason = f"The candidate was rejected after {MAX_REPAIR_CYCLES} repair cycles, so the maintainer decides."
        raise escalation_of(top, args.ticket, reason, records)
    contract = load_contract(Path(args.contract))
    if contract["state"] != "Approved":
        raise RepairError(f"The contract is {contract['state']}, and only an Approved contract assigns findings.")
    state["cycle"] = number
    state["contract_version"] = contract["version"]
    state["file_ownership"] = contract["file_ownership"]
    cycle = new_cycle(number, latest, ownership_of(state))
    state["cycles"] = [*cycles, cycle]
    add_event(state, RELEASE_ENGINEER, "cycle_opened", f"Repair cycle {number} opened for {len(live(cycle))} findings.")
    for role, ids in assignments_of(cycle).items():
        add_event(state, RELEASE_ENGINEER, "finding_assigned", f"{', '.join(ids)} assigned to {role}.")
    save_state(top, state)
    return summary(cycle)


def command_assign(top: Path, args: argparse.Namespace) -> Record:
    """Give a finding the files it is about, so that it goes to the role of each of them."""
    state = load_state(top, args.ticket)
    cycle = current_cycle(state)
    finding = find_finding(cycle, args.finding)
    if finding["status"] == ESCALATED:
        raise RepairError(f"The finding {args.finding} is escalated to the maintainer.")
    finding["files"] = list(dict.fromkeys(args.file))
    assign_roles(finding, ownership_of(state))
    roles = ", ".join(string_list(finding["roles"])) or "no role"
    add_event(state, CODE_REVIEWER, "finding_assigned", f"{args.finding} assigned to {roles}.")
    save_state(top, state)
    return summary(cycle)


def command_escalate(top: Path, args: argparse.Namespace) -> Record:
    """Send a finding that contradicts the contract to the maintainer, not to a worker."""
    state = load_state(top, args.ticket)
    cycle = current_cycle(state)
    finding = find_finding(cycle, args.finding)
    finding["status"] = ESCALATED
    finding["reason"] = args.reason
    add_event(state, CODE_REVIEWER, "finding_escalated", f"{args.finding}: {args.reason}")
    save_state(top, state)
    folder = ticket_folder(top, args.ticket)
    number = cycle["verification"]
    blocker = write_blocker(
        top,
        args.ticket,
        {
            "to": MAINTAINER,
            "reason": f"The finding {args.finding} goes to the maintainer: {args.reason}",
            "at": now(),
            "verifications": [{"number": number, "evidence": str(folder / "evidence" / str(number))}],
            "findings": [{"verification": number, **finding}],
        },
    )
    return {"escalated": args.finding, "to": blocker["to"], "reason": args.reason}


def command_start(top: Path, args: argparse.Namespace) -> Record:
    """Start the open cycle once every finding has a role, asking for a higher contract when a file is unowned."""
    state = load_state(top, args.ticket)
    cycle = current_cycle(state)
    waiting = waiting_of(cycle)
    if waiting:
        raise RepairError(f"The findings {', '.join(waiting)} have no file, so they wait for assign.")
    unowned = unowned_of(cycle)
    if unowned:
        contract = load_contract(Path(args.contract))
        version = contract["version"]
        known = state.get("contract_version")
        higher = isinstance(version, int) and isinstance(known, int) and version > known
        if contract["state"] != "Approved" or not higher:
            raise RepairError(
                f"No role owns {', '.join(unowned)}. "  # noqa: E501
                "An Approved contract of a higher version must own it (BR-F25-23)."
            )
        state["file_ownership"] = contract["file_ownership"]
        for finding in live(cycle):
            assign_roles(finding, ownership_of(state))
        unowned = unowned_of(cycle)
        if unowned:
            raise RepairError(f"The contract version {version} still has no owner for {', '.join(unowned)}.")
        state["contract_version"] = version
    if not cycle["started"]:
        cycle["started"] = True
        add_event(state, RELEASE_ENGINEER, "cycle_started", f"Repair cycle {cycle['cycle']} started.")
    save_state(top, state)
    return {"cycle": cycle["cycle"], "start": assignments_of(cycle)}


def command_handoff(top: Path, args: argparse.Namespace) -> Record:
    """Accept a role's repair, or refuse it when it weakens a test and keep its findings open."""
    state = load_state(top, args.ticket)
    cycle = current_cycle(state)
    if not cycle["started"]:
        raise RepairError(f"The repair cycle {cycle['cycle']} is not started.")
    ids = assignments_of(cycle).get(args.role, [])
    if not ids:
        raise RepairError(f"The role {args.role} has no open finding in the cycle {cycle['cycle']}.")
    mine = [finding for finding in live(cycle) if finding["id"] in ids]
    base = full_commit(top, args.base, "base")
    head = full_commit(top, args.head, "head")
    weakenings = find_weakenings(top, base, head)
    if weakenings:
        for finding in mine:
            finding["refusals"] = [
                *items_of(finding, "refusals"),
                {"role": args.role, "head": head, "weakenings": weakenings, "at": now()},
            ]
        add_event(state, args.role, "handoff_refused", f"The hand-off of {', '.join(ids)} weakens a test.")
        save_state(top, state)
        kinds = sorted({str(item.get("kind")) for item in weakenings})
        raise RepairError(f"The hand-off of {args.role} weakens a test ({', '.join(kinds)}). {json.dumps(weakenings)}")
    for finding in mine:
        finding["done_roles"] = [*string_list(finding.get("done_roles")), args.role]
        if all(role in finding["done_roles"] for role in string_list(finding.get("roles"))):
            finding["status"] = REPAIRED
    add_event(state, args.role, "handoff_accepted", f"The hand-off of {', '.join(ids)} was accepted at {head}.")
    save_state(top, state)
    return {"role": args.role, "findings": ids, "head": head}


def command_status(top: Path, args: argparse.Namespace) -> Record:
    """Return the cycle, its findings and the number of escalations."""
    state = load_state(top, args.ticket)
    cycles = items_of(state, "cycles")
    findings = [
        {"id": item["id"], "file": item["file"], "roles": item.get("roles", []), "status": item["status"]}
        for item in (items_of(cycles[-1], "findings") if cycles else [])
    ]
    blockers = items_of(load_json(ticket_folder(top, args.ticket) / "blockers.json", {}), "blockers")
    return {
        "ticket": args.ticket,
        "cycle": state["cycle"] if cycles else 0,
        "max_cycles": MAX_REPAIR_CYCLES,
        "findings": findings,
        "escalations": len(blockers),
    }


COMMANDS: Dict[str, Callable[[Path, argparse.Namespace], Record]] = {
    "open": command_open,
    "assign": command_assign,
    "escalate": command_escalate,
    "start": command_start,
    "handoff": command_handoff,
    "status": command_status,
}


def build_parser() -> argparse.ArgumentParser:
    """Return the parser of the six commands."""
    parser = argparse.ArgumentParser(description="Repair a rejected candidate commit, in at most two cycles.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in COMMANDS:
        sub = commands.add_parser(name)
        sub.add_argument("--ticket", required=True)
        if name in ("open", "start"):
            sub.add_argument("--contract", required=True)
        elif name == "assign":
            sub.add_argument("--finding", required=True)
            sub.add_argument("--file", action="append", required=True)
        elif name == "escalate":
            sub.add_argument("--finding", required=True)
            sub.add_argument("--reason", required=True)
        elif name == "handoff":
            sub.add_argument("--role", required=True)
            sub.add_argument("--base", required=True)
            sub.add_argument("--head", required=True)
    return parser


def main() -> int:
    """Run the command of the command line and print its result as the last line of standard output.

    The repair of a rejected candidate commit of an agent team's run (UC-F25-35, BR-F25-28, BR-F25-23, D567).

    A rejected verification opens at most ``MAX_REPAIR_CYCLES`` repair cycles. Each finding goes to the role that owns
    its file in the work contract, and a finding that no role owns asks for a new contract version. A Blocked
    verification, a third rejection and a finding that contradicts the contract go to the maintainer, never to a worker.

    The state of a ticket lives in ``<git common dir>/erp/<ticket>/repairs.json`` and its escalations in
    ``blockers.json`` beside it. Verification records are only read, through ``verification.py``: the repaired commit is
    verified by ``verification.py open --cycle <n>``. The commands are ``open``, ``assign``, ``escalate``, ``start``,
    ``handoff`` and ``status``. The last line of standard output is a JSON object. The exit code is 0 when done, 1 when
    refused (the object then has a ``refused`` key) and 2 on a usage error.
    """
    args = build_parser().parse_args()
    try:
        print(json.dumps(COMMANDS[args.command](top_of(Path.cwd()), args), ensure_ascii=False))
    except Escalation as error:
        print(json.dumps({"refused": str(error), **error.blocker}, ensure_ascii=False))
        return 1
    except (RepairError, VerificationError) as error:
        print(json.dumps({"refused": str(error)}, ensure_ascii=False))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
