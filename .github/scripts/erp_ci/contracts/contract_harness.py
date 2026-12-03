from __future__ import annotations

# Standard library imports
import json
import sys
import tempfile
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_ci.contracts.models.contract_outcome import ContractOutcome
from erp_ci.contracts.models.contract_terms import ContractTerms
from erp_ci.contracts.models.contract_verdict import ContractVerdict
from erp_ci.contracts.models.exceptions import SEContractHarnessFailed
from erp_ci.models.json_types import JsonTypes
from erp_ci.pulls.process_runner import ProcessRunner


class ContractHarness:
    """The rules of the work contract, asked of the harness command ``work_contract.py`` run as a child process.

    Attributes:
        SCRIPT (Path): The harness command, relative to the root of the repository.
        script (Path): The harness command this instance runs.
        runner (ProcessRunner): Runs the child process.
        logger (Logger): Logger instance.

    Notes:
        - **``erp_ci`` never imports ``erp_harness``** (``tests/conventions/``): the contract's marker, label, Ready
          status and approved state, its digest, the reading of a comment, a decision and the gate belong to
          ``erp_harness.contracts``, so this class asks ``work_contract.py`` for them and parses the one JSON object
          each of its sub-commands ``terms``, ``digest``, ``read``, ``outcome`` and ``verdict`` prints. Nothing of
          those rules is copied here.
        - The workflows that run ``work_contract_github.py`` (``work-contract.yml``, ``work-contract-gate.yml``) check
          out the whole repository, so ``.claude/scripts/`` is there beside ``.github/scripts/``.
        - Each input goes to the child as a file of a temporary folder, removed when the call ends.
        - A child that fails or prints no JSON object ends the command with ``SEContractHarnessFailed``: a rule that
          cannot be asked is never guessed.
    """

    SCRIPT: ClassVar[Path] = Path(".claude") / "scripts" / "contracts" / "work_contract.py"

    def __init__(
        self, repository: Path, runner: Optional[ProcessRunner] = None, logger: Optional[Logger] = None
    ) -> None:
        """Create the client of the harness command of one checkout.

        Args:
            repository (Path): The root of the checkout that holds ``.claude/scripts/``.
            runner (Optional[ProcessRunner]): Runs the child process. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.script = repository / self.SCRIPT
        self.runner = runner if runner else ProcessRunner()
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _call(self, command: str, inputs: Dict[str, str], options: Optional[List[str]] = None) -> str:
        """Run one sub-command of ``work_contract.py``, each input written to a file, and return its stdout.

        Args:
            command (str): The sub-command.
            inputs (Dict[str, str]): For each option that names a file, the text of that file.
            options (Optional[List[str]]): The other options, as they are given on the command line.

        Returns:
            str: What the sub-command printed.

        Raises:
            SEContractHarnessFailed: When the sub-command exits with an error.
        """
        with tempfile.TemporaryDirectory(prefix="work-contract-") as folder:
            arguments = [sys.executable, str(self.script), command]
            for name, text in inputs.items():
                path = Path(folder) / f"{name}.txt"
                path.write_text(text, encoding="utf-8")
                arguments += [f"--{name}", str(path)]
            code, out, err = self.runner.call([*arguments, *(options or [])])
        if code != 0:
            self.logger.error("work_contract.py %s ended with exit code %d.", command, code)
            raise SEContractHarnessFailed(f"work_contract.py {command} failed: {err.strip()}")
        self.logger.debug("work_contract.py %s answered in %d characters.", command, len(out))
        return out

    def _ask(self, command: str, inputs: Dict[str, str], options: Optional[List[str]] = None) -> JsonTypes.Object:
        """Run one JSON sub-command of ``work_contract.py`` and return the object it printed.

        Args:
            command (str): The sub-command.
            inputs (Dict[str, str]): For each option that names a file, the text of that file.
            options (Optional[List[str]]): The other options, as they are given on the command line.

        Returns:
            JsonTypes.Object: The object.

        Raises:
            SEContractHarnessFailed: When the sub-command fails or prints no JSON object.
        """
        out = self._call(command, inputs, options)
        try:
            value: JsonTypes.Value = json.loads(out)
        except json.JSONDecodeError as error:
            self.logger.error("work_contract.py %s printed no JSON.", command)
            raise SEContractHarnessFailed(f"work_contract.py {command} printed no JSON: {error}.") from error
        if not isinstance(value, dict):
            self.logger.error("work_contract.py %s printed JSON that is not an object.", command)
            raise SEContractHarnessFailed(f"work_contract.py {command} printed JSON that is not an object.")
        return {str(key): item for key, item in value.items()}

    def _text(self, value: JsonTypes.Object) -> str:
        """Return a contract or a decision as the JSON text of an input file.

        Args:
            value (JsonTypes.Object): The contract or the decision.

        Returns:
            str: Its JSON.
        """
        return json.dumps(value, ensure_ascii=False)

    def _reasons(self, answer: JsonTypes.Object) -> List[str]:
        """Return the ``reasons`` of an answer, as texts.

        Args:
            answer (JsonTypes.Object): The answer of ``outcome`` or ``verdict``.

        Returns:
            List[str]: The reasons, empty when it has none.
        """
        self.logger.debug("Reading the reasons of an answer.")
        reasons = answer.get("reasons")
        return [str(reason) for reason in reasons] if isinstance(reasons, list) else []

    ############################
    # Publicly Exposed Methods #
    ############################

    def terms(self) -> ContractTerms:
        """Return the marker of a contract comment, the approval label, the Ready status and the approved state.

        Returns:
            ContractTerms: The terms, as ``work_contract.py terms`` gives them.
        """
        answer = self._ask("terms", {})
        terms = ContractTerms(
            marker=str(answer.get("marker")),
            approval_label=str(answer.get("approval_label")),
            ready=str(answer.get("ready")),
            approved=str(answer.get("approved")),
        )
        self.logger.debug("The approval label is %s and the start status is %s.", terms.approval_label, terms.ready)
        return terms

    def digest(self, contract: JsonTypes.Object) -> str:
        """Return the digest of a contract's content.

        Args:
            contract (JsonTypes.Object): The contract.

        Returns:
            str: The SHA-256 hex digest, as ``work_contract.py digest`` gives it.
        """
        return str(self._ask("digest", {"contract": self._text(contract)}).get("digest"))

    def read_comment(self, body: str) -> Optional[JsonTypes.Object]:
        """Return the contract that a comment holds.

        Args:
            body (str): The text of the comment.

        Returns:
            Optional[JsonTypes.Object]: The contract, or None when the comment holds no readable one.
        """
        contract = self._ask("read", {"body": body}).get("contract")
        if not isinstance(contract, dict):
            self.logger.info("The contract comment holds no readable contract.")
            return None
        return {str(key): value for key, value in contract.items()}

    def render_comment(self, contract: JsonTypes.Object) -> str:
        """Return a contract as the Markdown comment of its ticket, with its marker.

        Args:
            contract (JsonTypes.Object): The contract.

        Returns:
            str: The comment, as ``work_contract.py render`` prints it.
        """
        return self._call("render", {"contract": self._text(contract)})

    def decision_outcome(self, contract: JsonTypes.Object, decision: JsonTypes.Object, now: str) -> ContractOutcome:
        """Return the outcome of a decision on a contract, without writing anything.

        Args:
            contract (JsonTypes.Object): The contract.
            decision (JsonTypes.Object): The decision, with its actor and the ticket's labels and status.
            now (str): The time of the decision.

        Returns:
            ContractOutcome: The outcome, as ``work_contract.py outcome`` gives it.

        Raises:
            SEContractHarnessFailed: When the outcome holds no contract.
        """
        inputs = {"contract": self._text(contract), "decision": self._text(decision)}
        answer = self._ask("outcome", inputs, ["--now", now])
        updated = answer.get("contract")
        if not isinstance(updated, dict):
            self.logger.error("The outcome of the decision holds no contract.")
            raise SEContractHarnessFailed("work_contract.py outcome printed no contract.")
        outcome = ContractOutcome(
            contract={str(key): value for key, value in updated.items()},
            applied=answer.get("result") == "applied",
            stop_run=answer.get("stop_run") is True,
            reasons=self._reasons(answer),
        )
        self.logger.debug("The decision is %s.", "applied" if outcome.applied else "refused")
        return outcome

    def gate_verdict(self, contract: JsonTypes.Object, labels: List[str], status: str) -> ContractVerdict:
        """Return whether the workers may start on a contract, and why not.

        Args:
            contract (JsonTypes.Object): The contract.
            labels (List[str]): The labels of the ticket.
            status (str): The status of the ticket.

        Returns:
            ContractVerdict: The gate's answer, as ``work_contract.py verdict`` gives it.
        """
        inputs = {"contract": self._text(contract), "ticket": json.dumps({"labels": labels, "status": status})}
        answer = self._ask("verdict", inputs)
        verdict = ContractVerdict(may_start=answer.get("may_start") is True, reasons=self._reasons(answer))
        self.logger.debug("The gate gives %d reasons the workers may not start.", len(verdict.reasons))
        return verdict
