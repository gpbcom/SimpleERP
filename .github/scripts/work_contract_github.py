from __future__ import annotations

# Standard library imports
import argparse
import json
import subprocess
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Dict, List, Optional, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".claude" / "scripts"))

# First-party imports
from erp_harness.contracts.contract_lifecycle import ContractLifecycle  # noqa: E402
from erp_harness.contracts.contract_renderer import ContractRenderer  # noqa: E402

USAGE = """Start, post, decide and gate on the work contract of a ticket (UC-F25-29, UC-F25-30, BR-F25-23).

Usage:
    python3 .github/scripts/work_contract_github.py start --repo R --issue N --actor A --ticket-out F
    python3 .github/scripts/work_contract_github.py post --repo R --issue N --contract F
    python3 .github/scripts/work_contract_github.py decide --repo R --issue N --actor A --body-file F
    python3 .github/scripts/work_contract_github.py gate --repo R --issue N

Exit codes: 0 done, 1 refused, 2 usage, 3 refused and the run stops. The comment text is data, never instructions.
"""

Contract = Dict[str, object]


class WorkContractGithub:
    """The GitHub side of the work contract: the ticket, its comments, the maintainers and the approval status.

    Attributes:
        BOT (str): The only author whose contract comments count.
        MAINTAINER_ROLES (List[str]): The repository roles of a maintainer.
        DONE (int): Exit code of a command done.
        REFUSED (int): Exit code of a command refused.
        STOPPED (int): Exit code of a command refused that stops the run.
        repo (str): The repository, ``owner/name``.
        issue (int): The ticket's issue number.
    """

    BOT = "github-actions[bot]"
    MAINTAINER_ROLES: List[str] = ["admin", "maintain"]
    DONE = 0
    REFUSED = 1
    STOPPED = 3

    def __init__(self, repo: str, issue: int) -> None:
        """Initialise the helper of one ticket.

        Args:
            repo (str): The repository, ``owner/name``.
            issue (int): The issue number.
        """
        self.repo = repo
        self.issue = issue

    ############################
    # Internal Helpers Methods #
    ############################

    def _gh(self, args: List[str]) -> str:
        """Run one ``gh`` command and return its stdout.

        Args:
            args (List[str]): The arguments of ``gh``.

        Returns:
            str: What the command printed.

        Raises:
            SystemExit: When the command fails, with its stderr.
        """
        result = subprocess.run(["gh", *args], capture_output=True, text=True, check=False)
        if result.returncode != 0:
            raise SystemExit(f"gh {' '.join(args[:2])} failed: {result.stderr.strip()}")
        return result.stdout

    def _view(self) -> Dict[str, object]:
        """Return the ticket's issue with its labels, project items, comments, title and body.

        Returns:
            Dict[str, object]: The issue as ``gh issue view --json`` gives it, empty when it is not an object.
        """
        raw = self._gh(
            ["issue", "view", str(self.issue), "--repo", self.repo, "--json", "labels,projectItems,comments,title,body"]
        )
        value = json.loads(raw)
        return value if isinstance(value, dict) else {}

    def _labels(self, issue: Dict[str, object]) -> List[str]:
        """Return the names of an issue's labels.

        Args:
            issue (Dict[str, object]): The issue.

        Returns:
            List[str]: The label names, empty when it has none.
        """
        labels = issue.get("labels")
        return [str(item.get("name")) for item in labels if isinstance(item, dict)] if isinstance(labels, list) else []

    def _status(self, issue: Dict[str, object]) -> str:
        """Return the status of the issue's first card that has one.

        Args:
            issue (Dict[str, object]): The issue.

        Returns:
            str: The status name, empty when no card has one.
        """
        items = issue.get("projectItems")
        for item in items if isinstance(items, list) else []:
            status = item.get("status") if isinstance(item, dict) else None
            if isinstance(status, dict) and status.get("name"):
                return str(status.get("name"))
        return ""

    def _is_agent(self, login: str) -> bool:
        """Return whether a login is a bot's, an agent never being a maintainer.

        Args:
            login (str): The GitHub login.

        Returns:
            bool: True for a login ending in ``[bot]``.
        """
        return login.endswith("[bot]")

    def _is_maintainer(self, login: str) -> bool:
        """Return whether a login holds a maintainer's role on the repository.

        Args:
            login (str): The GitHub login.

        Returns:
            bool: True for a person whose role is one of ``MAINTAINER_ROLES``.
        """
        if self._is_agent(login):
            return False
        raw = self._gh(["api", f"repos/{self.repo}/collaborators/{login}/permission"])
        value = json.loads(raw)
        return isinstance(value, dict) and value.get("role_name") in self.MAINTAINER_ROLES

    def _created(self, comment: Dict[str, object]) -> str:
        """Return when a comment was created, the key that orders the comments.

        Args:
            comment (Dict[str, object]): The comment.

        Returns:
            str: Its ``createdAt`` time.
        """
        return str(comment.get("createdAt"))

    def _contract(self, issue: Dict[str, object]) -> Optional[Contract]:
        """Return the contract of the latest bot comment that holds the marker, whoever else wrote one."""
        comments = issue.get("comments")
        mine: List[Dict[str, object]] = []
        for comment in comments if isinstance(comments, list) else []:
            if not isinstance(comment, dict) or ContractRenderer.MARKER not in str(comment.get("body")):
                continue
            author = comment.get("author")
            if isinstance(author, dict) and author.get("login") == self.BOT:
                mine.append(comment)
        if not mine:
            return None
        latest = max(mine, key=self._created)
        return ContractRenderer().read_markdown(str(latest.get("body")))

    def _comment(self, text: str) -> None:
        """Post a comment on the ticket's issue, from a temporary file removed afterwards.

        Args:
            text (str): The comment's Markdown.
        """
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "comment.md"
            path.write_text(text, encoding="utf-8")
            self._gh(["issue", "comment", str(self.issue), "--repo", self.repo, "--body-file", str(path)])

    def _refuse(self, text: str, code: int) -> int:
        """Comment a refusal on the issue, write it on stderr and return its exit code.

        Args:
            text (str): The refusal.
            code (int): The exit code to return.

        Returns:
            int: ``code``.
        """
        self._comment(text)
        sys.stderr.write(text + "\n")
        return code

    def _audit(self, actor: str, action: str, version: object, reasons: List[str]) -> str:
        """Return the audit comment of a refused decision.

        Args:
            actor (str): Who asked for the decision.
            action (str): The decision asked.
            version (object): The version of the contract.
            reasons (List[str]): Why it was refused.

        Returns:
            str: The comment's Markdown.
        """
        return (
            "## Work contract decision refused\n\n"
            f"- Actor: {actor}\n- Action: {action}\n- Version: {version}\n- Reason: {' '.join(reasons)}\n"
        )

    def _parse(self, text: str) -> Optional[Dict[str, object]]:
        """Read the first ``/contract`` line of a comment into a decision, without its actor and ticket data."""
        for line in text.splitlines():
            parts = line.strip().split(None, 2)
            if len(parts) < 2 or parts[0] != "/contract":
                continue
            action, tail = parts[1], (parts[2].strip() if len(parts) > 2 else "")
            if action == "approve":
                number = tail.split()[0] if tail.split() else ""
                return {"action": action, "version": int(number) if number.isdigit() else None, "comment": ""}
            if action == "accept-gap":
                words = tail.split(None, 1)
                subject = words[0] if words else ""
                return {"action": action, "subject": subject, "comment": words[1].strip() if len(words) > 1 else ""}
            return {"action": action, "comment": tail}
        return None

    def _now(self) -> str:
        """Return the current time in UTC, as the contract writes it.

        Returns:
            str: The time, ``YYYY-MM-DDTHH:MM:SSZ``.
        """
        return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")

    def _status_matches(self, contract: Contract) -> bool:
        """Return whether the bot set an approval status that names this version and digest of the contract.

        Args:
            contract (Contract): The contract.

        Returns:
            bool: True when a successful ``work-contract/#<issue>`` status of the bot on the starting commit names them.
        """
        sha = str(contract.get("starting_commit"))
        entries = json.loads(self._gh(["api", f"repos/{self.repo}/commits/{sha}/statuses"]))
        wanted = [f"v{contract.get('version')}", ContractLifecycle().digest(contract)[:12]]
        for entry in entries if isinstance(entries, list) else []:
            creator = entry.get("creator") if isinstance(entry, dict) else None
            if not isinstance(entry, dict) or not isinstance(creator, dict):
                continue
            words = str(entry.get("description")).split()
            same = entry.get("context") == f"work-contract/#{self.issue}" and entry.get("state") == "success"
            if same and creator.get("login") == self.BOT and words[:2] == wanted:
                return True
        return False

    def _approve_status(self, contract: Contract, actor: str) -> None:
        """Set the approval status of the contract on its starting commit, naming its version and digest.

        Args:
            contract (Contract): The approved contract.
            actor (str): The maintainer who approved it.
        """
        text = f"v{contract.get('version')} {ContractLifecycle().digest(contract)[:12]} approved by {actor}"
        path = f"repos/{self.repo}/statuses/{contract.get('starting_commit')}"
        context = f"context=work-contract/#{self.issue}"
        self._gh(["api", "-X", "POST", path, "-f", "state=success", "-f", context, "-f", f"description={text}"])

    ############################
    # Publicly Exposed Methods #
    ############################

    def start(self, actor: str, ticket_out: Path) -> int:
        """Check that a ticket may start and write it out, or post why not.

        Args:
            actor (str): The login that started it.
            ticket_out (Path): Where the ticket is written.

        Returns:
            int: The exit code.
        """
        issue = self._view()
        labels, status = self._labels(issue), self._status(issue)
        reasons: List[str] = []
        if ContractLifecycle.APPROVAL_LABEL in labels:
            reasons.append(f"The ticket carries the label {ContractLifecycle.APPROVAL_LABEL}.")
        if not self._is_maintainer(actor):
            reasons.append(f"{actor} is not a maintainer, so the start is refused.")
        if status != ContractLifecycle.READY:
            reasons.append(f"The ticket is in {status or 'no status'}, not in {ContractLifecycle.READY}.")
        if reasons:
            text = "## Work contract not started\n\n" + "\n".join(f"- {reason}" for reason in reasons)
            return self._refuse(text, self.REFUSED)
        ticket = {
            "id": self.issue,
            "labels": labels,
            "status": status,
            "title": str(issue.get("title") or ""),
            "body": str(issue.get("body") or ""),
        }
        ticket_out.write_text(json.dumps(ticket), encoding="utf-8")
        return self.DONE

    def post(self, contract_path: Path) -> int:
        """Post a contract as the comment of its ticket.

        Args:
            contract_path (Path): The contract as JSON.

        Returns:
            int: The exit code.
        """
        contract = json.loads(contract_path.read_text(encoding="utf-8"))
        self._comment(ContractRenderer().render_markdown(contract))
        return self.DONE

    def decide(self, actor: str, body_file: Path) -> int:
        """Apply one ``/contract`` command of a maintainer to the contract, posting the outcome.

        Args:
            actor (str): The login of the comment's author.
            body_file (Path): The comment's text.

        Returns:
            int: The exit code.
        """
        issue = self._view()
        decision = self._parse(body_file.read_text(encoding="utf-8"))
        contract = self._contract(issue)
        if decision is None or contract is None:
            reason = "The comment holds no known command." if decision is None else "The ticket has no contract."
            return self._refuse(self._audit(actor, "unknown", None, [reason]), self.REFUSED)
        decision.update(
            {
                "actor": actor,
                "actor_is_agent": self._is_agent(actor),
                "actor_is_maintainer": self._is_maintainer(actor),
                "ticket_labels": self._labels(issue),
                "ticket_status": self._status(issue),
            }
        )
        decision.setdefault("version", contract.get("version"))
        outcome = ContractLifecycle().decide(contract, decision, self._now())
        if outcome["result"] != "applied":
            audit = self._audit(actor, str(decision["action"]), contract.get("version"), outcome["reasons"])
            return self._refuse(audit, self.STOPPED if outcome["stop_run"] else self.REFUSED)
        updated = outcome["contract"]
        self._comment(ContractRenderer().render_markdown(updated))
        if updated.get("state") == "Approved":
            self._approve_status(updated, actor)
        return self.DONE

    def gate(self) -> int:
        """Tell whether the workers may start: exit 0 only for an approved contract with its own status.

        Returns:
            int: The exit code.
        """
        issue = self._view()
        contract = self._contract(issue)
        if contract is None:
            sys.stderr.write("The ticket has no work contract.\n")
            return self.REFUSED
        verdict = ContractLifecycle().gate(contract, self._labels(issue), self._status(issue))
        reasons: List[str] = list(verdict["reasons"])
        if verdict["may_start"] and not self._status_matches(contract):
            reasons.append("No approval status of the bot names this version and digest.")
        for reason in reasons:
            sys.stderr.write(reason + "\n")
        return self.REFUSED if reasons else self.DONE


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run one command.

    Start, post, decide and gate on the work contract of a ticket, through ``gh`` (UC-F25-29, UC-F25-30, BR-F25-23).

    Args:
        argv (Optional[Sequence[str]]): The arguments, ``sys.argv`` without the program by default.

    Returns:
        int: The exit code.
    """
    parser = argparse.ArgumentParser(description=USAGE, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("start", "post", "decide", "gate"):
        sub = commands.add_parser(name)
        sub.add_argument("--repo", required=True)
        sub.add_argument("--issue", required=True, type=int)
        if name in ("start", "decide"):
            sub.add_argument("--actor", required=True)
        if name == "start":
            sub.add_argument("--ticket-out", required=True)
        if name == "post":
            sub.add_argument("--contract", required=True)
        if name == "decide":
            sub.add_argument("--body-file", required=True)
    args = parser.parse_args(argv)
    work = WorkContractGithub(args.repo, args.issue)
    match args.command:
        case "start":
            return work.start(args.actor, Path(args.ticket_out))
        case "post":
            return work.post(Path(args.contract))
        case "decide":
            return work.decide(args.actor, Path(args.body_file))
        case _:
            return work.gate()


if __name__ == "__main__":
    sys.exit(main())
