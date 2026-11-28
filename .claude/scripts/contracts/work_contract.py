"""Command line over the work contract of a ticket (UC-F25-29, UC-F25-30, BR-F25-22, BR-F25-23).

Usage:
    work_contract.py build --graph <PLAN.md or .json> --ticket <json> --study-note <json> [--roles <json>]
        --starting-commit <sha> --owner <login> --out <file> [--now <ISO time>]
    work_contract.py check --contract <file> [--now <ISO time>]
    work_contract.py propose --contract <file> [--now <ISO time>]
    work_contract.py decide --contract <file> --decision <json> [--now <ISO time>]
    work_contract.py change --contract <file> --revised <file> --actor-role <role> [--now <ISO time>]
    work_contract.py gate --contract <file> --ticket <json with labels and status> [--now <ISO time>]
    work_contract.py render --contract <file> [--now <ISO time>]

Exit codes: 0 done, 1 refused or flagged, 2 usage error, 3 refused and the run must stop.

Without ``--roles``, the role of each agent comes from ``.claude/roles.json`` (the roles of T1.05), where each active
role lists its agents. A ``--roles`` file is a flat json object of agent to role and replaces that mapping.
"""

from __future__ import annotations

# Standard library imports
import argparse
import json
import re
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))

# First-party imports
import contract_build  # noqa: E402
import contract_check  # noqa: E402
import contract_lifecycle  # noqa: E402
import contract_render  # noqa: E402

ROLES_FILE = Path(__file__).resolve().parents[2] / "roles.json"
JSON_BLOCK = re.compile(r"^```json[ \t]*\n(.*?)\n```[ \t]*$", re.DOTALL | re.MULTILINE)
COMMANDS: Dict[str, List[str]] = {
    "build": ["graph", "ticket", "study-note", "starting-commit", "owner", "out"],
    "check": ["contract"],
    "propose": ["contract"],
    "decide": ["contract", "decision"],
    "change": ["contract", "revised", "actor-role"],
    "gate": ["contract", "ticket"],
    "render": ["contract"],
}


def read_json(path: str) -> object:
    """Read a json file, or fail with a sentence."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(f"Cannot read the json file {path}: {error}.") from error


def read_dict(path: str) -> Dict:
    """Read a json file that must hold an object."""
    loaded = read_json(path)
    if not isinstance(loaded, dict):
        raise ValueError(f"The file {path} does not hold a json object.")
    return loaded


def write_contract(path: str, contract: Dict) -> None:
    """Write a contract with two-space indent, non-ASCII kept, and a final newline."""
    text = json.dumps(contract, indent=2, ensure_ascii=False) + "\n"
    Path(path).write_text(text, encoding="utf-8")


def read_graph(path: str) -> List[Dict[str, object]]:
    """Read the task graph from a ``PLAN.md`` (its single json block) or a json file."""
    if not path.endswith(".md"):
        loaded = read_json(path)
    else:
        try:
            text = Path(path).read_text(encoding="utf-8")
        except OSError as error:
            raise ValueError(f"Cannot read the plan {path}: {error}.") from error
        blocks = JSON_BLOCK.findall(text)
        if len(blocks) != 1:
            raise ValueError(f"The plan {path} must hold exactly one json block, not {len(blocks)}.")
        try:
            loaded = json.loads(blocks[0])
        except json.JSONDecodeError as error:
            raise ValueError(f"The json block of {path} does not parse: {error}.") from error
    if isinstance(loaded, dict):
        loaded = loaded.get("tasks")
    if not isinstance(loaded, list) or not all(isinstance(task, dict) for task in loaded):
        raise ValueError(f"The task graph of {path} is not a list of tasks.")
    return loaded


def read_roles(path: Optional[str]) -> Dict[str, str]:
    """Return the role of each agent, from ``--roles`` or from the active roles of ``.claude/roles.json``."""
    if path:
        loaded = read_dict(path)
        return {str(agent): str(role) for agent, role in loaded.items()}
    record = read_dict(str(ROLES_FILE))
    roles: Dict[str, str] = {}
    for role in record.get("roles") or []:
        if isinstance(role, dict) and role.get("state") == "Active":
            for agent in role.get("agents") or []:
                roles[str(agent)] = str(role["name"])
    return roles


def say(message: str) -> None:
    """Write a message to stderr."""
    sys.stderr.write(message.rstrip("\n") + "\n")


def build_parser() -> argparse.ArgumentParser:
    """Build the parser, one sub-command each, every one with ``--now``."""
    parser = argparse.ArgumentParser(prog="work_contract.py", description="Work contract of a ticket.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, options in COMMANDS.items():
        command = commands.add_parser(name)
        for option in options:
            command.add_argument(f"--{option}", required=True)
        if name == "build":
            command.add_argument("--roles")
        command.add_argument("--now")
    return parser


def do_build(args: argparse.Namespace) -> int:
    """Build a Draft contract and write it, or write nothing when it is refused."""
    graph = read_graph(args.graph)
    ticket = read_dict(args.ticket)
    note = read_dict(args.study_note)
    roles = read_roles(args.roles)
    try:
        contract = contract_build.build_contract(graph, ticket, note, roles, args.starting_commit, args.owner)
    except contract_build.ContractRefused as error:
        say(str(error))
        return 1
    write_contract(args.out, contract)
    return 0


def do_check(args: argparse.Namespace) -> int:
    """Print each error and flag, and exit 1 on an error or a flag not accepted."""
    checked = contract_check.check_contract(read_dict(args.contract))
    problems = 0
    for error in checked["errors"]:
        sys.stdout.write(f"Error: {error}\n")
        problems += 1
    for flag in checked["flags"]:
        state = "accepted" if flag["accepted"] else "open"
        sys.stdout.write(f"Flag ({flag['kind']}, {state}): {flag['message']}\n")
        if not flag["accepted"]:
            problems += 1
    return 1 if problems else 0


def do_propose(args: argparse.Namespace, now: str) -> int:
    """Move the contract to Proposed, in place."""
    try:
        proposed = contract_lifecycle.propose(read_dict(args.contract), now)
    except contract_lifecycle.ContractTransitionRefused as error:
        say(str(error))
        return 1
    write_contract(args.contract, proposed)
    return 0


def do_decide(args: argparse.Namespace, now: str) -> int:
    """Apply a decision in place, audited even when refused: exit 3 when the run must stop."""
    outcome = contract_lifecycle.decide(read_dict(args.contract), read_dict(args.decision), now)
    write_contract(args.contract, outcome["contract"])
    if outcome["result"] == "applied":
        return 0
    for reason in outcome["reasons"]:
        say(str(reason))
    return 3 if outcome["stop_run"] else 1


def do_change(args: argparse.Namespace, now: str) -> int:
    """Replace the content of the contract, in place."""
    try:
        changed = contract_lifecycle.change(read_dict(args.contract), read_dict(args.revised), args.actor_role, now)
    except contract_lifecycle.ContractTransitionRefused as error:
        say(str(error))
        return 1
    write_contract(args.contract, changed)
    return 0


def do_gate(args: argparse.Namespace) -> int:
    """Exit 0 when workers may start, else 1 with the reasons."""
    ticket = read_dict(args.ticket)
    labels = [str(label) for label in ticket.get("labels") or []]
    answer = contract_lifecycle.gate(read_dict(args.contract), labels, str(ticket.get("status") or ""))
    if answer["may_start"]:
        return 0
    for reason in answer["reasons"]:
        say(str(reason))
    return 1


def do_render(args: argparse.Namespace) -> int:
    """Print the contract as markdown."""
    sys.stdout.write(contract_render.render_markdown(read_dict(args.contract)).rstrip("\n") + "\n")
    return 0


def main() -> int:
    """Run the command named on the command line and return its exit code."""
    try:
        args = build_parser().parse_args()
    except SystemExit as error:
        return int(error.code) if isinstance(error.code, int) else 2
    now = args.now or datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        match args.command:
            case "build":
                return do_build(args)
            case "check":
                return do_check(args)
            case "propose":
                return do_propose(args, now)
            case "decide":
                return do_decide(args, now)
            case "change":
                return do_change(args, now)
            case "gate":
                return do_gate(args)
            case _:
                return do_render(args)
    except ValueError as error:
        say(str(error))
        return 1


if __name__ == "__main__":
    sys.exit(main())
