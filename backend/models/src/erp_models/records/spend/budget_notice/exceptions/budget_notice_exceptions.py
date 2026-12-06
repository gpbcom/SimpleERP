from __future__ import annotations


class SEInvalidBudgetNoticeException(Exception):
    """Exception raised when an invalid BudgetNotice is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEBudgetNoticeInvalidAmountEur(SEInvalidBudgetNoticeException):
    """Exception raised when an invalid ``amount_eur`` is provided."""


class SEBudgetNoticeInvalidNoticeKind(SEInvalidBudgetNoticeException):
    """Exception raised when an invalid ``notice_kind`` is provided."""


class SEBudgetNoticeInvalidRaisedAt(SEInvalidBudgetNoticeException):
    """Exception raised when an invalid ``raised_at`` is provided."""


class SEBudgetNoticeInvalidRecipients(SEInvalidBudgetNoticeException):
    """Exception raised when an invalid ``recipients`` is provided."""


class SEBudgetNoticeInvalidRequest(SEInvalidBudgetNoticeException):
    """Exception raised when an invalid ``request`` is provided."""


class SEBudgetNoticeInvalidSpentEur(SEInvalidBudgetNoticeException):
    """Exception raised when an invalid ``spent_eur`` is provided."""


class SEBudgetNoticeInvalidThresholdPct(SEInvalidBudgetNoticeException):
    """Exception raised when an invalid ``threshold_pct`` is provided."""
