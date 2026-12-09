from __future__ import annotations


class SEInvalidCommentPostingException(Exception):
    """Exception raised when an invalid CommentPosting is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SECommentPostingInvalidText(SEInvalidCommentPostingException):
    """Exception raised when an invalid ``text`` is provided."""
