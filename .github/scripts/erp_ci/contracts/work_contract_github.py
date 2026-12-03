from __future__ import annotations

# Standard library imports
import json
from datetime import UTC, datetime
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.contracts.contract_comment_parser import ContractCommentParser
from erp_ci.contracts.contract_harness import ContractHarness
from erp_ci.contracts.contract_issue import ContractIssue
from erp_ci.contracts.models.contract_reply import ContractReply
from erp_ci.models.json_types import JsonTypes


class WorkContractGithub:
    """The work contract of one ticket on GitHub: start it, post it, decide on it and gate the workers on it.

    Attributes:
        DONE (int): Exit code of a command done.
        REFUSED (int): Exit code of a command refused.
        STOPPED (int): Exit code of a command refused that stops the run.
        harness (ContractHarness): Asks the harness for the contract's rules.
        github (ContractIssue): The ticket's issue on GitHub.
        parser (ContractCommentParser): Reads the ``/contract`` command of a comment.
        logger (Logger): Logger instance.

    Notes:
        - UC-F25-29, UC-F25-30, BR-F25-23: only a maintainer starts a ticket in Ready without the approval label,
          only a maintainer decides on its contract, and the workers start only on an approved contract whose
          approval status, set by the bot, names its version and digest.
        - **Every refusal is commented on the issue**, so that the maintainer sees it where they acted, and returned
          for the command to print on stderr.
    """

    DONE: ClassVar[int] = 0
    REFUSED: ClassVar[int] = 1
    STOPPED: ClassVar[int] = 3

    def __init__(
        self,
        harness: ContractHarness,
        github: ContractIssue,
        parser: Optional[ContractCommentParser] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the work contract of one ticket.

        Args:
            harness (ContractHarness): Asks the harness for the contract's rules.
            github (ContractIssue): The ticket's issue on GitHub.
            parser (Optional[ContractCommentParser]): Reads the ``/contract`` command of a comment. Defaults to a new
                one.
            logger (Optional[Logger]): Logger instance.
        """
        self.harness = harness
        self.github = github
        self.parser = parser if parser else ContractCommentParser()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _now(self) -> str:
        """Return the current time in UTC, as the contract writes it.

        Returns:
            str: The time, ``YYYY-MM-DDTHH:MM:SSZ``.
        """
        return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")

    def _contract(self, issue: JsonTypes.Object, marker: str) -> Optional[JsonTypes.Object]:
        """Return the contract of the latest bot comment that holds the marker, whoever else wrote one.

        Args:
            issue (JsonTypes.Object): The issue, with its comments.
            marker (str): The line that opens a contract in a comment.

        Returns:
            Optional[JsonTypes.Object]: The contract, or None when the bot posted no readable one.
        """
        self.logger.debug("Looking for the contract of the issue #%d.", self.github.issue)
        body = self.github.contract_comment(issue, marker)
        return None if body is None else self.harness.read_comment(body)

    def _refuse(self, text: str, code: int) -> ContractReply:
        """Comment a refusal on the issue and return it with its exit code.

        Args:
            text (str): The refusal.
            code (int): The exit code.

        Returns:
            ContractReply: ``code``, with the refusal to print.
        """
        self.github.comment(text)
        self.logger.info("Refused on the issue #%d with exit code %d.", self.github.issue, code)
        return ContractReply(code, [text])

    def _audit(self, actor: str, action: str, version: JsonTypes.Value, reasons: List[str]) -> str:
        """Return the audit comment of a refused decision.

        Args:
            actor (str): Who asked for the decision.
            action (str): The decision asked.
            version (JsonTypes.Value): The version of the contract.
            reasons (List[str]): Why it was refused.

        Returns:
            str: The comment's Markdown.
        """
        return (
            "## Work contract decision refused\n\n"
            f"- Actor: {actor}\n- Action: {action}\n- Version: {version}\n- Reason: {' '.join(reasons)}\n"
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def check_start(self, actor: str, ticket_out: Path) -> ContractReply:
        """Check that a ticket may start and write it out, or comment why not.

        Args:
            actor (str): The login that started it.
            ticket_out (Path): Where the ticket is written, as JSON.

        Returns:
            ContractReply: The exit code, with the refusal when there is one.
        """
        terms = self.harness.terms()
        issue = self.github.view()
        labels, status = self.github.labels(issue), self.github.status(issue)
        reasons: List[str] = []
        if terms.approval_label in labels:
            reasons.append(f"The ticket carries the label {terms.approval_label}.")
        if not self.github.is_maintainer(actor):
            reasons.append(f"{actor} is not a maintainer, so the start is refused.")
        if status != terms.ready:
            reasons.append(f"The ticket is in {status or 'no status'}, not in {terms.ready}.")
        if reasons:
            text = "## Work contract not started\n\n" + "\n".join(f"- {reason}" for reason in reasons)
            return self._refuse(text, self.REFUSED)
        ticket = {
            "id": self.github.issue,
            "labels": labels,
            "status": status,
            "title": str(issue.get("title") or ""),
            "body": str(issue.get("body") or ""),
        }
        ticket_out.write_text(json.dumps(ticket), encoding="utf-8")
        self.logger.info("Wrote the ticket #%d to %s.", self.github.issue, ticket_out)
        return ContractReply(self.DONE, [])

    def post_contract(self, contract_path: Path) -> ContractReply:
        """Post a contract as the comment of its ticket.

        Args:
            contract_path (Path): The contract, as JSON.

        Returns:
            ContractReply: The exit code.
        """
        contract: JsonTypes.Object = json.loads(contract_path.read_text(encoding="utf-8"))
        self.github.comment(self.harness.render_comment(contract))
        self.logger.info("Posted the contract of the issue #%d.", self.github.issue)
        return ContractReply(self.DONE, [])

    def apply_decision(self, actor: str, body_file: Path) -> ContractReply:
        """Apply one ``/contract`` command of a maintainer to the contract, commenting the outcome.

        Args:
            actor (str): The login of the comment's author.
            body_file (Path): The comment's text.

        Returns:
            ContractReply: The exit code, with the refusal when there is one.
        """
        terms = self.harness.terms()
        issue = self.github.view()
        decision = self.parser.parse(body_file.read_text(encoding="utf-8"))
        contract = self._contract(issue, terms.marker)
        if decision is None or contract is None:
            reason = "The comment holds no known command." if decision is None else "The ticket has no contract."
            return self._refuse(self._audit(actor, "unknown", None, [reason]), self.REFUSED)
        decision["actor"] = actor
        decision["actor_is_agent"] = self.github.is_agent(actor)
        decision["actor_is_maintainer"] = self.github.is_maintainer(actor)
        decision["ticket_labels"] = list(self.github.labels(issue))
        decision["ticket_status"] = self.github.status(issue)
        decision.setdefault("version", contract.get("version"))
        outcome = self.harness.decision_outcome(contract, decision, self._now())
        if not outcome.applied:
            audit = self._audit(actor, str(decision["action"]), contract.get("version"), outcome.reasons)
            return self._refuse(audit, self.STOPPED if outcome.stop_run else self.REFUSED)
        updated = outcome.contract
        self.github.comment(self.harness.render_comment(updated))
        if updated.get("state") == terms.approved:
            digest = self.harness.digest(updated)
            self.github.approve_status(str(updated.get("starting_commit")), updated.get("version"), digest, actor)
        self.logger.info("Applied the decision %s of %s.", decision["action"], actor)
        return ContractReply(self.DONE, [])

    def gate_workers(self) -> ContractReply:
        """Tell whether the workers may start: done only for an approved contract with its own status.

        Returns:
            ContractReply: The exit code, with the reasons the workers may not start.
        """
        terms = self.harness.terms()
        issue = self.github.view()
        contract = self._contract(issue, terms.marker)
        if contract is None:
            self.logger.info("The issue #%d has no work contract.", self.github.issue)
            return ContractReply(self.REFUSED, ["The ticket has no work contract."])
        verdict = self.harness.gate_verdict(contract, self.github.labels(issue), self.github.status(issue))
        reasons = list(verdict.reasons)
        if verdict.may_start:
            digest = self.harness.digest(contract)
            if not self.github.status_matches(str(contract.get("starting_commit")), contract.get("version"), digest):
                reasons.append("No approval status of the bot names this version and digest.")
        self.logger.info("The gate of the issue #%d gives %d reasons to wait.", self.github.issue, len(reasons))
        return ContractReply(self.REFUSED if reasons else self.DONE, reasons)
