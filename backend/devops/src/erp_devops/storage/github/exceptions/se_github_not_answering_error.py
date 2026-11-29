from __future__ import annotations

from erp_devops.storage.github.exceptions.se_github_error import SEGithubError


class SEGithubNotAnsweringError(SEGithubError):
    """Raised when GitHub cannot be reached, times out, answers a 5xx or limits the rate (429)."""
