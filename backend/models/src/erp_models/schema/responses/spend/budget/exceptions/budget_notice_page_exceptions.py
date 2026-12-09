from __future__ import annotations


class SEInvalidBudgetNoticePageException(Exception):
    """Exception raised when an invalid BudgetNoticePage is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEBudgetNoticePageInvalidItems(SEInvalidBudgetNoticePageException):
    """Exception raised when an invalid ``items`` is provided."""


class SEBudgetNoticePageInvalidPage(SEInvalidBudgetNoticePageException):
    """Exception raised when an invalid ``page`` is provided."""


class SEBudgetNoticePageInvalidSize(SEInvalidBudgetNoticePageException):
    """Exception raised when an invalid ``size`` is provided."""


class SEBudgetNoticePageInvalidTotal(SEInvalidBudgetNoticePageException):
    """Exception raised when an invalid ``total`` is provided."""
