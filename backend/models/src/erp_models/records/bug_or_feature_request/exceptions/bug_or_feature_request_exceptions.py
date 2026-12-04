from __future__ import annotations


class SEInvalidBugOrFeatureRequestException(Exception):
    """Exception raised when an invalid BugOrFeatureRequest is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEBugOrFeatureRequestInvalidCompany(SEInvalidBugOrFeatureRequestException):
    """Exception raised when an invalid ``company`` is provided."""


class SEBugOrFeatureRequestInvalidKind(SEInvalidBugOrFeatureRequestException):
    """Exception raised when an invalid ``kind`` is provided."""


class SEBugOrFeatureRequestInvalidReporter(SEInvalidBugOrFeatureRequestException):
    """Exception raised when an invalid ``reporter`` is provided."""


class SEBugOrFeatureRequestInvalidText(SEInvalidBugOrFeatureRequestException):
    """Exception raised when an invalid ``text`` is provided."""
