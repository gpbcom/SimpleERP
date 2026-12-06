from __future__ import annotations


class SEInvalidUserFeatureException(Exception):
    """Exception raised when an invalid UserFeature is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEUserFeatureInvalidIssue(SEInvalidUserFeatureException):
    """Exception raised when an invalid ``issue`` is provided."""


class SEUserFeatureInvalidLabel(SEInvalidUserFeatureException):
    """Exception raised when an invalid ``label`` is provided."""


class SEUserFeatureInvalidTicket(SEInvalidUserFeatureException):
    """Exception raised when an invalid ``ticket`` is provided."""
