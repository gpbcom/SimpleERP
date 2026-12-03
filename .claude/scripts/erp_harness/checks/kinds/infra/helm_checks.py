from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_harness.checks.kinds.code_check import CodeCheck
from erp_harness.checks.ticket_checks import TicketChecks


class HelmChecks(CodeCheck):
    """The checks of the Helm charts: ``helm lint`` on every chart the ticket changed.

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        Without ``helm`` on the ``PATH``, the check is not applicable: a missing tool is never a failure.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the Helm checks.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def helm_charts(self, changed: List[str], root: Path) -> List[str]:
        """Return the charts under ``infra/helm/`` the changed files belong to.

        Args:
            changed (List[str]): The files the ticket changed.
            root (Path): The tree the checks run in.

        Returns:
            List[str]: The nearest folder above each changed file with a ``Chart.yaml``, sorted.
        """
        charts = set()
        for name in changed:
            if not name.startswith("infra/helm/"):
                continue
            folder = Path(name).parent
            while folder.parts[:2] == ("infra", "helm"):
                if (root / folder / "Chart.yaml").is_file():
                    charts.add(str(folder))
                    break
                folder = folder.parent
        self.logger.debug("%d changed files belong to %d Helm charts.", len(changed), len(charts))
        return sorted(charts)

    def apply(self, checks: TicketChecks, changed: List[str]) -> None:
        """Run ``helm lint`` on every Helm chart the ticket changed.

        Args:
            checks (TicketChecks): The checks of the ticket.
            changed (List[str]): The files the ticket changed.
        """
        charts = self.helm_charts(changed, checks.root)
        if not charts:
            checks.skip("helm lint", "no Helm chart change")
            return
        if checks.runner.which("helm") is None:
            checks.skip("helm lint", "helm is not installed on the PATH")
            return
        for chart in charts:
            checks.check(f"helm lint {chart}", ["helm", "lint", chart], chart)
        self.logger.debug("Linted %d Helm charts.", len(charts))
