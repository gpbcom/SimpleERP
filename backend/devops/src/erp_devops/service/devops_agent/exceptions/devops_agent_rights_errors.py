from __future__ import annotations


class SEDevOpsAgentRightsError(Exception):
    """Base class for every error raised while changing the rights of the agents."""


class SEDevOpsAgentRightForbiddenError(SEDevOpsAgentRightsError):
    """Raised when a right that stays with the maintainers is asked for the agents."""
