from __future__ import annotations


class SEInvalidGithubRequestEventException(Exception):
    """Exception raised when an invalid GithubRequestEvent is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubRequestEventInvalidAction(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``action`` is provided."""


class SEGithubRequestEventInvalidLabel(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``label`` is provided."""


class SEGithubRequestEventInvalidMilestone(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``milestone`` is provided."""


class SEGithubRequestEventInvalidOccurredAt(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``occurred_at`` is provided."""


class SEGithubRequestEventInvalidReason(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``reason`` is provided."""


class SEGithubRequestEventInvalidRelease(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``release`` is provided."""


class SEGithubRequestEventInvalidRequest(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``request`` is provided."""


class SEGithubRequestEventInvalidStateReason(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``state_reason`` is provided."""


class SEGithubRequestEventInvalidTitle(SEInvalidGithubRequestEventException):
    """Exception raised when an invalid ``title`` is provided."""


class SEGithubRequestEventMissingRelease(SEInvalidGithubRequestEventException):
    """Exception raised when a published release has no ``release``."""


class SEGithubRequestEventMissingRequest(SEInvalidGithubRequestEventException):
    """Exception raised when an action other than a published release has no ``request``."""
