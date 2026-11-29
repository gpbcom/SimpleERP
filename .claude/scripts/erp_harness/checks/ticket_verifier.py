from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_harness.checks.check_commands import CheckCommands
from erp_harness.checks.check_repository import CheckRepository
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.kinds.infra.e2e_checks import E2eChecks
from erp_harness.checks.kinds.infra.helm_checks import HelmChecks
from erp_harness.checks.kinds.infra.image_folders import ImageFolders
from erp_harness.checks.kinds.infra.trivy_checks import TrivyChecks
from erp_harness.checks.kinds.layout.folder_counts import FolderCounts
from erp_harness.checks.kinds.layout.readme_checks import ReadmeChecks
from erp_harness.checks.kinds.layout.structure_checks import StructureChecks
from erp_harness.checks.kinds.python_checks import PythonChecks
from erp_harness.checks.kinds.python_packages import PythonPackages
from erp_harness.checks.kinds.terraform_checks import TerraformChecks
from erp_harness.checks.kinds.typescript_checks import TypeScriptChecks
from erp_harness.checks.ticket_checks import TicketChecks
from erp_harness.checks.trees.clean_trees import CleanTrees


class TicketVerifier:
    """The checks of one ticket, every applicable one: the code checks, then the checks of its documents (TKT-6).

    Attributes:
        TICKET_REFS (str): The check that the ticket's documents refer to the specification (TKT-2).
        PLAN_VIEW (str): The check that the readable view of ``PLAN.md`` is up to date.
        runner (CheckCommands): Runs the commands of the checks.
        repository (Path): The repository of the checks, whose ``docs/tickets/<ID>/`` holds the evidence.
        kinds (List[CodeCheck]): The kinds of code checks, in the order they run.
        logger (Logger): Logger instance.

    Notes:
        Which checks apply is decided here, never by a model (TKT-6): a check whose target does not exist yet is
        reported under ``not_applicable`` with its reason.
    """

    TICKET_REFS: ClassVar[str] = "ticket refs"
    PLAN_VIEW: ClassVar[str] = "plan view"

    def __init__(
        self,
        runner: Optional[CheckCommands] = None,
        repository: Optional[Path] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the verifier.

        Args:
            runner (Optional[CheckCommands]): Runs the commands. Defaults to a new one.
            repository (Optional[Path]): The repository of the checks. Defaults to the one of this package.
            logger (Optional[Logger]): Logger instance.
        """
        self.runner = runner if runner else CheckCommands()
        self.repository = repository if repository is not None else CheckRepository.ROOT
        reads = CheckRepository(self.runner)
        images = ImageFolders()
        self.kinds: List[CodeCheck] = [
            PythonChecks(PythonPackages(CleanTrees(self.runner, reads))),
            TypeScriptChecks(),
            TerraformChecks(),
            HelmChecks(),
            TrivyChecks(images),
            E2eChecks(images),
            StructureChecks(reads, FolderCounts()),
            ReadmeChecks(),
        ]
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def new_checks(self, ticket: str, root: Path, changed: List[str]) -> TicketChecks:
        """Return the checks of a ticket, in a tree, on the files it changed.

        Args:
            ticket (str): The ticket ID.
            root (Path): The tree the checks run in.
            changed (List[str]): The files the ticket changed.

        Returns:
            TicketChecks: The checks, none run yet.
        """
        return TicketChecks(ticket, root, changed, self.runner, self.repository)

    def code_checks(self, checks: TicketChecks, changed: List[str]) -> None:
        """Run every applicable check of the code, the tools of ``AGENT.md`` and CI's image and end-to-end jobs.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        for kind in self.kinds:
            kind.apply(checks, changed)
        self.logger.debug("Ran the code checks of %s.", checks.ticket)

    def document_checks(self, checks: TicketChecks, ticket: str) -> None:
        """Check the ticket's documents: they refer to the specification, and the view of ``PLAN.md`` is up to date.

        Args:
            checks (TicketChecks): The checks of the ticket.
            ticket (str): The ticket ID.
        """
        folder = f"docs/tickets/{ticket}"
        checks.check(
            self.TICKET_REFS, ["python3", ".claude/scripts/tickets/ticket_refs.py", "check", "--ticket", ticket], folder
        )
        if (checks.root / folder / "PLAN.md").is_file():
            checks.check(
                self.PLAN_VIEW,
                ["python3", ".claude/scripts/tickets/plan.py", "check", "--ticket", ticket],
                f"{folder}/PLAN.md",
            )

    def verdict_of(self, checks: TicketChecks) -> Dict[str, object]:
        """Return the verdict of the checks run.

        Args:
            checks (TicketChecks): The checks of the ticket.

        Returns:
            Dict[str, object]: Whether every check passed, the failures, the checks not applicable and the checks
            passed.
        """
        return {
            "passed": not checks.failures,
            "failures": checks.failures,
            "not_applicable": checks.not_applicable,
            "passed_checks": checks.passed,
        }

    def run_checks(self, ticket: str, base: str, changed: List[str], root: Path) -> Dict[str, object]:
        """Run every applicable check of the ticket in ``root`` and return the verdict.

        Args:
            ticket (str): The ticket ID.
            base (str): The branch the ticket's branch left.
            changed (List[str]): The files the ticket changed.
            root (Path): The tree the checks run in.

        Returns:
            Dict[str, object]: The verdict.
        """
        checks = self.new_checks(ticket, root, changed)
        self.code_checks(checks, changed)
        self.document_checks(checks, ticket)
        self.logger.info("%s: %d checks passed, %d failures.", ticket, len(checks.passed), len(checks.failures))
        return self.verdict_of(checks)

    def reused_checks(self, ticket: str, recorded: Dict[str, object], root: Optional[Path] = None) -> Dict[str, object]:
        """Return the verdict of a run whose code is unchanged since it passed, its documents checked again (TKT-18).

        Args:
            ticket (str): The ticket ID.
            recorded (Dict[str, object]): The recorded verdict.
            root (Optional[Path]): The tree the documents are checked in, the repository by default.

        Returns:
            Dict[str, object]: The verdict, with ``reused``.

        Notes:
            The documents change between runs, so they are always checked again, in the checkout.
        """
        checks = self.new_checks(ticket, root if root is not None else self.repository, [])
        self.document_checks(checks, ticket)
        note = (
            f"Reused the verdict of {recorded.get('at')}: the code is the tree {recorded.get('tree')}, "
            "unchanged since it passed."
        )
        checks.save("reused verdict", "# checks.py", "the code checks were not run again (TKT-18)", note)
        verdict = self.verdict_of(checks)
        listed = recorded.get("passed_checks", [])
        skipped = recorded.get("not_applicable", [])
        reused = [str(name) for name in listed] if isinstance(listed, list) else []
        verdict["passed_checks"] = [*reused, *checks.passed]
        verdict["not_applicable"] = [str(name) for name in skipped] if isinstance(skipped, list) else []
        verdict["reused"] = {"tree": str(recorded.get("tree")), "at": str(recorded.get("at"))}
        return verdict
