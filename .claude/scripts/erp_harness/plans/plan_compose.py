from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes


class PlanCompose:
    """The check that what a plan delivers also runs locally with Docker Compose (TKT-34, D595).

    Attributes:
        COMPOSE (str): The one Compose file of the repository.
        DEPLOYED (re.Pattern[str]): A file that changes what is deployed: an image's ``Dockerfile``, or a chart's file
            that is no document.
        COMPOSE_FILE (re.Pattern[str]): Any Compose file, wherever it is.
        E2E (str): The Compose file of the end-to-end tests, until it becomes a profile of ``COMPOSE``.
        REASON (re.Pattern[str]): The reason a plan gives when Compose needs no change.
        logger (Logger): Logger instance.
    """

    COMPOSE: ClassVar[str] = "infra/compose/compose.yaml"
    DEPLOYED: ClassVar[re.Pattern[str]] = re.compile(
        r"^(?:(?:backend|frontend)/(?:[^/]+/)+Dockerfile|infra/helm/charts/(?!.*\.md$).+)$"
    )
    COMPOSE_FILE: ClassVar[re.Pattern[str]] = re.compile(r"(?:^|/)(?:docker-)?compose(?:[.-][^/]+)?\.ya?ml$")
    E2E: ClassVar[str] = "compose.e2e.yaml"
    REASON: ClassVar[re.Pattern[str]] = re.compile(r"No Compose change: *[^\s<]")

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the Compose check of the plans.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def check_compose(self, text: str, tasks: List[JsonTypes.Object]) -> List[str]:
        """Check that a plan changes the one Compose file with the images and charts it changes.

        Args:
            text (str): The ``PLAN.md``.
            tasks (List[JsonTypes.Object]): Its tasks.

        Returns:
            List[str]: The problems found.

        Notes:
            ``qa/`` is a separate project, whose Compose files are its own.
        """
        files: List[str] = []
        for task in tasks:
            owned = task.get("files")
            if isinstance(owned, list):
                files.extend(name for name in owned if isinstance(name, str) and not name.startswith("qa/"))
        problems = [
            f"{name!r} is another Compose file: add a profile to {self.COMPOSE} (TKT-34)."
            for name in files
            if self.COMPOSE_FILE.search(name) and name not in (self.COMPOSE, self.E2E)
        ]
        deployed = [name for name in files if self.DEPLOYED.match(name)]
        if deployed and self.COMPOSE not in files and not self.REASON.search(text):
            problems.append(
                f"no task owns {self.COMPOSE}, and the plan changes {deployed[0]!r}: plan its Compose side, or write "
                "the assumption 'No Compose change: <why>' (TKT-34)."
            )
        self.logger.debug("Checked the Compose side of the plan: %d problems.", len(problems))
        return problems
