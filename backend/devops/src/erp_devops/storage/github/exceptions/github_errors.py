from __future__ import annotations


class SEGithubError(Exception):
    """Base class for every error raised while calling the GitHub API."""


class SEGithubNotAnsweringError(SEGithubError):
    """Raised when GitHub cannot be reached, times out, answers a 5xx or limits the rate (429)."""


class SEGithubRefusedError(SEGithubError):
    """Raised when a call cannot succeed as it is: a missing App setting, a non-2xx answer or an unreadable answer."""
