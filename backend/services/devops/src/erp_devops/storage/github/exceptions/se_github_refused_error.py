from __future__ import annotations

from erp_devops.storage.github.exceptions.se_github_error import SEGithubError


class SEGithubRefusedError(SEGithubError):
    """Raised when a call cannot succeed as it is: a missing App setting, a non-2xx answer or an unreadable answer."""
