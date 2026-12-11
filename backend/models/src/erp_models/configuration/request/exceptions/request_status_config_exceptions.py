from __future__ import annotations


class SEInvalidRequestStatusConfigException(Exception):
    """Exception raised when an invalid RequestStatusConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestStatusConfigInvalidNoticeCatalogPath(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``notice_catalog_path`` is provided."""


class SERequestStatusConfigInvalidStudiedLabel(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``studied_label`` is provided."""


class SERequestStatusConfigInvalidVoteThreshold(SEInvalidRequestStatusConfigException):
    """Exception raised when an invalid ``vote_threshold`` is provided."""
