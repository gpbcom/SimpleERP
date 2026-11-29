from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.ticket_checks import TicketChecks


class TerraformChecks(CodeCheck):
    """The checks of the Terraform modules: ``terraform fmt``, then ``init``, ``validate`` and ``test`` per folder.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the Terraform checks.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Run ``terraform fmt``, then ``init``, ``validate`` and ``test`` in every Terraform folder the ticket changed.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        tf = [f for f in changed if f.startswith("infra/terraform/") and f.endswith((".tf", ".tftest.hcl"))]
        if not tf:
            checks.skip("terraform", "no Terraform change")
            return
        checks.check(
            "terraform fmt", ["terraform", "fmt", "-check", "-recursive", "infra/terraform"], "infra/terraform"
        )
        folders = sorted(
            {str(Path(f).parent) if not f.endswith(".tftest.hcl") else str(Path(f).parent.parent) for f in tf}
        )
        for folder in folders:
            path = checks.root / folder
            if not list(path.glob("*.tf")):
                continue
            if not checks.check(
                f"terraform init {folder}", ["terraform", "init", "-backend=false", "-input=false"], folder, path
            ):
                continue
            checks.check(f"terraform validate {folder}", ["terraform", "validate"], folder, path)
            if (path / "tests").is_dir():
                checks.check(f"terraform test {folder}", ["terraform", "test"], folder, path)
        self.logger.debug("Checked %d Terraform folders.", len(folders))
