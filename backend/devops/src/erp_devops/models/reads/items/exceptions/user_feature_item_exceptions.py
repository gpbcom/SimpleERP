from __future__ import annotations


class SEInvalidUserFeatureItemException(Exception):
    """Exception raised when an invalid UserFeatureItem is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEUserFeatureItemInvalidIssue(SEInvalidUserFeatureItemException):
    """Exception raised when an invalid ``issue`` is provided."""


class SEUserFeatureItemInvalidLabel(SEInvalidUserFeatureItemException):
    """Exception raised when an invalid ``label`` is provided."""


class SEUserFeatureItemInvalidState(SEInvalidUserFeatureItemException):
    """Exception raised when an invalid ``state`` is provided."""


class SEUserFeatureItemInvalidTicket(SEInvalidUserFeatureItemException):
    """Exception raised when an invalid ``ticket`` is provided."""
