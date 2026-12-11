from __future__ import annotations


class SEInvalidRequestCommentException(Exception):
    """Exception raised when an invalid RequestComment is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestCommentInvalidCompany(SEInvalidRequestCommentException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestCommentInvalidCreatedAt(SEInvalidRequestCommentException):
    """Exception raised when an invalid ``created_at`` is provided."""


class SERequestCommentInvalidRequest(SEInvalidRequestCommentException):
    """Exception raised when an invalid ``request`` is provided."""


class SERequestCommentInvalidText(SEInvalidRequestCommentException):
    """Exception raised when an invalid ``text`` is provided."""
