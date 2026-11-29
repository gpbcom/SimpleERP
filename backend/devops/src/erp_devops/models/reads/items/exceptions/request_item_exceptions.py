from __future__ import annotations


class SEInvalidRequestItemException(Exception):
    """Exception raised when an invalid RequestItem is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERequestItemInvalidCaseState(SEInvalidRequestItemException):
    """Exception raised when an invalid ``case_state`` is provided."""


class SERequestItemInvalidCompany(SEInvalidRequestItemException):
    """Exception raised when an invalid ``company`` is provided."""


class SERequestItemInvalidExamples(SEInvalidRequestItemException):
    """Exception raised when invalid ``examples`` are provided."""


class SERequestItemInvalidIssue(SEInvalidRequestItemException):
    """Exception raised when an invalid ``issue`` is provided."""


class SERequestItemInvalidKind(SEInvalidRequestItemException):
    """Exception raised when an invalid ``kind`` is provided."""


class SERequestItemInvalidPrivate(SEInvalidRequestItemException):
    """Exception raised when an invalid ``private`` is provided."""


class SERequestItemInvalidReference(SEInvalidRequestItemException):
    """Exception raised when an invalid ``reference`` is provided."""


class SERequestItemInvalidReporter(SEInvalidRequestItemException):
    """Exception raised when an invalid ``reporter`` is provided."""


class SERequestItemInvalidState(SEInvalidRequestItemException):
    """Exception raised when an invalid ``state`` is provided."""


class SERequestItemInvalidStatus(SEInvalidRequestItemException):
    """Exception raised when an invalid ``status`` is provided."""


class SERequestItemInvalidText(SEInvalidRequestItemException):
    """Exception raised when an invalid ``text`` is provided."""


class SERequestItemPrivateWithDetails(SEInvalidRequestItemException):
    """Exception raised when a private request holds a text, an issue or an example."""
