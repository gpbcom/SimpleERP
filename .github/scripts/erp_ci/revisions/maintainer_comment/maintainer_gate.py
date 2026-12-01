from __future__ import annotations

# Standard library imports
import json
from logging import Logger, getLogger
from typing import ClassVar, Optional, Set

# First-party imports
from erp_ci.github.gh_client import GhClient
from erp_ci.github.models.exceptions import SEGhCallFailed
from erp_ci.revisions.maintainer_comment.json_reader import JsonReader


class MaintainerGate:
    """Decide whether a GitHub user is a maintainer of the repository (D434).

    Attributes:
        MAINTAINER_ROLES (Set[str]): The collaborator roles that make a maintainer.
        repo (str): The repository, ``owner/name``.
        gh (GhClient): The client of the ``gh`` command line.
        reader (JsonReader): The reader of the answers.
        logger (Logger): Logger instance.

    Notes:
        - **A bot is never a maintainer**, and GitHub is not asked about it: a Bot user, or a login ending in
          ``[bot]``.
        - **A failing ``gh`` call means not a maintainer**: the gate fails closed.
    """

    MAINTAINER_ROLES: ClassVar[Set[str]] = {"admin", "maintain"}

    def __init__(self, repo: str, gh: Optional[GhClient] = None, logger: Optional[Logger] = None) -> None:
        """Create the gate.

        Args:
            repo (str): The repository, ``owner/name``.
            gh (Optional[GhClient]): The client of ``gh``.
            logger (Optional[Logger]): Logger instance.
        """
        self.repo = repo
        self.logger = logger if logger else getLogger(__name__)
        self.gh = gh if gh else GhClient(self.logger)
        self.reader = JsonReader()

    ############################
    # Publicly Exposed Methods #
    ############################

    def is_maintainer(self, login: str, user_type: str) -> bool:
        """Tell whether ``login`` is an admin or a maintainer of the repository.

        Args:
            login (str): The login of the commenter.
            user_type (str): The account type GitHub gives it, ``User`` or ``Bot``.

        Returns:
            bool: ``True`` for a collaborator whose role is ``admin`` or ``maintain``.
        """
        if not login or user_type == "Bot" or login.endswith("[bot]"):
            self.logger.debug("A bot or an unknown commenter is never a maintainer.")
            return False
        try:
            answer = self.gh.output(["api", f"repos/{self.repo}/collaborators/{login}/permission"])
            role = self.reader.text(json.loads(answer), "role_name")
        except (SEGhCallFailed, ValueError):
            self.logger.warning("The permission of a commenter could not be read, so they are no maintainer.")
            return False
        self.logger.debug("The commenter has the role %s.", role)
        return role in self.MAINTAINER_ROLES
