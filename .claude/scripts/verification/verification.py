from __future__ import annotations

# Standard library imports
import argparse
import json
import re
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

sys.path[:0] = [str(Path(__file__).resolve().parent)]

# First-party imports
from check_runs import run_checks  # noqa: E402
from signals import find_signals  # noqa: E402
from weakening import find_weakenings  # noqa: E402

Record = Dict[str, object]

RUNNING = "Running"
CHECKED = "Checked"
CHANGES_REQUESTED = "Changes requested"
BLOCKED = "Blocked"
PASSED = "Passed"
SUPERSEDED = "Superseded"

RELEASE_ENGINEER = "release engineer"
TEST_ENGINEER = "test engineer"
CODE_REVIEWER = "code reviewer"

TRANSITIONS: Dict[str, Tuple[str, ...]] = {
    RUNNING: (CHECKED, CHANGES_REQUESTED, BLOCKED),
    BLOCKED: (RUNNING,),
    # Checked to Running is the guard voiding the checks of a commit whose files were edited (BR-F25-27).
    CHECKED: (PASSED, CHANGES_REQUESTED, RUNNING),
    PASSED: (SUPERSEDED,),
    CHANGES_REQUESTED: (SUPERSEDED,),
    SUPERSEDED: (),
}

FULL_COMMIT = re.compile(r"^[0-9a-fA-F]{40}$")
CYCLE_MIN = 0
CYCLE_MAX = 2
TIMEOUT_S = 900
CORRECTIONS: Dict[str, str] = {
    "no_full_flow": "Add and run a Playwright test of the full flow against the real images.",
    "mocks_only": "Replace the stubbed Playwright specs with a test of the full flow against the real images.",
    "criteria_not_covered": "Run the check that covers the criterion, so that the suite covers it.",
}


class VerificationError(Exception):
    """Raised when a command is refused, with the reason for the person or the agent."""


def now() -> str:
    """Return the current time in UTC, to the second."""
    return datetime.now(UTC).isoformat(timespec="seconds")


def git(top: Path, *args: str) -> subprocess.CompletedProcess:
    """Run git in ``top`` and return the finished process, whatever its exit code."""
    return subprocess.run(
        ["git", "-c", "core.quotepath=false", *args], cwd=top, capture_output=True, text=True, encoding="utf-8"
    )


def git_lines(top: Path, *args: str) -> List[str]:
    """Return the non-empty lines git prints, or none when it fails."""
    done = git(top, *args)
    return [line for line in done.stdout.splitlines() if line.strip()] if done.returncode == 0 else []


def top_of(cwd: Path) -> Path:
    """Return the root of the working tree that holds ``cwd``."""
    done = git(cwd, "rev-parse", "--show-toplevel")
    if done.returncode != 0:
        raise VerificationError("The current folder is not in a git working tree.")
    return Path(done.stdout.strip())


def head_of(top: Path) -> str:
    """Return the commit the checkout is on."""
    done = git(top, "rev-parse", "HEAD")
    return done.stdout.strip() if done.returncode == 0 else ""


def commit_exists(top: Path, commit: str) -> bool:
    """Tell whether ``commit`` names a commit of the repository."""
    return git(top, "cat-file", "-e", f"{commit}^{{commit}}").returncode == 0


def full_commit(top: Path, commit: str, what: str) -> str:
    """Return a full, existing commit identifier in lower case, or refuse it."""
    if not FULL_COMMIT.match(commit):
        raise VerificationError(f"The {what} {commit!r} is not a full 40 character commit identifier.")
    if not commit_exists(top, commit):
        raise VerificationError(f"The {what} {commit} is not a commit of this repository.")
    return commit.lower()


def store_dir(top: Path, ticket: str) -> Path:
    """Return the folder holding the verification records of a ticket, in the git common directory."""
    done = git(top, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if done.returncode != 0:
        raise VerificationError("The git common directory cannot be found.")
    return Path(done.stdout.strip()) / "erp" / ticket / "verifications"


def load_verifications(top: Path, ticket: str) -> List[Record]:
    """Return every record of a ticket in opening order."""
    folder = store_dir(top, ticket)
    if not folder.is_dir():
        return []
    files = sorted((path for path in folder.glob("*.json") if path.stem.isdigit()), key=lambda path: int(path.stem))
    return [json.loads(path.read_text(encoding="utf-8")) for path in files]


def latest_verification(top: Path, ticket: str) -> Optional[Record]:
    """Return the latest record of a ticket, or ``None`` when it has none."""
    records = load_verifications(top, ticket)
    return records[-1] if records else None


def save_verification(top: Path, record: Record) -> None:
    """Write a record to the store of its ticket, replacing the file as a whole."""
    folder = store_dir(top, str(record["ticket"]))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{record['number']}.json"
    temporary = folder / f"{record['number']}.json.tmp"
    temporary.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(target)


def items_of(record: Record, key: str) -> List[Record]:
    """Return the dictionaries held by a list field of a record."""
    value = record.get(key)
    return [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []


def add_event(record: Record, role: str, event: str, detail: str) -> None:
    """Add one audit event to a record (BR-F25-11)."""
    record["events"] = [*items_of(record, "events"), {"event": event, "role": role, "at": now(), "detail": detail}]


def move(record: Record, new_state: str, role: str, event: str, detail: str, override: bool = False) -> None:
    """Move a record to ``new_state`` when the lifecycle allows it, and record the event.

    ``override`` is the BR-F25-27 rule: a change to the code supersedes a record in any state but Superseded.
    """
    current = str(record["state"])
    allowed = new_state in TRANSITIONS.get(current, ())
    voided = override and new_state == SUPERSEDED and current != SUPERSEDED
    if not allowed and not voided:
        raise VerificationError(f"A verification cannot go from {current} to {new_state}.")
    record["state"] = new_state
    add_event(record, role, event, detail)


def load_contract(path: Path) -> Dict[str, object]:
    """Read a work contract and return it with the keys the verification uses.

    The JSON of the contract holds ``version``, ``state``, ``starting_commit``, ``required_checks`` (objects with a
    ``name`` and a ``command``, or the command alone as a string), ``acceptance_criteria`` and ``file_ownership``.
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise VerificationError(f"The contract {path} cannot be read: {type(error).__name__}.") from error
    if not isinstance(data, dict):
        raise VerificationError(f"The contract {path} is not a JSON object.")
    checks: List[Dict[str, str]] = []
    for entry in data.get("required_checks") or []:
        if isinstance(entry, str) and entry.strip():
            checks.append({"name": entry, "command": entry})
        elif isinstance(entry, dict) and isinstance(entry.get("name"), str) and isinstance(entry.get("command"), str):
            checks.append({"name": entry["name"], "command": entry["command"]})
        else:
            raise VerificationError(f"The contract {path} has a required check with no name or no command.")
    criteria: List[Dict[str, str]] = []
    for index, entry in enumerate(data.get("acceptance_criteria") or [], start=1):
        if isinstance(entry, dict):
            criteria.append(
                {
                    "id": str(entry.get("id") or f"C{index}"),
                    "text": str(entry.get("text") or ""),
                    "check": str(entry.get("check") or ""),
                }
            )
        else:
            criteria.append({"id": f"C{index}", "text": str(entry), "check": ""})
    return {
        "version": data.get("version"),
        "state": data.get("state"),
        "starting_commit": data.get("starting_commit"),
        "required_checks": checks,
        "acceptance_criteria": criteria,
        "file_ownership": data.get("file_ownership") or {},
    }


def approved_contract(top: Path, path: str) -> Dict[str, object]:
    """Load a contract and refuse it unless it is Approved and its starting commit exists."""
    contract = load_contract(Path(path))
    if contract["state"] != "Approved":
        raise VerificationError(f"The contract is {contract['state']}, and only an Approved contract is verified.")
    starting = str(contract["starting_commit"] or "")
    if not FULL_COMMIT.match(starting) or not commit_exists(top, starting):
        raise VerificationError("The starting commit of the contract is not a commit of this repository.")
    return contract


def checks_of(contract: Dict[str, object]) -> List[Dict[str, str]]:
    """Return the required checks of a loaded contract."""
    value = contract["required_checks"]
    return [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []


def criteria_of(contract: Dict[str, object]) -> List[Dict[str, str]]:
    """Return the acceptance criteria of a loaded contract that name one of its required checks."""
    names = {check["name"] for check in checks_of(contract)}
    value = contract["acceptance_criteria"]
    found = [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []
    return [criterion for criterion in found if criterion["check"] in names]


def new_record(ticket: str, number: int, commit: str, cycle: int) -> Record:
    """Return a Running record for a candidate commit, with its opening event."""
    record: Record = {
        "number": number,
        "ticket": ticket,
        "candidate_commit": commit,
        "cycle": cycle,
        "checks": [],
        "signals": [],
        "verdict": None,
        "findings": [],
        "started_at": now(),
        "state": RUNNING,
        "refused_edits": [],
        "events": [],
    }
    add_event(record, RELEASE_ENGINEER, "opened", f"The candidate commit {commit} was named, cycle {cycle}.")
    return record


def repair_cycle(top: Path, ticket: str) -> int:
    """Return the number of the latest repair cycle opened for the ticket, or 0 when none was (BR-F25-28)."""
    path = store_dir(top, ticket).parent / "repairs.json"
    if not path.is_file():
        return 0
    try:
        return int(str(json.loads(path.read_text(encoding="utf-8")).get("cycle", 0)))
    except (OSError, ValueError) as error:
        raise VerificationError(f"The repair state cannot be read: {type(error).__name__}.") from error


def parse_cycle(text: str) -> int:
    """Return the repair cycle from 0 to 2, or refuse it (BR-F25-28)."""
    try:
        cycle = int(text)
    except ValueError as error:
        raise VerificationError(f"The cycle {text!r} is not a number.") from error
    if not CYCLE_MIN <= cycle <= CYCLE_MAX:
        raise VerificationError(f"The cycle {cycle} is outside {CYCLE_MIN} to {CYCLE_MAX}.")
    return cycle


def require_latest(top: Path, ticket: str) -> Record:
    """Return the latest record of a ticket, or refuse when it has none."""
    record = latest_verification(top, ticket)
    if record is None:
        raise VerificationError(f"The ticket {ticket} has no verification.")
    return record


def guard_record(top: Path, record: Record) -> Optional[Record]:
    """Refuse any edit of the checkout since the candidate commit, record it and void the checks.

    Returns:
        Optional[Record]: The refused edit as stored (``files``, ``weakenings``, ``at``), or ``None`` when clean.
    """
    commit = str(record["candidate_commit"])
    files = sorted(
        set(git_lines(top, "diff", "--name-only", "--no-renames", commit))
        | set(git_lines(top, "ls-files", "--others", "--exclude-standard"))
    )
    if not files:
        return None
    edit: Record = {"files": files, "weakenings": find_weakenings(top, commit, None), "at": now()}
    record["refused_edits"] = [*items_of(record, "refused_edits"), edit]
    state = str(record["state"])
    if state in (RUNNING, CHECKED):
        record["checks"] = []
        record["signals"] = []
        record["findings"] = []
        if state == CHECKED:
            move(record, RUNNING, TEST_ENGINEER, "edit_refused", f"{len(files)} edited files voided the checks.")
        else:
            add_event(record, TEST_ENGINEER, "edit_refused", f"{len(files)} edited files were refused.")
    else:
        add_event(record, TEST_ENGINEER, "edit_refused", f"{len(files)} edited files were refused.")
    return edit


def refuse_edit(top: Path, record: Record, edit: Record) -> VerificationError:
    """Save a record whose checkout was edited and return the refusal to raise."""
    save_verification(top, record)
    return VerificationError(f"The checkout was edited, which is refused: {', '.join(map(str, edit['files']))}.")


def check_findings(results: List[Record], first: int) -> List[Record]:
    """Return one finding for each failed check, numbered from ``first``."""
    findings: List[Record] = []
    for result in results:
        if result["status"] == "failed":
            findings.append(
                {
                    "id": f"F{first + len(findings)}",
                    "source": "check",
                    "file": result["evidence"],
                    "line": 1,
                    "consequence": (
                        f"The check {result['name']!r} failed: the command {result['command']!r} "
                        f"exited with code {result['exit_code']}."
                    ),
                    "correction": "Change the code so that the check passes.",
                }
            )
    return findings


def signal_findings(signals: List[Record], first: int) -> List[Record]:
    """Return one finding for each open false-confidence signal, numbered from ``first``."""
    findings: List[Record] = []
    for signal in signals:
        files = signal.get("files")
        named = files[0] if isinstance(files, list) and files else "the contract"
        kind = str(signal.get("kind"))
        findings.append(
            {
                "id": f"F{first + len(findings)}",
                "source": "signal",
                "file": named,
                "line": 1,
                "consequence": str(signal.get("detail")),
                "correction": CORRECTIONS.get(kind, "Remove the cause of the signal."),
            }
        )
    return findings


def read_findings(path: Optional[str], inline: Optional[str] = None) -> List[Record]:
    """Read the reviewer's findings, from a file or inline, and refuse any that lacks a file, line, consequence or fix."""
    if path and inline:
        raise VerificationError("Give the findings with --findings or with --findings-json, not both.")
    if not path and not inline:
        raise VerificationError(
            "CHANGES_REQUESTED needs the findings of the code reviewer, with --findings or --findings-json."
        )
    try:
        text = inline if inline else Path(str(path)).read_text(encoding="utf-8")
        data = json.loads(text)
    except (OSError, json.JSONDecodeError) as error:
        raise VerificationError(f"The findings cannot be read: {type(error).__name__}.") from error
    if not isinstance(data, list) or not data:
        raise VerificationError("CHANGES_REQUESTED needs at least one finding.")
    found: List[Record] = []
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise VerificationError(f"The finding {index} is not an object.")
        line = item.get("line")
        texts = {key: item.get(key) for key in ("file", "consequence", "correction")}
        if (
            isinstance(line, bool)
            or not isinstance(line, int)
            or line < 1
            or not all(isinstance(text, str) and text.strip() for text in texts.values())
        ):
            raise VerificationError(
                f"The finding {index} is incomplete. "  # noqa: E501
                "It needs a file, a line from 1, a consequence and a correction."
            )
        found.append({"id": f"F{index}", "source": "review", "line": line, **texts})
    return found


def command_open(top: Path, args: argparse.Namespace) -> Record:
    """Open the verification of a candidate commit, or reopen the Blocked one of the same commit."""
    commit = full_commit(top, args.commit, "candidate commit")
    cycle = max(parse_cycle(args.cycle), repair_cycle(top, args.ticket))
    approved_contract(top, args.contract)
    latest = latest_verification(top, args.ticket)
    if latest and latest["state"] == BLOCKED and latest["candidate_commit"] == commit:
        move(
            latest, RUNNING, RELEASE_ENGINEER, "reopened", "The cause is removed and the same commit is checked again."
        )
        save_verification(top, latest)
        return latest
    number = max([int(str(item["number"])) for item in load_verifications(top, args.ticket)] + [0]) + 1
    record = new_record(args.ticket, number, commit, cycle)
    save_verification(top, record)
    return record


def command_run(top: Path, args: argparse.Namespace) -> Record:
    """Run the required checks on the candidate commit, between two guards."""
    record = require_latest(top, args.ticket)
    contract = approved_contract(top, args.contract)
    if record["state"] != RUNNING:
        raise VerificationError(f"Only a Running verification is checked, and this one is {record['state']}.")
    commit = str(record["candidate_commit"])
    if head_of(top) != commit:
        raise VerificationError(f"The checkout is not on the candidate commit {commit}.")
    edit = guard_record(top, record)
    if edit:
        raise refuse_edit(top, record, edit)
    evidence = store_dir(top, args.ticket).parent / "evidence" / str(record["number"])
    results = run_checks(top, checks_of(contract), evidence, args.timeout)
    edit = guard_record(top, record)
    if edit:
        raise refuse_edit(top, record, edit)
    record["checks"] = results
    blocked = [result for result in results if result["status"] == "blocked"]
    if blocked:
        record["signals"] = []
        record["findings"] = []
        move(record, BLOCKED, TEST_ENGINEER, "checks_blocked", " ".join(str(item["reason"]) for item in blocked))
    else:
        record["signals"] = find_signals(top, str(contract["starting_commit"]), commit, results, criteria_of(contract))
        findings = check_findings(results, 1)
        record["findings"] = findings
        if findings:
            move(record, CHANGES_REQUESTED, TEST_ENGINEER, "checks_failed", f"{len(findings)} required checks failed.")
        else:
            move(record, CHECKED, TEST_ENGINEER, "checks_passed", "Every required check passed on the commit.")
    save_verification(top, record)
    return record


def command_blocked(top: Path, args: argparse.Namespace) -> Record:
    """Record that a required check cannot run."""
    record = require_latest(top, args.ticket)
    move(record, BLOCKED, TEST_ENGINEER, "check_blocked", f"The check {args.check} cannot run: {args.reason}")
    save_verification(top, record)
    return record


def command_guard(top: Path, args: argparse.Namespace) -> Record:
    """Refuse any edit made since the candidate commit, and say so when the checkout is clean."""
    record = require_latest(top, args.ticket)
    edit = guard_record(top, record)
    if edit:
        raise refuse_edit(top, record, edit)
    return {"clean": True}


def command_verdict(top: Path, args: argparse.Namespace) -> Record:
    """Give the code reviewer's verdict on the Checked record of the commit it names."""
    record = require_latest(top, args.ticket)
    try:
        commit = full_commit(top, args.commit, "commit")
        if commit != record["candidate_commit"]:
            raise VerificationError(
                f"The verdict is for {commit}, and the candidate commit is {record['candidate_commit']}."
            )
        if record["state"] != CHECKED:
            raise VerificationError(f"Only a Checked verification gets a verdict, and this one is {record['state']}.")
    except VerificationError as error:
        add_event(record, CODE_REVIEWER, "verdict_refused", str(error))
        save_verification(top, record)
        raise
    signals = items_of(record, "signals")
    if args.verdict == "PASS" and not signals:
        record["verdict"] = "PASS"
        move(record, PASSED, CODE_REVIEWER, "verdict_pass", f"PASS for the commit {commit}.")
    elif args.verdict == "PASS":
        record["verdict"] = "CHANGES_REQUESTED"
        record["findings"] = items_of(record, "findings") + signal_findings(
            signals, len(items_of(record, "findings")) + 1
        )
        move(
            record, CHANGES_REQUESTED, CODE_REVIEWER, "pass_refused", f"PASS refused, {len(signals)} signals are open."
        )
        save_verification(top, record)
        raise VerificationError(f"PASS is refused while {len(signals)} false-confidence signals are open.")
    else:
        try:
            findings = read_findings(args.findings, args.findings_json)
        except VerificationError as error:
            add_event(record, CODE_REVIEWER, "verdict_refused", str(error))
            save_verification(top, record)
            raise
        record["verdict"] = "CHANGES_REQUESTED"
        record["findings"] = findings
        move(record, CHANGES_REQUESTED, CODE_REVIEWER, "verdict_changes", f"{len(findings)} findings for the commit.")
    save_verification(top, record)
    return record


def command_sync(top: Path, args: argparse.Namespace) -> Record:
    """Supersede every record of an older commit, and open the next one when a contract is given (BR-F25-27)."""
    if args.head:
        head = full_commit(top, args.head, "head")
    else:
        done = git(top, "rev-parse", "--verify", "--quiet", f"{args.branch}^{{commit}}")
        if done.returncode != 0:
            raise VerificationError(f"The branch {args.branch} is not a branch of this repository.")
        head = done.stdout.strip()
    if args.contract:
        approved_contract(top, args.contract)
    records = load_verifications(top, args.ticket)
    superseded: List[int] = []
    for record in records:
        if record["state"] != SUPERSEDED and record["candidate_commit"] != head:
            move(record, SUPERSEDED, RELEASE_ENGINEER, "superseded", f"The code moved to {head}.", override=True)
            save_verification(top, record)
            superseded.append(int(str(record["number"])))
    opened: Optional[int] = None
    live = [item for item in records if item["state"] != SUPERSEDED and item["candidate_commit"] == head]
    if args.contract and records and not live:
        number = int(str(records[-1]["number"])) + 1
        record = new_record(
            args.ticket,
            number,
            head,
            max(int(str(records[-1]["cycle"])), repair_cycle(top, args.ticket)),
        )
        save_verification(top, record)
        opened = number
    return {"head": head, "superseded": superseded, "opened": opened}


def command_show(top: Path, args: argparse.Namespace) -> Record:
    """Return the latest record of the ticket."""
    return require_latest(top, args.ticket)


COMMANDS: Dict[str, Callable[[Path, argparse.Namespace], Record]] = {
    "open": command_open,
    "run": command_run,
    "blocked": command_blocked,
    "guard": command_guard,
    "verdict": command_verdict,
    "sync": command_sync,
    "show": command_show,
}


def build_parser() -> argparse.ArgumentParser:
    """Return the parser of the seven commands."""
    parser = argparse.ArgumentParser(description="Verify one candidate commit of an agent team's run.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in COMMANDS:
        sub = commands.add_parser(name)
        sub.add_argument("--ticket", required=True)
        if name == "open":
            sub.add_argument("--commit", required=True)
            sub.add_argument("--contract", required=True)
            sub.add_argument("--cycle", default="0")
        elif name == "run":
            sub.add_argument("--contract", required=True)
            sub.add_argument("--timeout", type=int, default=TIMEOUT_S)
        elif name == "blocked":
            sub.add_argument("--check", required=True)
            sub.add_argument("--reason", required=True)
        elif name == "verdict":
            sub.add_argument("--commit", required=True)
            sub.add_argument("--verdict", required=True, choices=["PASS", "CHANGES_REQUESTED"])
            sub.add_argument("--findings")
            sub.add_argument("--findings-json")
        elif name == "sync":
            where = sub.add_mutually_exclusive_group(required=True)
            where.add_argument("--head")
            where.add_argument("--branch")
            sub.add_argument("--contract")
    return parser


def main() -> int:
    """Run the command of the command line and print its result as the last line of standard output.

    The verification of one candidate commit of an agent team's run (E-F25-22, UC-F25-34, BR-F25-27, D567).

    One record per candidate commit lives in ``<git common dir>/erp/<ticket>/verifications/<n>.json``, with the evidence
    of its checks in ``.../erp/<ticket>/evidence/<n>/``. Nothing is ever a tracked file. The commands are ``open`` and
    ``sync`` (the release engineer), ``run``, ``blocked`` and ``guard`` (the test engineer), ``verdict`` (the code
    reviewer) and ``show``. The last line of standard output is a JSON object. The exit code is 0 when done, 1 when
    refused (the object then has a ``refused`` key) and 2 on a usage error.

    Every change of state goes through ``move`` and ``TRANSITIONS``, which follow the lifecycle of E-F25-22. The one
    rule that sits on top of the table is BR-F25-27: any change to the code voids the verification, so ``sync``
    supersedes a record in any state but Superseded.
    """
    args = build_parser().parse_args()
    try:
        print(json.dumps(COMMANDS[args.command](top_of(Path.cwd()), args), ensure_ascii=False))
    except VerificationError as error:
        print(json.dumps({"refused": str(error)}, ensure_ascii=False))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
